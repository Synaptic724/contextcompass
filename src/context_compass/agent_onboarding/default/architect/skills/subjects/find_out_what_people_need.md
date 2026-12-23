# Find out what people need: design version

Purpose
- Learn what people are trying to get done and where it goes wrong today, before anybody talks about features.

Use it when
- A design starts, and you're about to ask the owner which features to build.
- You're about to write "users want", and nobody has seen it or said it.
- People agree on a feature, but not on what it would improve.
- Something passes its checks, and people still can't get their work done with it.

Don't use it when
- A law, a contract or an agreed rule already fixes the result. Agree how to check it. Only the way to meet it can still be open.
- Somebody already looked at these people, this task and these conditions, and the change is one narrow detail. A short requirement and one check of the real result are enough.
- No answer would change what gets built.

Ask first
- Ask what happened the last time. An opinion tells you what somebody prefers. It doesn't tell you what they do.

| Ask the owner | If the answer is | Then |
| --- | --- | --- |
| When did somebody last do this? What did they want to get done, and where did they stop or ask for help? | A goal, a route or a device that you didn't expect | Have the owner, or somebody they name, watch that work before you shape a screen |
| | They knew what to do, but nobody could tell how it had ended | The path is what's missing. Write it out, with every ending |
| What do they do today to get the same result? What do they do when the system is down? | It works, or it would with clearer words or a little staff time | Make it one of the options. Building nothing more can win |
| | It breaks a known promise, in a way that you can repeat | Agree the exact correction. Don't research it again |
| What will be better once you have this feature? | People disagree | The need is still open. Don't design the feature yet |
| | One result that everybody recognizes | Write down the result. The feature is one way to get it |
| Who else touches this work, or pays for it when it's late or wrong? | People who aren't in the conversation | Add them by role, with what you don't know about them |
| Who has to manage alone, and when is it fine to ask for help? | Alone | Check it without help, on the devices and with the assistive technology (such as a screen reader) that they use |
| | Help is fine | The helper is part of the design: when they're there, and what they may say |
| What do they use it on? Which phones and computers, how old, and on what kind of line? | Old ones, or a weak line | Write down the oldest one that has to work, and what has to work without a line. The developer builds and tests for that |
| Will people send files, such as photos? | Yes | Settle which kinds, how large, how much for each person, who may send and see them, how long they stay, and what happens with a harmful one. The developer needs all six (`cache/risk/files_from_strangers.md`) |
| Which guess would waste the most if it's wrong? | People may not understand it, trust it or act on it | Have them try a real task before the owner commits |
| | The system may not be able to keep the promise | Have a developer try that part for real first |

What it costs
- Time from the people who do the work, and from somebody who watches and takes notes. Whoever is watched or recorded agrees to it first, and knows what it's for.
- It pays when a different answer could cancel or change a big piece of work. It doesn't when the answer comes after the decision.

How it shapes the parts
- The system responds to events outside it, not to screens. The same event can arrive by web form and by phone. It's still one event with one rule.
- Decide what each person is in the design:
  - Somebody outside, who notices or decides something. The design doesn't say how (a terminator).
  - Somebody who only carries a request (a handler). The clerk types in a phone order, but the caller has the need.
  - Somebody who does a step that the design has to lay down. Then the step is inside, whoever does it.

