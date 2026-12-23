# User-centered design: design version

Purpose
- Shape the design around what people have to get done, and let what they really do change it while that is still cheap.

Use it when
- Nobody can show what people really do with the service, what stops them, or how they find out whether it worked
- People give up, take routes that nobody planned, or keep asking staff for help
- People get interrupted, use different devices, or depend on a keyboard, a screen reader, magnification or a phone call
- A request names a layout or a feature, and nobody can say which need it serves
- The result has to survive across screens, messages, staff and days
- The owner asks for user-centered or human-centered design by name, or the config locks it

## Don't use it when

- **Evidence already covers the people, the goal and the route, and the change is narrow.** Extend the design entry, and check the route that you touch. First ask what "it already works" is based on.
- **People read the answer correctly, and the answer is wrong.** Repair the rule or the contract first. No layout fixes a service that gives out the wrong value.
- **The open question is what the service owes after a refusal, a conflict or a lost answer.** Write use cases.
- **People disagree about a rule.** Settle it with contrasting examples, as in behavior-driven development.
- **It's a small repair with a known goal, and it can be undone.** A broad round of research would only hold it up.

The plain way is a short requirement that says what a person can do afterward, a few examples, and a check of the real outcome. When the config says `open` or `choose`, offer it beside this method.

When nobody can reach the users yet, work with the evidence you have, a walkthrough or a standard pattern for now, and write down the limits. That isn't enough to claim that a path with serious consequences works. Putting off a broad round of research is one thing. Putting off the one check that a promise depends on is another, so take that to the owner.

## Ask first

Pick the questions whose answers could change the design. Ask about the last time it happened, and about what people did next because of it. Don't ask which layout somebody likes. That tells you about taste, not about what they do.

| Ask the owner | What the answer tells you |
| --- | --- |
| "What would you build differently, depending on what we find out?" | Nothing: skip the research. Something: that is the decision the research has to serve |
| "When someone last did this, what were they trying to get done? Where did they stop, switch or ask for help?" | An unexpected goal, device or route: watch that task where it happens. A clear task with a lost result: that's a use case |
| "How do they find out that it worked, and what do they do because of it?" | The real goal is often behind the screen: a trip, a payment, somebody who has to be told. The design has to reach that far |
| "Who else does this, with which device and tools, and in what surroundings?" | The situations to cover. Ask about newcomers and regulars, people who only phone, and staff who get interrupted |
| "Who has to manage alone? Where is help from staff a normal way to finish?" | Alone: a finish with help doesn't count. Help is normal: the assisted route is part of the design, with its hours, its permissions and its privacy |
| "Who could we watch or ask, and who can arrange it?" | Nobody yet: every statement about users is an assumption, and you mark it as one |
| "What may the service never do, whatever the screen looks like?" | The constraints. They bind every option |

**The owner can settle what the service promises. The owner can't settle what users do.** What the owner says about users is a good start, and it stays an assumption until somebody has watched or asked them. An owner who uses the software too is one user, in one situation.

## What it costs

- **Before the code:** the time of users and staff, somebody to run the sessions, an accessible setup, and the analysis.
- **Afterward:** several routes, prototypes and their evidence have to be kept up to date. Findings age when people, tools or rules change.
- **In the running system:** fresh reads, and results that can be found again, can add delay. Measure the whole task in the real system before you trade them away.
- **In reach:** a small group can show that a flow breaks. It can't show how often. That needs a different sample and a different measurement.
- **What it buys:** you learn that the goal was wrong, or that a smaller change is enough, before anybody builds the wrong thing.

Choose the depth by the situation:

| Situation | Enough |
| --- | --- |
| A change for staff only, in a workflow that's known to work | A walkthrough with staff who do the work, the evidence you have, the agreed outcome, and a check of the access routes that the change touches |
| Self-service that crosses devices, staff or messages | Look at the work in every channel, compare a few interactions, and check the outcome after a failure and an interruption. Begin with one narrow journey |
| A business area that keeps changing, with exceptions that matter | Watch where people handle the exceptions, and write the rules as scenarios beside it. When a rule changes, check the claims about users again |
| A small team, or hardly any access to users | Only the decisions that matter most. Look for the people whose situation nobody has seen, and reuse earlier research. Name whose use still has no evidence |
| Many groups of users, or several sites | Choose the situations on purpose, and keep the differences visible. A claim about everyone needs broader evidence |
| Regulated work, or serious consequences | First the binding conditions for access, privacy and service, then the optional gains. Use safe test data, and check what the real service does |

## How it shapes the parts

The method doesn't ask for a particular structure. Modules in one program can carry all of it. It changes what the parts promise:

- **One part owns the current state, and every channel reads it there.** The page, the staff's screen and the messages then give the same answer. A cached list or an old message is no answer.
- **"What became of my request" and "what holds now" are two questions with two answers.** A request can have succeeded, and a later change can have replaced its result. Keep both, under different names.
- **The contract tells done, refused and not known yet apart.** A plain "OK" takes away what the person needs for the next step. So does one word such as "confirmed" that stands for two things.
- **Looking changes nothing.** Only a deliberate action saves. Before it does, the person sees what holds now and what would change, side by side.
- **One request has at most one saved effect, however often it's repeated.** After a lost answer, the person can find out what happened without doing it again.
- **A refusal leaves things as they were, and the person can see what holds now.** It says nothing about the other person who was faster.
- **A message that went out earlier belongs to the state at that time.** A reply to it must not act on a newer state. The same goes for a reply that can't be matched to one item, or that comes from a channel without permission to act for this person. Send people to a private route where they see what holds now, and choose again.
- **The route through staff is part of the design.** Staff find the same current state, read it out, and say what is still being checked.
- **Selection and keyboard focus follow the item, not its row.** If the item is gone after a refresh, put the focus somewhere useful, and say why and what's possible next. The service checks the item again when it saves.
- **Every access route gets the same outcome and the same protection.** Each channel shows only what its task needs.

## Rules

**The need**

- **State the need before any solution.** A need says what a person must be able to do in their situation. A requirement is a condition that you can observe and that the design has to meet. A solution is one way to meet it. When the sentence names a button, a page or a position, it's a solution. Go back one step.
- **Put changes of different sizes side by side:** a small repair, another interaction, and a change in the service or in what staff can do. Start with the smallest one that could meet the need. Keep the freedom to look around, if looking is part of the work.
- **Show everything that the decision depends on before the decision, on every access route.** A confirmation that shows it for the first time comes too late. If the terms or the item change before the person commits, show them again.

**The evidence**

- **Keep what was seen apart from what it may mean.** Write down the other explanations too. When they lead to different designs, get the observation that tells them apart before you choose.
- **Nothing that you generate is evidence about users.** Your own walkthrough can reveal a missing state and suggest the next question. It never counts as a participant. A colleague who tries a screen reader for the first time is no substitute either. They may find a button without a name, but they don't work the way people who depend on it do.
- **Look for the people whose situation could change the answer.** Look in every channel. A survey on the website only hears people who got to the website, however many reply. Being new, using an access tool and preferring a channel are three separate things. Write down where you looked and who you missed.
- **A persona, the profile of a group of users, is only as good as the records behind it.** Group people by what they do and the conditions they do it in. Point each trait to a record, or mark it as assumed. A persona made of assumptions is fine for deciding who to look for. Leave out the name, the photo and the life story, unless one of them changes a decision. When two people contradict each other, keep both: a shortcut that helps a regular can block a newcomer.
- **Check one kind of evidence against another (triangulation):** what people said, what they did, what was saved. Agreement reaches only as far as those records do. A conflict is your next question.
- **Match the method to the question:**

| You want to know | Do this | What it can't tell you |
| --- | --- | --- |
| How the work really happens | Watch it where it happens, in the busy hours too if they matter (contextual observation) | Why they do it. An observer can also change what people do |
| Why they do it that way | Ask about one action, right after it or at the next pause (contextual inquiry) | The full reason. It's their own account |
| What people expect and have been through | Interview them about a recent example | What they do now |
| What the service may do | Read the rules and records with the person who owns them | Where the work departs from the rules |
| Whether people can do it with this design | Give them a realistic task on it (a usability test) | Whether anyone wants it in daily life |
| Where people leave | Read the recorded events (analytics) | Why. A failed change, a choice to keep things and a decision made by phone can look like the same exit |
| How wide the range of experiences is | Run a survey, once you know what to ask | Anything about the people it didn't reach |

**Prototypes**

- **Make real only what the question needs (fidelity).** Write down what's real, what's simulated and what's missing. Do it above all when an agent made the prototype. Plausible content can hide which parts are simulated.
- **Change one thing when you want to know why.** Keep the records, the words and the actions the same. If you change several things at once, you learn whether the package works, and not which part did it.
- **Hold the tempting clue still.** If a change moves both the day and the place, and you want to know whether people notice the place, keep the day the same. Then only the place can tell them.

