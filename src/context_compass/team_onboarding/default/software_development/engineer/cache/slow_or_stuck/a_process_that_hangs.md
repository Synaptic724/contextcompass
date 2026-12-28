# A process that hangs: coding version

Purpose
- Save what a stuck program is doing before anybody restarts it, and find out what it waits for

Use it when
- "It's running, and nothing comes out." The process is there, the log has stopped, and there's no error
- Somebody is about to restart it, because that helped the last time
- A test run stands still, and doesn't say at which test
- All queries on one table hang

Don't use it when
- It does harm right now. Then `team_onboarding/default/software_development/general/team/incident_loop.md` counts, and only "Save this first" is for you. It takes a minute.
- The process is gone. When it says `OOMKilled`, open `cache/slow_or_stuck/memory_that_grows.md`. 137 alone only means that it was killed from outside. A hung program ends like that too, when it doesn't react to a stop.
- It gets on, only slowly. Open `cache/slow_or_stuck/where_the_time_goes.md`.

Save this first
1. The time, the version that runs, and the numbers of the process and its children.
2. The processor time that it has used, twice, 10 seconds apart: `ps -o stat,time -p <pid>`, or `(Get-Process -Id <pid>).CPU` on Windows.
3. The stacks of all threads, and of all `asyncio` tasks, twice, 10 seconds apart.
4. Who waits for whom in the database.
5. The end of the log, and the item that it was working on.

What it looks like in code

**Get the stacks without ending it:**

| What you have | How |
| --- | --- |
| Python 3.15 | `python -m profiling.sampling dump -a <pid>` |
| `asyncio`, from Python 3.14 on | `python -m asyncio ps <pid>`. `pstree` shows who waits for whom |
| An older Python | `py-spy dump --pid <pid>` |
| A program that is prepared, see below | `kill -USR1 <pid>`, not on Windows |
| A test | `faulthandler_timeout = 60` in the settings of pytest. With `faulthandler_exit_on_timeout = true`, from pytest 9 on, the whole run is cut off then. Nothing gets cleaned up, there's no report, and the tests after it don't run |
| A container without tools, in Kubernetes | `kubectl debug -it <pod> --image=<one with the tool> --target=<container> --profile=general` puts a second one next to it, without a restart. It can't be taken out again before the pod goes. In a pod that runs as an ordinary user, it may not be allowed to look |

- **Read from outside.** `pdb -p` and `sys.remote_exec` wait until the program takes its next step. One that is stuck doesn't take one.
- **Use the same Python as the program,** such as 3.15 for 3.15. Otherwise Python's own tools refuse.
- **Ask for all threads.** Without `-a`, you get the main thread, and it often only waits for the others.
- **With `asyncio`, ask for the tasks.** The threads show nothing but the event loop.

**Then read them:**

| What you see | What it is | Go on with |
| --- | --- | --- |
| Processor time grows, always in the same function | A loop without an end, or far more data than usual | The item from step 5 |
| No processor time, and both stacks end in `connect`, `recv` or `read` | The other side doesn't answer, and the wait has no limit | `cache/failure/timeouts.md` |
| Two of them, each at the lock that the other one has | A circle. A lock doesn't say who holds it, so look for whoever is inside its block | `cache/concurrency/several_locks.md` |
| A task in a pool waits for another task of the same pool | No worker is free to do it | Do that wait outside the pool |
| `multiprocessing.Pool` waits, and a worker is gone | It was killed, often for its memory. The result never comes. `ProcessPoolExecutor` raises an error instead | `cache/slow_or_stuck/memory_that_grows.md` |
| `Popen.wait()`, with the output in a pipe | The child waits too, because nobody reads the pipe | `communicate()` |
| All tasks wait, and the main thread is in ordinary code | One step holds up the event loop | `cache/slow_or_stuck/where_the_time_goes.md` |
| The driver of the database | Somebody else has the lock | The query below |

**Who holds up whom, in PostgreSQL:**

```sql
SELECT w.pid AS waits, left(w.query, 60) AS wants, p.pid AS behind, b.application_name, b.state,
       now() - b.xact_start AS open_for, left(b.query, 60) AS its_last_statement
FROM pg_stat_activity w
CROSS JOIN LATERAL unnest(pg_blocking_pids(w.pid)) AS p (pid)
LEFT JOIN pg_stat_activity b ON b.pid = p.pid;
```

