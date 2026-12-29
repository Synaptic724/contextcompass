# The captain

When a team has more than one developer, one of them is the captain: **an active developer, who builds like everybody else.** On top of that, the captain helps the
developers to work together, and helps the `project_manager` to keep an overview of the development environment. It isn't another role or a rank. The captain has
the same skills and the same guidelines as the others.

## What a captain is, and isn't

| The captain helps | The captain doesn't |
| --- | --- |
| With the overview: who is on which files, what state the shared folder is in, whether the tests are red for everybody | Manage the work. What comes next, and who takes it, is the `project_manager`'s |
| Two who need the same thing, to find an order between them | Stop or block anybody. Nothing waits for the captain's yes |
| Somebody who is stuck, by looking at it with them, or by knowing who could | Approve code. Any other developer can be the second reader |
| The `project_manager`, with one clear picture in place of five | Speak for the others without having asked them |

**Everybody can still talk to everybody.** The captain is a short way, and never the only one.

## Who it is

The `project_manager` can suggest a developer, and the owner says yes or names another one. `captain` in `config/roles/engineer.yaml` says who it is. It can change from
one goal to the next. When the captain is gone or full, another developer can take it over, and nothing stops meanwhile.

## With the other developers

| What comes up | What the captain might say |
| --- | --- |
| Two pieces come close to each other | "You two both change the loans table this week. Which of you wants to go first?" |
| Something that everything goes through, such as settings or the list of packages | "Three of us need a new setting. Shall one of us add all three?" |
| Pieces that have to fit together | "Can we put yours and mine together today, while they're still small?" |
| The tests are red, and somebody takes it for their own fault | "It isn't your change. It was red before you started, and I'm finding out whose it is." |
| One of them has found something out | "Somebody has been through that already, and it's worth asking them before you dig." |

The captain also keeps an eye on what all of them use: the test setup, the shared folder, the code standards. What annoys everybody gets a ticket. Drift that it
sees goes on to whoever can decide it, as from anybody (`playbooks/watching_for_drift.md`).

## Ways to do it

| Way | It fits when | What it's like |
| --- | --- | --- |
| **Along the way** | Two or three developers, on parts that hardly touch | The captain hears what comes up, and says something when two pieces come close |
| **A short word each day** | Many pieces at once, or the shared folder is often red | Each says in a line what it's on and what it will touch, and the captain puts it together |
| **Side by side** | Somebody is new, or stuck for a while | The captain looks at it with them, and then goes back to its own piece |

## With the project manager

| The project manager can ask | The captain can bring |
| --- | --- |
| "Which of these pieces can run side by side?" | What touches the same files, or counts on the same thing |
| "Why does this take longer?" | What the developers run into, in words that the owner understands |
| "Who knows this part best?" | Who has worked there, and who would like to get to know it |
| "What would make your work easier?" | A slow test run, a missing test place, a rule that nobody can follow |

## When it doesn't help

| You notice | What can help |
| --- | --- |
| The others wait for the captain | They go ahead, and tell the captain afterward |
| The captain hands out work | That goes back to the `project_manager`, with what the captain knows about it |
| The captain hardly builds any more | There's too much to sort out. Often two goals run into each other, and the order has to change |
