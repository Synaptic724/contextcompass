# How much an agent can carry: planning version

Purpose
- Cut and hand out work so that no agent runs full in the middle of a piece, and so that the next one can go on from what is written down.

Use it when
- An agent asks for something that was settled an hour ago, or its conversation was summed up in the middle of a change.
- You're about to hand out a piece, and can't say whether one session is enough for it.
- Somebody wants three more agents to make it faster.
- The first pieces are done, and you want to know what the next one will take.

Don't use it when
- A piece like this one has fit into one session before. Then hand it out.
- The question is about money. That's `subjects/what_it_costs.md`.

Ask first
- The owner: Have you set how full an agent's window should get in this project? If they have, go by that. This page names no number, because each owner sets it for themselves.
- The developer: Is the cause known, or the way to do it? What do you have to read whole?

What fills a window
- Nearly everything that an agent reads, writes, thinks and gets back from a tool stays in its window, and each step sends all of it again. The agent gets less exact while the window fills, and not only at its end.
- It fills with other things than you'd expect. In one small repair, a developer's window held this when its plan was ready:

| What | Share |
| --- | --- |
| What was loaded and read at the start: the program's own part, the rules, the skills | 58 percent |
| Its own thinking | 25 percent |
| Throwaway code that proved the cause, commands, and what it wrote down | 12 percent |
| The docs and the code of the piece | 5 percent |

- That was one piece, and it's no limit for yours. But it's a hint that the number of changed lines says little about a piece, and that how much has to be found out says more.

The rules that make it what it is
1. **Make the piece smaller, and never the reading.** What a piece needs is read in full: the start, the documents that its ticket names, the methods that it touches, and the code that it changes. When all of that is too much for one window, too much is in the piece. An agent that skips a page guesses instead.
2. **Plan one piece for each developer's window,** until your own numbers show that two fit. What is left over from the last piece distracts from the next one, and every step sends it again.
3. **Split finding out from building, when nobody knows the cause or the way.** The tries fill the window, and whoever builds needs only their result. The first ticket ends with the reason and a test that fails. The second one is the repair.
4. **Cut where the result stands outside the window:** a part of the ticket is filled in, or a commit passes its tests by itself. Never cut inside a change. The next agent would find it half-built, and would have to guess.
5. **End at a finished step, and not at a number.** Nobody tells an agent how full its window is. In the desktop app, it can look for itself, with one of its tools. When it's told a limit that is too small, it may stop early, and write a handover that nobody picks up. So plan smaller pieces, and don't tell an agent to save.
6. **Nothing that counts stands only in the window.** A conversation can be summed up at any moment, also while its agent waits for somebody. The summary can drop details from the beginning, and it doesn't hold the files that were read. A limit that was only said in the chat, such as "don't push yet", can be gone too. It belongs on the ticket, and in the owner's settings when it must never break.
7. **A summary belongs between two pieces, and not inside one.** Inside, the thread is lost, and everything has to be read again before the work goes on. Between two pieces, the owner can start one with `/compact`. The agent keeps its name, and needs no new yes.
8. **Keep long output out of the window.** A test prints a few lines, and the rest goes into a file. For a wide search or a long log, the agent can send a helper with a window of its own (a subagent), and gets back only the answer. A fresh helper knows nothing of the conversation, so it needs the goal, the limits, and the form of the answer. The other kind, a fork, begins with the whole conversation, and so with a window that's just as full. What the agent changes or relies on, it still reads itself.

After a summary, and for every fresh agent
It reads all of this again, in this order. A summary tells what was in a document. It isn't the document.
1. Its start, as the list of its role says
2. The ticket, with every comment
3. The documents that the ticket names. The big ones have an index, so there it's each section that the ticket names, to its end
4. The methods whose question the piece touches, each one whole: one to three, and for a design everything that was chosen
5. The code that it's going to change

Then it goes on with the line "Next". Plan this reading into every piece that has a cut in it, and let nobody shorten it.

