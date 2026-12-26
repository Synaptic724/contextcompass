# Who creates it, who owns it, who cleans it up: design version

Purpose
- Settle for everything that lives longer than one call who makes it, who owns it, who only borrows it, and in which order it goes away.

Use it when
- A part holds a connection, a thread, a file, a lock, a subscription, or memory that grows.
- Parts get swapped, reloaded or plugged in while the program runs.
- A program doesn't stop, stops too early, or loses work at the end.
- Somebody asks "who closes this?", and there are two answers, or none.

Don't use it when
- It's a plain value, or it lives inside one call. The language closes that by itself, and a design has nothing to say about it.

The words
- **Owner:** the one part that ends a thing. There is exactly one at every moment.
- **Borrower:** uses it, and never ends it. It lets go before the owner ends it.
- **Handover:** the ownership moves to somebody else. The contract says so in words.
- **Constructor injection:** a part gets what it needs from outside when it's made, and doesn't look for it or build it itself.
- **Composition root:** the one place at the entry of the program that makes the long-lived things and connects them.

Ask first

| Ask | When the answer is | It points to |
| --- | --- | --- |
| How long must it live? | One call | A local value, closed where it was opened |
| | One request, one job, one session | A scope for that, which owns it and ends it |
| | As long as a part | That part owns it, and ends it in its own cleanup |
| | As long as the program | The composition root owns it |
| Who else uses it meanwhile? | Nobody | The owner makes it itself |
| | Others | The owner lends it. Say how they hear that it's going away |
| Can it be swapped while the program runs? | Yes | Nobody keeps it for long. They ask the owner each time, or get told about the change |
| What is still owed when it ends? | Nothing | Stop at once |
| | Accepted work | Take nothing new, finish or save what is owed, and only then stop. With a limit in time |
| What if making it fails halfway? | Always possible | Whoever made the first half ends it again, before the error goes on |

How a part gets what it needs

| Way | It fits when | What it costs |
| --- | --- | --- |
| **Constructor injection** | The part always needs it. This is the usual way | A long list shows that a part has too many jobs. That's a sign, and not a fault of the list |
| **Handed in with the call** | It differs from call to call | Every caller has to have it |
| **A factory that gets injected** | The part makes many of them, or only later | Whoever calls the factory owns the result. Write that down |
| **A container** that builds the parts from a list | Many parts, with a few kinds of lifetime | The wiring is no longer in sight. Check all of it at the start, and not at the first use |
| **Looked up in a global place** | A framework calls you, and hands nothing in | Nobody sees who needs it. Tests share it by accident. Keep it at the edge |

How it shapes the parts
- **Ownership is a tree.** Every long-lived thing has one parent, up to the composition root. Draw it. A thing with two parents has no owner.
- **Making and using are two jobs.** The root makes and connects. The parts use what they were given.
- **What lives longer never holds on to what lives shorter.** Otherwise a request, or a plug-in, stays alive because something in the core still points to it.
- **Start first what depends on nothing, and stop in the reverse order.** Whoever uses something goes before what it uses.
- **A plug-in gets its own branch.** Whatever it registers, starts or opens is recorded there, so that taking it out takes all of it along.

Rules
1. **Every thing that has to be ended has one owner, by name, in the design.** What breaks: two parts close it and one of them crashes, or nobody does and it leaks.
2. **A borrower never ends it.** What breaks: the first one that finishes takes it away from all the others.
3. **Whoever injects something says whether it's lent or handed over.** Lent is the usual case. What breaks: the receiver closes a shared connection.
4. **Cleanup is part of the contract:** what is true afterward, how long it may take, and what a call after it does. What breaks: every caller guesses.
5. **It can run twice, and it finishes.** One failing step doesn't keep the next ones from running. All errors get reported at the end. What breaks: the first error leaves everything after it open.
6. **A stop has an order:** take nothing new, finish or save what is owed, end what you own, let go of what you borrowed.
7. **A stop has a limit in time, and an answer for what isn't done by then.** What breaks: the program hangs, somebody kills it, and what was owed is gone without a trace.
8. **A background task has an owner, too.** Whoever started it waits for it. What breaks: it goes on writing after its part is gone.
9. **A subscription is something you own.** Whoever subscribes, unsubscribes. What breaks: the publisher keeps the listener alive, and calls it after its end.
10. **Don't leave it to the garbage collector.** It frees memory at some point. It doesn't know about the connection, the order, or what is owed.

Steps
1. List what lives longer than a call: connections, pools, threads and tasks, files, locks, caches, subscriptions, plug-ins.
2. Write beside each: who makes it, who owns it, who borrows it, how long it lives.
3. Draw the tree, up to the composition root. Fix every thing with no parent or two.
4. Go through the start: what if the third thing can't be made?
5. Go through the stop, from the top: what is owed, in which order, and in how much time.
6. Go through the swap: one plug-in or one connection goes while others are busy.

What to write in the design
- In the entry of each part: what it holds, who ends it, and in which order.
- For the whole: where the composition root is, the order of the stop, and its limit in time.
- What a caller sees when it uses something after its end.

What to look for in a plan
- A part that builds its own connection, clock or client inside. Nobody can replace it, and nobody sees who ends it.
- `close` in a borrower.
- A task or a subscription without a line that ends it.
- A cleanup that stops at its first error.
- No test for a start that fails halfway, for a second cleanup, or for a stop with work under way.

Watch for
- **"The container does that."** It ends what it made, in its order. What was made by hand beside it has no owner.
- **Everything lives as long as the program,** because that was easiest. Then a swap or a second instance is impossible later.
- **A shared thing without a name for its owner.** "The first one makes it, the last one closes it" needs a count, and the count is the owner.

Example
- A parcel service has a program with a pool of database connections, a carrier plug-in and a job that sends texts.
- The root makes the pool, and lends it to the plug-in and to the job. The plug-in owns its own connection to the carrier and its subscription to "parcel left".
- When the carrier is taken out: the plug-in takes no new parcels, saves the ones it still owes, unsubscribes, and closes its connection. The pool stays, because it was only lent.
- When the program stops: the job and the plug-ins first, and the pool last. After thirty seconds, what isn't sent stays saved as "owed".

Done when
- Every long-lived thing has one owner in the design, and you can say what ends it.
- Start, stop and swap have been walked through, each with one failure in the middle.

Then open
- `cache/principles/grasp.md` when it's open who should create something
- `cache/extension/microkernel.md` for plug-ins
- `cache/concurrency/structured_concurrency.md` for tasks that share an end
- `cache/objects/creational.md` when what gets made has to match
- `subjects/work_in_the_background.md` for work that is owed