| Question | Make this real | What stays open |
| --- | --- | --- |
| What do people look at first, and what do the words mean to them? | Two paper views with the same records | Keyboard, screen reader, refresh, saving |
| Where does someone end up after a refresh, also with assistive technology? | A working page with real names, order and focus, and a refresh that moves or removes the item | Competing requests, and the devices and surroundings of other people |
| Do the user and the staff find the same result when an answer gets lost? | A test build with shared records, a way to drop an answer, a view for staff, and a later change by staff | The live provider, the staff's workload |

You can make paper views yourself. A working page or a test build is a piece of work for a developer.

**Sessions**

- **Give a neutral task with an everyday purpose.** It gives a reason to decide, and it leaves out the route and the right answer.
- **Agree before the session what counts.** Record these apart: the starting state and what the person already knew, what they opened first, what they first said they would rely on, why, any help with its exact words, the request, and the saved result.
- **Help changes the result.** "What are you looking for now?" is neutral, but note when you asked it. "Which line says where it goes?" points to the answer. When somebody has to operate the screen for a person who can't reach a control, that's help too.
- **Don't mistake practice for a better design.** People remember the first version when they see the second. Show each person only one version, with comparable tasks for everybody. Or vary which version comes first (counterbalancing).
- **Ask for reasons after the first choice.** Asking people to think aloud can change their pace and what they do. Do it in every version or in none.
- **Have somebody sit with people (a moderated test) when their reason could change the design.** An unmoderated test suits a flow that you already understand well, where the record alone shows the outcome.

**Access**

- **Check three things separately: can people reach and operate it, do they understand it, and did the service really do it.** Passing one says nothing about the others.
- **Use checks and people, where the decision depends on access.** Automated checks, and a try with the keyboard or a screen reader, find missing names, states and order. People who depend on these tools show what gets lost in real use, such as the meaning of an action after zooming.
- **Say which criteria you checked. Don't say that it conforms.** Conformance to WCAG needs the full set that applies, and a check in the browser says nothing about the phone, the staff or the place itself. For a flow where people review and save something, start with Keyboard (2.1.1), Focus Order (2.4.3), Error Prevention (3.3.4), Name, Role, Value (4.1.2) and Status Messages (4.1.3).

**Change**

- **Write down what would reverse the choice before you call it settled.**
- **When the code breaks a promise, restore the promise. When somebody wants another promise, change the design first, with the owner.** New words with the same meaning are ordinary upkeep. Dropping a route that people use alone changes a promise.

**When the owner names the method, or the config locks it.** The techniques, the prototypes and the rhythm can be light. These can't go:
- a real understanding of the users, their tasks and their surroundings
- users who take part while the design can still change
- evaluation with users that decides what changes
- going back to earlier work when the evidence changes the question
- the whole experience, beyond the screen
- several kinds of knowledge: design, the work itself, the technology, the rules of the service

If the owner asks for ISO 9241-210, check the full text before you claim any detail of it. When a delivery plan leaves no room for these, show the owner the conflict. The owner can change the plan or the requirement.

## Steps

1. **Find the decision.** Write one question, and the decision that it serves. "What do customers check after a lost answer?" chooses between clearer words, a fixed place to look, and a better handoff to staff.
2. **Describe the context of use.** For each person: what they have to get done, what they have with them, where they are, and what nobody knows yet. Include people who are affected without touching the software.
3. **Settle who meets the users.** You can't. The owner does it, or somebody the owner names. They decide how people take part, and what their actions meant. You prepare the question, the task, the recording sheet and the paper views.
4. **Settle consent and data before the first session.** People agree to the purpose, to what taking part means, and to who sees the notes and for how long. They know how to stop. Ask about recording separately, and think of people nearby who could be overheard. Use made-up records, and send no real messages. Before you read what was recorded, check that the consent allows giving it to an agent. Keep names, contact details and private reasons out of the summary.
5. **Have the work watched, then write the needs and the requirements.** Whoever meets the users watches it or asks about it. The table under "The evidence" says which method fits the question. Each requirement names the person, the situation, what they can say or do, and how it's checked. Put the constraints beside them.
6. **Draw the journey map.** Go through it stage by stage: find what holds now, look at something else, ask for the change, make plans with the result, turn up. Mark every place where the result passes from one screen, person or day to the next.
7. **Put the options side by side,** with the plain way among them. For each one: what changes, what it costs, and what evidence would speak for it. Users and staff can shape options with you (co-design). That pays when their own workarounds hold the knowledge. For one narrow question about a screen, watching a few well-chosen people can be cheaper.
8. **Try them.** Choose the prototype by the question, and let people use their own tools. While the design still moves, look for what to change (formative evaluation). Once it's stable, judge one fixed version against criteria that you wrote down before (summative evaluation). End a task when the goal is reached, the time is up, the person wants to stop, or going on could do harm or expose something private.
9. **Read the attempts in order, not the last screen.** Do it with whoever ran the session, and use the table after these steps.
10. **Take the narrowest next step that the finding supports.** If people chose right for a wrong reason, keep the order and change the words. If the focus jumped after a refresh, words won't help. If requests were sent twice after a lost answer, check the message and the service, because both can be at fault. Then check the rest of the journey, because a better first choice can make searching harder.
11. **Agree with the owner.** Show the decision, the reason, what is still unverified, and what would reverse it.
12. **Look again after the release:** an old message, a real phone, the route through staff, two people who want the last one. Look for work that has moved to the staff.

