# The incident loop

Purpose
- Stop the harm, get people working again, put right what went wrong, and make it less likely to happen again.

Use it when
- Somebody can't do what they were promised
- Wrong data is being written, or wrong messages go out
- Somebody can see or change what they shouldn't

**This loop doesn't wait for the others.** Steps 1 to 6 need no plan, no check by the architect and no patch. A part without a design doesn't get one first, and a role that isn't running holds nothing up. What was changed in a hurry goes through the build loop afterward.

| Step | Whose turn | What happens | What is written down |
| --- | --- | --- | --- |
| 1. Notice | Whoever sees it: a user, the owner, an alarm, an agent | Tells the project manager at once. What a person reports counts, also when every check is green | Who can't do what, since when, and how we know |
| 2. Size it | Project manager | Opens an incident ticket. How bad is it, and how fast does it get worse? Names the one developer who may touch the live system. Holds every other change to that part, also a release. Tells the owner | Who does what, and when the next look is |
| 3. Stop the harm | Developer | Takes the smallest step that keeps it from growing: pause it, switch it off, hold it, or go back. Does only what `special_instructions/live_system.md` allows, and asks the owner itself for anything else. First saves what that step would wipe out | What was done, with the time, and what the system shows now |
| 4. Get it working | Developer, and another agent checks | Goes back, takes a way around, or repairs a clean copy of what is live. The other agent does what a user does | What works again, and for whom |
| 5. Tell people | Project manager writes it. The owner agrees, and sends it | Starts with step 2, and goes on until the end. What is affected, what they can do now, and when they hear more | Who was told what, and when |
| 6. Put it right | Developer lists, owner decides | Goes through everybody and everything that was touched. Each case is right, wrong, missing, doubled or unknown | The list, with somebody who has each open case |
| 7. Ask why | Developer | On a ticket of its own (`project-manager-problem.md`): what set it off, what made it possible, and why did nobody notice sooner? | The cause, and what shows it |
| 8. Change something | Architect sorts | See "What it becomes" | The answer, and the reason |

**The incident closes after step 6,** when nobody is harmed any more, and every case is settled or somebody has taken it. The question why goes on by itself, when it was serious, when a user noticed first, or when it has happened before.

## Rules while it's broken

- **Stop the harm before you look for the cause.**
- **One agent acts on the live system at a time.** The others look, and tell that one what they see. Two repairs at once undo each other.
- **Asked for, in effect, and seen working are three different things.** After each step, look at what the system does now, and at what a user sees now.
- **No answer means unknown.** Don't send, pay or book anything again before you know what became of the first try.
- **Repair what is live, and not what is in the shared folder.** That folder also holds finished pieces that nobody has released, and half-written ones. Take a clean copy of the commit that is live. Afterward, bring the same repair into today's code, or the next release brings the fault back.
- **Until the harm has stopped, everybody writes comments,** each with the time. The project manager holds the ticket, and moves them into its tables before it closes.
- **Look at today's data before you go back.** The new version may have written something that the old one can't read.
- **Nobody corrects people's data by hand.** Wrong data gets a list first, then the owner's yes, and then a change that is recorded.
- **Names and other private details stay off the ticket.** A number that leads to the case is enough.

**When somebody has got in, or has seen what they shouldn't:** the project manager and the developer open `cache/incidents/security_incident.md` first, each in their own folder. Close that one way, and keep the traces before anybody cleans up. Tell only the owner and the project manager. In a public repository, the ticket says that there is an incident, and nothing about how it works. What the law asks for after a leak isn't covered here. Ask the owner at once, because there can be deadlines, and write down when it was noticed. Their country's data protection authority takes such reports, often through a form that leads step by step. Whether it's needed, that authority or a lawyer can say.

## What it becomes

| What you found | What it becomes |
| --- | --- |
| The design promises it, and the code didn't do it | A defect: the build loop, with a test that would have caught it |
| The design can't keep its own promise, or never thought of this | A design change. The architect has the turn, and the owner when a promise changes |
| Nobody noticed for hours | A check or an alarm that would have told somebody |
| A supplier failed | What the team does the next time, and a question to the owner about the contract |
| It can't be fixed now, or it isn't worth it | A known fault: how to recognize it, a safe way around, what that costs, and the day on which somebody looks again. The owner agrees to live with it |
| It works the way it was agreed | Nothing changes. Whoever reported it hears why |

**Ask what made it possible, and not who did it.** "An agent made a mistake" isn't a cause. What let the mistake through is one.

## When it doesn't go straight through

| What happens | What to do |
| --- | --- |
| It breaks, and no agent is running | The alarm reaches a person. The owner follows their page, and starts the project manager |
| The project manager isn't there, or doesn't answer | Whoever noticed takes step 2, and says so on the ticket |
| There is no second agent for step 4 | A person does what a user does, such as the owner |
| The owner can't be reached | Do what `live_system.md` allows without asking, and nothing else. Write down which ways you tried. When Claude Code stops you at a step that the file allows, don't look for a way around it. That step was never allowed in its settings, and it waits for the owner |
| There is no `live_system.md`, or it doesn't cover this | Nobody changes the live system without the owner. Try every way to reach them, and get the next step ready |
| It works again, and nobody knows why | Then the cause is unknown, and it can come back. Save what there is, and go on with step 7 |
| The developer who had it is gone | The next one reads the ticket, and looks at what the live system shows before doing anything |
| It breaks again after the fix | The cause was another one. Open the ticket again, and link the old one |
| Two things break at once | Two tickets. The project manager says which goes first: harm before inconvenience |