Rules
- Write the need without naming a screen, a button or a feature. If you can't, you have a solution and no need yet.
- Keep three things apart: what was seen, what somebody said, and what you guess. Mark each need with one of them, and with the role it came from. Never write a guess as if a user had said it.
- The owner settles the rules of the business. What users do is another matter. The owner's picture of it is something said, so ask when they last saw it.
- You can prepare questions, sort what people report and sketch alternatives. You can't stand in for a user. What people decide and do has to come from them.
- Keep the answer out of the question. Don't ask "You thought it was sent, right?" Ask "What would you tell the person who's waiting, and what tells you that?"
- Find more than one explanation before you choose a fix, and say what would tell them apart. Somebody who goes back to a page may be lost, checking or comparing.
- A few people can show that a step breaks. They can't show how often. A survey or a log on the website misses everybody who never got there.
- Describe a group of users by goal, by what they know, and by the conditions they work in. Add a trait only when it changes a decision. A persona made of guesses helps you decide whom to ask, and nothing more.
- For every event, ask what happens when it doesn't come. That's how you find the offer that nobody answers.
- When you can't learn something in time, write it down as open, and commit only to a step that's easy to undo.
- When there's no last time, because it's a library that nobody uses yet, `cache/contracts/a_package_for_others.md` says what to ask instead.

Steps
1. Name the decision that the answers will change. Agree which result would make the owner stop, cut or change the plan.
2. List the people by role: who does the work, who is affected without touching it, and who sets the rules.
3. Walk through the last ordinary case and the last one that went wrong. Start before the screen, and go on after it. Ask what they did next, and whom they called.
4. Hold the story against something else: the written procedure, the saved records, another person who does the work. The procedure says what's meant to happen, and the work can differ. A conflict is your next question.
5. Write each need. Then write a requirement: what a person can do or say, in which situation, so that somebody can check it.
6. Draw the edge: a statement of purpose, a context diagram (the roles and systems outside, and what goes in and out) and an event list.
7. Read it back to the owner and to people who do the work. Ask what's wrong with it.

What to write in the design
- The purpose, in one paragraph: what the system is responsible for, and what it isn't.
- Each role with its goal and conditions, and who hasn't been heard.
- Today: the ordinary case, the last failure and the workaround.
- Each need: what happened, who saw it or said it, the requirement, and how to check it. Leave out names and private details.
- The events, named from the outside: "Customer sends a parcel back", not "Return form received".
- What's fixed and by whom, what's still open, and what would settle it.

What to look for in a plan
- Every piece names the need that it serves.
- Two checks, because neither proves the other: the right result is saved, and the person can tell what it is.
- A refused, lost or late result ends in something that the person can act on.
- The requirement hasn't turned into one particular screen.

Watch for
- Success after a hint. It shows where the words could be better. It doesn't show that people manage alone.
- People who leave a page. They may have given up, changed their minds or picked up the phone.
- A trial that works. It answers one of four questions: do people want it, can they use it, can it be built and run, and can the owner keep it up. The others stay open.
- More and more questions, while a known need waits.

Example
- A parcel service asks for a live map of its vans. Last week a customer called at noon to ask when a parcel would come. The clerk couldn't reach the driver, and called back at three.
- Need: a caller gets a time to plan around while still on the phone. Requirement: the clerk can give a time and say how fresh it is, even when the driver doesn't answer.
- The map is one way. A list of finished stops is another. So is a message from every driver who falls behind.
- Still a guess: callers want a time. Some may want to change the address. Listening to a few calls, in a busy hour too, would show it.

Done when
- You can say who needs what, and in which situation, without naming a feature.
- Each need was seen or said by somebody, or it's marked as a guess.
- The current way, in its best form, is one of the options.
- The owner has corrected the purpose, the roles and the events.

Then open
- `cache/people/which_one_fits_discovering_user_needs.md` when you don't know whether to watch people, write out a path or settle a rule with examples.
- `cache/people/user_centered.md` when the goal or the barrier is unclear, `cache/people/use_case_driven.md` when the endings are, and `cache/people/behavior_driven.md` when people disagree about a rule.
- `cache/risk_first/which_one_fits_deciding_what_to_build.md` when nobody knows whether the idea would help at all.
- `cache/data/structured_analysis.md` to do the context diagram and the event list in full.
- `cache/screens/several_languages.md` when not everybody reads the same language, before the first text is written.
- `subjects/goals_that_can_be_checked.md` next, for how good is good enough.