| What happened | What to call it |
| --- | --- |
| Right first choice, sound reason, no help | Unaided success |
| Opened something else first, then chose right, with a sound reason | Unaided success too. Looking isn't choosing |
| Wrong first choice, corrected alone | Own recovery. Keep the first choice on record. In real life they may already have told somebody |
| Right after a hint | Coached recovery |
| Right choice, wrong reason: "The top one is always the right one" | Right by luck. It fails when the order changes |
| "I'll wait until I can check" | Safe hold. That's good if you asked whether people hold back, and unfinished if you asked whether they get an answer. Decide which before the session |
| Nobody recorded it | Unknown. Report it as unknown: "Four of six succeeded, and two weren't recorded" |

Report the narrow counts. "Four ended on the right answer" can be true while only two of them understood it without help.

Measure three things apart: whether people reach the right outcome, the effort that it takes, and how it felt. Someone can feel sure and be wrong, or dislike a safeguard that they need. Give a time only together with the outcome, and list the attempts that didn't get there.

**When the situation changes later,** such as a second site, a new group, another language or a payment:
- Ask again what people need to know, even if the screen looks the same. When a shop opens a second pickup counter, "Thursday" is no longer enough.
- Write what people could rely on before, what they can rely on afterward, and why. Then go through the screens, the part that owns the record, messages already sent, the staff and every access route.
- Sort out the old records first. Give a record the new detail only when its history proves it. Somebody has to settle the unclear ones before the service gives directions from them.
- A request that somebody started on the old screen goes through the new review before it counts.
- Show the new detail early, while there's still only one possible value. That tries it out in a small setting.
- Plan the way back. Whatever gets withdrawn, people can still find what they already have.

## What to write in the design

In the HLD, or the SDD of the part:
- The purpose: what people can do afterward
- The situations that it covers, and the ones that nobody has looked at
- The needs, the requirements and the constraints
- The options, the decision, the reason, and what would reverse it
- The evidence: the task, the version, the access route, what happened before any help, and the strongest other explanation
- Personas, if they change a decision, with a record or the word "assumed" behind each trait
- A target number only with its conditions: which people, which task, which access routes, how much help, how it's measured

In the design entry, what people can rely on. For example:

| When this happens | What people can rely on | What shows it |
| --- | --- | --- |
| They look at something else, and come back after an interruption | Looking has changed nothing. They can tell what holds from what they only looked at | Watching people. Back and refresh on every supported route |
| They ask for the change, and it's possible | One request has at most one saved effect. Later they can find both its result and what holds now | The saved record, read on its own. The same request sent twice |
| Somebody else was faster | The request is refused. They can see what holds now, and keep it or look again | Two competing requests. What the person does next |
| The answer gets lost | "Not known yet" is never shown as "refused". The result can be found without asking again | A dropped answer, followed by a later change by staff |
| They use another access route, or the staff | The same steps, the same answers and the same protection | The names, states and order that the software exposes. Then people with their own tools |

Write which record and which decision a word belongs to. "Booked", "confirmed" and "current" say nothing alone. Write "where the parcel goes now", and "what became of Monday's request".

Name user-centered design in the entry, and say in its line "Details" where the requirements are. The project manager copies the name to the design ticket, and that opens the versions of the other roles. On the ticket: which checks need real people, who arranges them, and what waits for them.

## What to look for in a plan

| In the plan | What goes wrong | Ask for |
| --- | --- | --- |
| The success message appears when the request is sent | People believe it before the service has decided | A test that refuses the change, and one that drops the answer. Compare the screen with the saved record |
| A heading about now is filled from the result of the request | It's true about the past, and wrong about now | A saved change, then another change by staff. Open the first result again, and follow both values to the screen |
| Selection or focus is kept as a row number | After a refresh, the next action hits another item | A list that changes its order in a running page. What has the focus, and what would the next action change? |
| Every action has the same label, such as "Select" | People who listen, or see a small part of the page, can't tell what they are choosing | Labels that name the action and the item |
| Styling alone changes the order on the screen | A screen reader still gets the old order | A check of the order that the software exposes |
| Each channel checks on its own whether the change is possible | Two channels give away the same thing | One part that decides for all of them, and a test with two competing requests |
| The test ends when the last page appears | The first choice, the reason, the barrier and the saved result stay unchecked | One item, followed from the choice to the saved record and to what staff read out |
| A promised route is missing: the way back, the staff's view, the keyboard | A promise has changed, and nobody decided it | The route back in, or a decision by the owner |
| "The tests pass, so people will understand it" | Tests reproduce states of the system. Only people show understanding | An open check on the design ticket |

