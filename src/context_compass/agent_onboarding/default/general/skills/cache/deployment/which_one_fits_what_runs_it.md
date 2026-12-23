# Which one fits: what is it built with, and where does it run?

Purpose
- Settle what the software is built with and where it runs by what it has to keep, and tell the owner what that costs each month.

Use it when
- Step 7 of the design conversation: "What do we build it with, where does it run, and what does that cost each month?"
- A developer proposes a platform, and the architect has to decide.
- Something needs a place to run, such as a nightly import or sending messages.
- Somebody says "serverless", "cluster" or "it scales", and nobody has named the goal that needs it.
- The bill is higher than what the owner heard.

The options

Start at the top. Go further down only when a goal or a number asks for it.
- **One application and one managed database.** The plain way. One release, and one place for every rule. "Managed" means that the provider runs the engine.
- **The same, and a small worker.** The plain way for work that can wait. A second process from the same release does it.
- **Several copies of the application** behind one entrance (load balancer). One of them may fail.
- **Functions (serverless).** The provider starts your code for each request, or on a schedule.
- **A queue in front of functions or workers.** It holds a burst until they get to it.
- **A managed job or container.** The provider runs a whole process: a job until it's done, a container for as long as it's needed. The plain application can run in a container, too.
- **A workflow engine.** It remembers how far a piece of work with several steps has come.
- **Separate services.** Each one has its own data and its own release.

Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| 1. What does the config say about `deployment`? | `locked` | Use what is on the list. When it fits badly, say so once, with the reason. The owner decides |
| 2. Which facts have to change together? | Some do, such as the slot and the booking | One database, and one transaction. Settle this before you talk about what runs the code |
| 3. What is running already? | A host with free room that can be kept apart, and somebody looks after it | Put it there. That can cost very little more |
| 4. What can wait, and for how long? | Messages may go out a few minutes later | A small worker |
| 5. How much comes in an ordinary hour, in the worst one, and after an outage? | About the same all day | One application, and a worker if something can wait |
| | Mostly nothing, then bursts that can wait | Functions, if the database and the suppliers can take the rate |
| 6. How long does one piece take, and what does it hold? | Long, or it holds connections, files or much memory | A job, a container or a worker |
| 7. How long may it be down? | A few hours | One copy, and a backup that somebody has put back once |
| | It has to survive the loss of a server | Several copies, and a standby for the database (a second one that takes over), because that one can fail too |
| 8. Who notices on a quiet Saturday that it has stopped, and who brings it back? | One person, who doesn't know the platform | The option with the least to look after. An agent sees nothing while its session is closed |
| 9. Where may the data go? | Some countries or providers aren't allowed | Strike these out first. Logs, backups and failed messages are places too. What the law asks for isn't covered here, so ask the owner |

Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| One application, one database | Rules have to hold at the same moment, and one team releases everything together | Heavy work takes the room away from people who wait |
| And a small worker | The host has room, and the load is steady | Nobody watches it. It can stop without anybody noticing |
| Several copies | A goal says that the loss of a server may not stop it | No goal says so. Then it only costs more |
| Functions | The work is short, comes in bursts and can wait a little, and there is no host with room | They would be busy all the time, or even the slowest answer has a strict limit |
| A queue in front | Bursts were measured, and don't fit into single runs | The database or a supplier is what's slow. More functions only push harder |
| A job or a container | Job: long work with a clear start and end. Container: something that needs its own process | A function or the worker does it in time |
| A workflow engine | Several steps wait for others, branch, and have to recover together | There is one thing to wait for. A table with a due time is enough |
| Separate services | A team of its own is held up by the shared release, although that is automated | They have to be released together anyway. Then you pay for the border and get nothing |

How to compare products

No product is named here, and no price. Look both up for the exact version, region and settings, and write the date beside them.
1. **Choose the family first,** such as "a relational database" or "a web framework". Name a product only where the choice is clear. Until then, the family is enough for the design.
2. **Ask the same ten things about each:** the problem that it solves, how well it supports the goals that matter most, the cost with learning and support, the license, who helps and looks after it, how long it takes to learn, how mature it is, how many use it, how well it fits with the rest, and how big it is.
3. **The goals that matter most come first.** If it can't keep one of them, the other nine don't make up for it.
4. **Take what the code uses and the people know,** unless it fails such a goal. What counts is who can bring it back, and not what an agent can write. For a language, a framework or a library that everything will rest on, open `cache/existing/which_one_fits_choosing_a_technology.md`.
5. **When you can't look up the answer that decides,** build a small trial for just that question.
6. **A framework brings questions of its own.** One for the web brings sign-in sessions and forged forms. The design has to answer them, even if nobody asked for them.
7. **A name leaves a lot open.** With "several copies", say how many, where, and how you know that one is healthy.

