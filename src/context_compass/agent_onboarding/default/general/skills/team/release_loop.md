# The release loop

Purpose
- Get finished pieces to the people who use them, and see that they work there.

Use it when
- Confirmed pieces are ready, and people can't use them yet
- The first go-live is two weeks away

It ends when everybody it's meant for can use it, an agent that didn't install it has seen it work, and the service ticket says what is live.

| Step | Whose turn | What happens | What is written down |
| --- | --- | --- | --- |
| 1. Pack | Project manager | Opens a release ticket, and puts the pieces together that people need together. What isn't ready stays switched off, or all of them wait | What goes out, for whom, and when |
| 2. Get ready | Developer | Names one exact version, and the checks that passed on that one. Installs it in the test place, and takes it back once. Says how to go back on the live system, and which event ends that, such as the first order in the new form | The version, the checks, what nobody checked, and until when going back is safe |
| 3. Try it | Project manager, with somebody who will use it | Lets them do a real task, in a place where nothing real can happen. Sorts each remark: it breaks a promise, it's a new wish, or it can wait | Who tried what, and what they could and couldn't do |
| 4. The yes | Owner | Agrees to this version, for these people, on this day, and to what would stop it. Says it to the developer who installs it, and names the action and the place, such as "Install version 1.4.2 on the live shop now". The project manager gives them that sentence, and says in which window to type it | The yes in their words, with the day |
| 5. Install | Developer | In a quiet hour in which the session is still open. People don't get in yet, where that's possible. Reads the version from the running system, not from the plan | What is installed, and since when |
| 6. Open | Developer | While somebody is there to look. When a mistake would hurt, only some people get it first, and they are the ones who use the risky part. The project manager tells everybody whose work changes | Who has it, and since when |
| 7. Look | An agent that didn't install it. With only one developer, the project manager | Does what a user does, all the way to the result. Then follows the first real cases, one by one | Each case: right, wrong or unknown |
| 8. Go on | Owner | Opens it to more people, waits, or goes back. For more people, it's step 6 again | The decision, and why |
| 9. Close | Project manager | Brings the service ticket up to date. Gives every old version and every switch a day on which it goes. Tells the design engineer what has changed in running it. When it was meant to make something better, puts the day on which somebody looks whether it did under "What is due" (`cache/running/did_it_help.md` in its folder) | What is live, since when, and what is left over |

- **Installed, open and proven are three different things.** Say which one it is. A quiet first day proves nothing when nobody has used the new part.
- **Having the key isn't having the yes.** The rules for the live system are in the project's `special_instructions/live_system.md`. They say who may agree to which kind of change. When they don't name this kind, it's the owner.
- **A kind of change can have a standing yes there,** such as a new text on a page. Then step 4 is one line that names it. It covers only what it names, and only when what it asks for has been shown.
- **A yes covers one action.** Another agent can't pass it on. When the developer is compacted or replaced before the work is done, the next one asks again. An owner can make it easier for themselves: when the command that installs is on the "ask" list in Claude Code's settings, the session stops there, and their click is the yes. What to tell them before it comes up is in `help_with_the_app.md`.
- **Whoever watches may stop it at any time.** Opening it to more people always takes the yes.
- **A small release takes the same steps, a line each.**
- **When it goes wrong and people are hit, it's an incident** (`incident_loop.md`). When it's taken back before anybody was hit, this ticket is enough.
- **Nobody needs this loop for a version that nobody depends on,** such as a trial on your own machine. The first go-live isn't one, because people depend on it from that day on. And a test place that can write to real people, or move real money, counts as live.

## Before people use it for the first time

Each of these is a piece in the plan, or a line on the plan ticket that moves to the service ticket on the first day (`project-manager-service.md`). Without them, nobody notices when something fails, and nobody may do anything about it.

| What has to be there | Who sees to it |
| --- | --- |
| A person who answers for the software, and the hours in which they can be reached. It can't be an agent, because its session ends | Owner |
| The rules for the live system, in `special_instructions/live_system.md`: who agrees to which change, and what the team may do without asking when something does harm and nobody answers. The form is `templates/live_system_template.md` | Owner. The project manager drafts them |
| A check from outside that does what a user does. When it fails, the tool that watches rings that person's phone by itself. No step may depend on an agent being awake | Developer |
| What happens when the alarm comes at night and nobody answers | Owner |
| One place where people turn to, and somebody who reads it every day | Owner |
| A backup that somebody has put back once, with the time that it took | Developer |
| "Running It" in `src_architecture.md`: starting, stopping, going back, restoring, and the first steps for each alarm. An agent that didn't write it has followed it once | Design engineer |
| Old data that has to come along: moved once as a rehearsal, and compared | Developer |
| One page for the owner: what to do when it breaks and no agent is running, and how to tell that nobody is looking any more | Project manager. The owner tries it once |
| The owner has handled an unusual case alone, such as paying an order back | Project manager |

## When it doesn't go straight through

| What happens | What to do |
| --- | --- |
| One piece isn't ready, and the others are | It stays switched off. When people need them together, all of them wait |
| Somebody finds a fault at step 3 | When it breaks a promise, it goes back to the build loop. The owner may accept it for now, with a name and a day on it |
| Going back isn't safe any more, and something is wrong | It takes a repair forward. That's an incident |
| Nobody has used the new part yet | It's unknown, and not fine. Send a case of your own through, or wait |
| The owner is away | What `live_system.md` allows goes out. The rest waits |
| There is no test place | Before the first customers, the team builds one (`cache/practices/a_place_to_try_it.md`). Until then, the developer installs it on their own computer, with made-up data, and writes down what that can't show. The owner hears it before the yes, and only a few people get it first |
| Two releases change the same part, or go through the same supplier | One after the other. Otherwise nobody can tell which one broke it |

## Software that people install themselves

For a library, a command-line tool or an app, five things are different:

- A version that is out can't be taken back. There can only be a newer one.
- Before the yes, somebody installs the exact file in a fresh environment, and uses it there.
- A few volunteers get it first, as a pre-release.
- When it's out, somebody installs it from the public place, the way a stranger would.
- Old versions stay in use, so "what is live" has more than one line.