**When a report says that two channels disagree,** find three things before you judge: what exactly each one shows, what that value stands for, and what the design promises. They may have read at different times, one may show a stale copy, or one may show the result of an old request. An old result under a heading about now is a fault in the code. A proposal to stop showing old results at all is a change of the design, so find out first who needs them.

## Watch for

- **The answer hides in the question.** "You thought it was already done, right?" gives it away. Ask: "What would you tell the person who is waiting for you, and how do you know?"
- **A quick route that skips the review.** Somebody reaches "Pay" without hearing the new amount. The payment is valid, and it isn't what they agreed to. A shorter time to the last screen is worth nothing then.
- **Times from the people who finished.** Put the unfinished attempts, the extra calls and the repeated requests beside them.
- **Healthy totals.** A release can break the flow on phones while the desktop, the tests and the total look fine. Look at each route.
- **A message that counts as read because it was sent.** Keep sent, delivered and acted on apart. Decide what people and staff see when the provider is down.
- **Credit for the wrong cause.** Fewer complaints after a new layout can come from staffing, messages or a different mix of customers. Check each link before you claim it.
- **A plan or a frozen interface that fixes the interaction before anybody has watched the work.** Agree on the stable rules early. Leave room in the result contract for what the sessions show.
- **A simpler interaction that quietly changes a rule.** Saving when people only preview takes one step less, and it breaks "looking changes nothing".
- **A smooth summary that covers up what people did.** Check it against the record, above all when an agent wrote it.

## Example

A parcel service lets customers send a parcel to a pickup point instead of their home. Some complain that they waited in the wrong place. The owner asks for a progress bar.

- **Need:** "When I've asked for another place, I need to know where my parcel will be, so that I'm there." The progress bar is a solution, so it waits.
- **Two explanations:** people don't notice that a request was refused. Or they notice, and can't find the answer again the next day. The first asks for clearer results, and the second for a fixed place to look. One question the next day tells them apart: "Where would you go now, and how do you know?"
- **Requirement:** after a lost connection, a customer can say where the parcel goes, or that this is still being checked, without sending the request again.
- **Options:** the page says "We're still checking" instead of nothing (small repair). The order page gets a fixed line, "Your parcel goes to", read from the current record (another interaction). The help desk can look up the same record and read it out (the service).
- **Session:** one customer names the pickup point and is right, "because I pressed the button". That's right by luck. After a refusal, the same reason sends them to the wrong place. So the next session uses a refused request.
- **Decision:** the fixed line and the help desk, both from the same record. That answers both explanations, and clearer words alone would be gone the next day. The design entry says: "The order page shows where the parcel goes now, from the current record. The result of one request is shown separately, and never under that heading."
- **What would reverse it:** people find where the parcel goes without trouble, but keep losing the pickup points that they were comparing.

## Done when

- The need is written without naming a control.
- Each requirement names a person, a situation, what they can say or do, and a check.
- Each statement about users points to a record of real people, or says "assumed".
- The situations that nobody has looked at are listed in the design.
- A smaller change stood beside the one that was chosen.
- The design entry says what people can rely on after success, a refusal, a lost answer and a later change, on every supported access route and through staff.
- What would reverse the choice is written down.
- The owner knows which checks with people are still open, and has decided what waits for them.

## Then open

- `cache/people/use_case_driven.md` when the need is clear, and the path after a refusal or a lost answer isn't
- `cache/people/behavior_driven.md` when two people expect different results in the same case
- `cache/people/which_one_fits_discovering_user_needs.md` when you can't tell which kind of question is open
- `subjects/goals_that_can_be_checked.md` when a requirement needs a number
- `subjects/contracts_between_parts.md` when parts have to tell done, refused and not known yet apart
- `subjects/what_happens_when_it_fails.md` for lost answers and repeated requests
- `cache/screens/screen_patterns.md` when the interaction is settled, and the screen needs a structure
- `cache/screens/how_it_looks.md` when the interaction is settled, and the owner has to agree to a look
- `cache/describing/design_models_and_patches.md` when a promise that's already agreed has to change