What each one costs

| Option | What you pay when nothing happens | What it grows with | What you look after |
| --- | --- | --- | --- |
| One application, one database | Both of them | The size that you choose | The application, the tables, the rights, and a restore that works |
| And a small worker | Little, if the host has room | The number of workers | Also the process, and the age of the oldest open work |
| Several copies | Each copy, and the entrance | The number of copies | Also how a sick copy is found and replaced |
| Functions | Timer, network, logs, and functions that are kept ready (warm) | Calls, also empty ones, and time multiplied by memory | Limits, rights, triggers (what starts them), and work that got lost |
| A queue in front | The same, and what it stores | Each message in and out, and each repeat | Also the messages that were given up |
| A job or a container | The smallest capacity that you set | Time and size | The start, the end and the memory of the process |
| A workflow engine | What it stores | Steps or time, depending on the plan | Old versions that are still running, and what a person has to repair |
| Separate services | A store, a pipeline and monitoring for each | The number of services | For each one a release, a restore, and somebody who answers |

The monthly sum for the owner has six lines:
1. What is always there: host, database, smallest capacity, timers, monitoring.
2. What grows with use: also runs that find nothing, repeats, and the provider's rounding.
3. Data: storage, backups, logs and how long they are kept, and what leaves the provider's network.
4. Other suppliers: messages, payments, signing in. When they're the same in each option, they don't decide. The owner still pays them.
5. The place to try things out. It's a second copy of some of this.
6. Hours for releases, updates and faults. Half an hour a month can outweigh the whole difference in hosting.

- **Compare only options that keep the same promises:** the same rules, the same deadline, the same recovery. One that drops work looks cheap.
- **Work the sum out again** for ten times the load, for a slow supplier, and for free room on a host that you have. Free room alone can turn the answer around.

The owner hears three things: the sum, who looks after it, and what is hard to change later. Hard to change are which facts share a database, the border between services, and whatever others already call. A worker or a second copy can still come later.

What combines, and what clashes
- **An application, and a worker from the same release.** The worker gets its own process and its own database connections. Then it can't take away what people wait for.
- **An application, and a few functions.** The short background jobs run there. The rules stay in the application.
- **Your own list of open work, and any runner.** Keep what is due in your database. Then a worker, a function and a queue can take each other's place.
- **One database for everything** makes "one slot, one customer" easy, and "it never stops" hard. Tell the owner both.
- **Clash: "it scales to zero", and a timer that runs all day.** The calls never go to zero. Storage, network and logs cost money anyway.
- **Clash: functions because they're cheap, and some kept warm because they start slowly.** The warm ones can use up the savings.
- **Clash: "managed", and "so it isn't our job".** The provider runs the engine. The tables, the rights, the limits and a tested restore stay with you. How much it takes over is different for each service.
- **Clash: a new platform and separate services in one step.** Those are two decisions.

What would change the answer
- The oldest open work gets older, or a burst doesn't fit before the deadline.
- Each finished piece of work costs more than before.
- The owner allows less time down, or the data may not stay where it is.
- A host with free room turns up, or the one you have is full.
- Another team has to release by itself.

In section 6 of the HLD, write the choice, the plain way beside it, the numbers behind both, and what would reverse it. A developer's proposal has the same four things.

An example, with made-up prices: a parcel service gets 60 bookings a day on 26 days, and texts people before the van comes. No slot may go to two people, so it's one application and one database, of the kind that the owner's other software uses. A text may be five minutes late, and the host has room, so a worker sends them. The host costs 25, the database 30, monitoring and logs 15, and a place to try things out 20. 1,560 texts at 0.05 cost 78. That's 168 a month. Two hours for updates at 50 each bring it to 268. The hours and the texts are the largest lines. So a cheaper host changes little, and a platform that takes more hours costs more. **Now one fact is different:** the host can't keep a second process running. Then a function on a schedule sends the texts, from the same list in the same database.

Then open
- `cache/deployment/serverless.md` for functions, queues, workflow engines and jobs, with the sums
- `subjects/work_in_the_background.md` for work that can wait
- `cache/storage/which_one_fits_choosing_a_database.md` when somebody proposes a second database, or another kind
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` before anything becomes a separate service
- `cache/existing/which_one_fits_make_buy_or_reuse.md` when a finished product could do the whole job
- `cache/running/recovery.md` for how long it may be down, and how much may be lost
- `cache/practices/the_same_everywhere.md` for what a container loses when a new one takes its place (developer)
- `cache/running/which_one_fits_who_looks_after_it.md` for question 8
- `subjects/running_it.md` for the account, the contracts and the place to try things out (architect)
- `cache/promises/suppliers.md` for the provider's terms (architect)