- **Look for the one that waits for nobody.** Somebody who only reads can stand behind a migration that is waiting itself.
- **An ordinary user doesn't see what others do.** That takes the role `pg_read_all_stats`. A 0 under `behind` is a prepared transaction that nobody has ended (`pg_prepared_xacts`). Don't run the query in a loop, because each call holds up the table of locks for a moment.
- **Look out for `idle in transaction`.** Such a session does nothing, and keeps its locks. Its last statement is often harmless, and not the one that took the lock. Look for a program of our own that opens a transaction, and then waits for a person or a service.
- `pg_cancel_backend` ends a statement, and the transaction that it stands in fails with it. What that one has changed before is lost too, except up to a savepoint. A session that sits idle has no statement, so it answers "true", and nothing changes. `pg_terminate_backend` ends the session, and what it hasn't committed is gone.
- MySQL has `sys.innodb_lock_waits` for rows, and `sys.schema_table_lock_waits` for tables. SQLite rarely hangs. Python gives up after 5 seconds with "database is locked".
- **When it's over already,** look into PostgreSQL's log. From version 19 on, it notes every wait of more than a second for a lock.

**Prepare it, so that the next time leaves a trace by itself:**

```python
import faulthandler
import signal
import sys
from typing import TextIO


def leave_stacks(log: TextIO) -> None:
    """Call it once, after the program has set its own signal handlers. The log has to stay open."""
    faulthandler.enable(file=log)                                     # a crash in native code
    if sys.platform != "win32":                                       # Windows has no such signals
        faulthandler.register(signal.SIGUSR1, file=log)               # kill -USR1 <pid>: it goes on afterward
        faulthandler.register(signal.SIGTERM, file=log, chain=True)   # the platform stops it: stacks first
```

- It also works when Python itself is stuck.
- It takes `SIGUSR1` away from whoever used it before. Gunicorn, for example, reopens its log files with it. Then take another signal that's free.
- Check which end of a stack is the newest call: `faulthandler` writes it first, and `profiling.sampling dump` writes it last.
- For a job that should be done by now, also on Windows: `faulthandler.dump_traceback_later(3600, repeat=True, file=log)`, and `cancel_dump_traceback_later()` at the end. There is one such timer for each process.

Rules
- **Save before you restart.** A restart helps, and it wipes out the only trace. Then everybody waits for the next time. A platform can be quicker than you: in Kubernetes, a liveness check restarts after three failures, 10 seconds apart, by default. So the program has to leave its stacks by itself.
- **Look twice.** One stack can't tell a stuck program from a slow one. When neither the processor time nor the stacks have moved, it's stuck.
- **The one that complains is the one that waits.** The cause is somebody else: another thread, process or session. So look at all of them.
- **Give every wait a limit.** A lock, a socket and a lock in PostgreSQL have none unless you set one. In MySQL, a wait for a table that is being changed ends after a year. Without a limit, one silent supplier stops everything behind it.
- **Never hold a lock or a transaction while you wait for somebody outside.** Their bad day becomes everybody's.
- **Freeing people isn't the repair.** The program does the same thing again tomorrow.

On the live system
- Ending a session, a statement or a process takes the owner's yes, or a line in `live_system.md` that covers it. Say whose work is lost.
- So does looking into the process, because it takes rights on the machine.
- `kill -USR1` ends a program that isn't prepared for it.
- A dump of the whole memory holds passwords and customers' data. `py-spy dump --locals` prints the values of variables. Neither belongs on a ticket.

Steps
1. Save, and read what you saved. Say who waits for whom, in one sentence.
2. Free people, with a yes, by the smallest step: one session before the whole program.
3. Make it hang on purpose in the test place, with a supplier that takes the call and never answers, or with a second session that holds the lock.
4. Repair the cause, and give that wait a limit.
5. Hand over both looks, the sentence, the limit, and how to get stacks the next time. The design engineer needs that for "Running It".

Tests that prove it
- With the silent supplier, the program gives up at its limit, and says so.
- `kill -USR1` on a copy in the test place: all threads are in the log, and it goes on working.
- The test run ends by itself when a test hangs, and names the line.

When to push back
- "Restart it every night." That's a way around. The owner may choose it, with a day on which it ends, and with the stacks saved each time.
- The design keeps something locked while a person or a supplier decides. Show who stood behind it.

Watch for
- A health page that says "fine". A thread that isn't stuck answers it.
- Threads without names. Give them one, or nobody can tell what they're for. `py-spy dump` and a new `faulthandler` write it into the stack. `profiling.sampling dump` only shows a number.

Done when
- The ticket says what waited for what, with two looks as proof.
- The test that made it hang now ends at the limit.
- The next hang leaves its stacks without anybody's help.

Then open
- `subjects/find_the_cause.md` when you know what it waited for, and not why
- `cache/concurrency/cancellation_and_timeouts.md` to give an `asyncio` call a limit
- `cache/storage/two_changes_at_once.md` when the lock is in the database, and both sides need it
- `cache/running/monitoring.md` when nobody noticed that it had stopped
