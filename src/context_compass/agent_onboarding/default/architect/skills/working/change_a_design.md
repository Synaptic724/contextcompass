# Change a design

Purpose
- Change what the design says in every place that rests on it, so that nobody goes on building or testing the old promise.

Use it when
- Something has to change in a design that exists: a wish, a number, an answer from the owner, or a line that turned out wrong.
- Two lines of the design can't both be true.
- The owner has edited the design themselves.

Open first
- The ticket, the lines that it names, and the decision behind them.
- When the change reaches several parts, or can't be taken back: "What to write in the design" and "An open design change" in `cache/describing/design_models_and_patches.md`. When stored data changes, or something that others use: `subjects/changing_what_exists.md`.

Steps
1. Would a sentence in the design become false? If not, it's no design change. Something new that leaves every line true goes straight into a design patch (`working/write_a_design_patch.md`). A value that is a setting just gets its new value. When that value was promised to somebody, the owner says yes, and it's written down.
2. List every line that would become false. Search for the words first, and then for the rule in other words: the first page, the goals, the parts, the paths and the decisions in the HLD and the SDDs, "What holds everywhere", every entry, the checks with their expected results, and the open design patches. This list is the change. Tell whoever is building on one of these lines right now: hold that part until it's settled, and go on with the rest.
3. Find every way in the code that does the thing, such as every way to cancel an order. A way that nobody names keeps the old rule.
4. Look for what gets missed most often:
   - a second rule about time that collides with the new one
   - a new state that an old rule or an old check doesn't know
   - something that arrives late, when things have moved on
   - something that arrives twice
   - private data that now goes out to somebody
5. Say from which day it counts. What happens to the records that are there, and to work that is under way? An old booking doesn't get the new rule by accident.
6. Get the sign-off for every new or changed promise, limit, or rule that always holds, and for what people see. The same goes for a contract, a boundary or a lifecycle rule that is already in use: say what the change means for whoever relies on it, and how they get across. Show the owner the old line, the new line, and a case that ends differently. Their yes to that line signs it off. When they've said the new sentence themselves, that's the yes, and nobody asks again. Until then the old line counts, and the new one is a draft. How a promise is kept is yours, and takes no yes, unless the owner has chosen it themselves, such as a method, or it changes a contract, a boundary or a lifecycle rule that is already in use. They see it with the next sign-off.
7. Then write all of it in one commit. The decision, with its reason, goes into the HLD, or into the patch when only one part has to know it. The HLD's version rises only when the owner has agreed to something new. Each line that changes goes into the design patch, as it is today and as it will be, with its checks. The top names the day and the ticket of the yes. What you settled yourself gets your name and the day. With no HLD yet, the ticket with the owner's answer is the record. The design docs stay as they are until it's built. When the code does it already, work it in right away (`working/work_in_a_design_patch.md`).
8. Put the list of lines on the ticket. Tell whoever is working right now on something that rests on these lines. On each open ticket that rests on them, say: go on, change the plan, or stop.

When two lines contradict each other
- The newer one doesn't win by itself. Who agreed to which, and for which case? Often each is right for another case, and the lines only have to name it. When both were promised, the owner decides.

When the owner has answered a question
- When it stood under "Open questions", at the end of `src_architecture_design.md`, take it out there. In your chat or on a decision ticket, that's their yes to the answer, and not to a wording that they haven't seen. So ask with the sentence that will stand in the design. When it came out differently, show them the new one. It's a draft until their yes, and nobody builds from it. Mark the decision as theirs, with the day, and what you settled around it as yours, with the reason.

When the owner has edited the text
- Ask them whether it was theirs, because what agents commit carries their Git name, too. In the design docs, put the old words back, because those count until the new ones are built. The new ones go into a design patch: a draft until they answer, and signed off with their yes. In a patch or in the HLD, their words can stay, marked "draft" until they answer, with the old ones beside them. Their yes stands on a design change ticket, and covers these lines and nothing else. Start at step 2 with what they wrote, and tell them what it changes elsewhere.

When a wish reaches several parts
- It gets no document of its own. Its ticket holds the whole while it's open. Afterward, the path stands in section 5 of the HLD, the rule stands with the part that decides, and each entry has its own lines.

Write down
- The design change ticket, with the list. A small change stays on the pushback or the decision that it came from.

Stop when
- It's doing harm now. That's an incident, and the design comes afterward.
- What the owner wants and what can be built don't fit together. Keep both positions with their reasons on the ticket, and look for a way that fits both. When there is none, say so once, and the owner decides.
- The change is more than a few lines. Then hold the conversation for that part first (`working/hold_the_design_conversation.md`).

Done when
- The patch has every line that says the old thing, with its new words. A replaced decision is marked as replaced.
- Every new promise has the owner's sign-off, and the top of its file names the ticket.
- Every open ticket that rested on it says what happens to it.
- The records from before and the work under way have an answer.