What has to stand on the ticket at a cut
- What is done: the commit, and the check that shows it. What comes next, as one action.
- What was decided, and why. What was tried, and why it failed, or the next one tries it again.
- What is open: files that aren't committed, and what nobody has checked. A line counts as open until something shows that it works.
- What has to be read to go on, by name. The exact command for the tests, and which one takes long.
- What the owner has forbidden. A yes doesn't move along. The next agent asks again.

It's enough when a fresh agent can go on with the ticket, and with what it names.

Is it too big?

| Before it starts | While it runs |
| --- | --- |
| "Find out why, and repair it" stands on one ticket | It asks for what the ticket says, or tries again what has failed before |
| It needs the documents and the code of parts that have little to do with each other | A lot has happened, and its part of the ticket is still empty |
| No single test or example shows that it's done | It says "finished", and lines on the list are open |
| It changes rules in several parts | Its conversation was summed up more than once |

When it shows while it runs, let the agent finish the step and write down what follows. A fresh session goes on. What nobody has begun becomes a piece of its own.

Several agents at once
- Each one brings its own start, and needs somebody who checks. Each message to an agent sends its whole window again.
- On a subscription, all of them use the same limit: every session, every helper and every run in the cloud. When it's used up, everybody stops (`subjects/when_the_limit_is_reached.md`).
- Fewer are faster when they'd all run into the same fault first, change the same files, or need the same checker or computer. 16 agents on one big task once repaired the same fault, and overwrote each other.
- So add one only when ready pieces wait that have nothing to do with each other. How many may be open is in `subjects/keep_work_flowing.md`.

How to run it with this team
- **Measure.** For the first three pieces, look at how full the agent's window is, and with what: once after the start, and once after each step. In the desktop app, one of your tools shows that, also for another agent's session while it works. In a terminal, the owner types `/context` in that session. There, `/usage` shows at the end what was used in all. That's far more, because every step reads the window again. Write both on the ticket. When somebody asks about a piece that nobody measured, say so, and give the numbers of the most similar one. Measure the start again after an update of the package.
- **Plan.** Estimate from the most similar piece so far, step by step for the same role. Add up the start, what has to be read whole, and what the agent works out by itself. The last one is the doubtful one, so give it a range. Don't count four characters for each token. It takes more tokens than that, also because line numbers count.
- **Get ready.** List everything that has to be read, and leave nothing out to save room. Write on the ticket after which step another session could go on.
- **Look.** When a step took twice what you expected, see what filled the window. Tries: split off the finding out. Output: put it in a file. Reading: it was needed, so cut the next piece smaller.

What it means for the budget
- After more than an hour without a step, reading the window costs about 40 times as much in the first one, because everything that's still in it is stored again. With an API key, it's after five minutes, and about 25 times. (List prices for Opus 5.6, December 2026.)
- A cut hardly changes the bill. So cut for the sake of the work.

What changes for the other roles
- Architect: while a design is worked out, it looks wide first. Once the owner has chosen, it opens the whole design version of everything that was chosen, also when that's more than three. That isn't too much. It's the work, so plan a session for it.
- Developer: fills in its part of the ticket as soon as it knows something, and before it waits for anybody.

Watch for
- "The window is huge, so it fits."
- "I left that page out, to save tokens."
- An agent that calls a piece impossible before it has tried. Agents misjudge that often. Let it try the riskiest part first.

Done when
- The estimate for each of the next pieces rests on pieces that were measured.
- No conversation was summed up in the middle of a change.

Then open
- `subjects/cut_and_order_the_work.md` to cut by results first, and only then by size.
- `team/build_loop.md`, "When it doesn't go straight through", when a piece has to be cut while it runs. When that moves a promised day, also `working/replan.md`.
- `working/start_an_agent.md` when a fresh agent has to take over.
- `cache/running/agents_outside_a_session.md` when it should run while nobody is there.
