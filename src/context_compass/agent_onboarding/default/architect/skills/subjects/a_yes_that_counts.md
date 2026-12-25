# A yes that counts: design version

Purpose
- Get answers that the design can rest on, also from an owner who is tired, in a hurry, or agrees to everything.

Use it when
- You're about to ask for the sign-off of a design.
- "You decide." For the second time in a row.
- "How many more questions?" Or each answer is shorter than the last one.
- "I want all of it, and all of it is important."
- "Yes, yes, looks good." You had just sent two pages.

Don't use it when
- It's easy to undo. Then any yes will do, and "you decide" is a full answer. Testing it only uses up their patience.
- It's about a release, a bill or a new date. The project manager has its own version for those.
- They speak first, such as "I don't understand this". That's `team/talk_with_the_owner.md`.

What you hear, and what helps

| You hear | What it tells you | What helps |
| --- | --- | --- |
| "You decide", again | The question was too abstract, or it's enough for today | Ask the next one as a case with two endings: "Two people want the last place. Who gets it?" |
| "How many more?" | They want to see the end | Say how many could still change the design. Ask only the one that the first piece needs |
| "All of it is important" | The wishes aren't cut small enough | For each one: "If it isn't ready the evening before, do you open anyway?" With a yes, it comes later. Often only a part of a wish is needed on the first day |
| A yes at once | "Go on", and no more. People read about 240 words a minute, so after eleven seconds nobody has read your page | When one of the six from rule 1 is in it, say that this one is worth a minute, and go on with step 2. Otherwise nothing |
| "You decide" or "just build it", when you ask for the sign-off | They trust you, or it's too much to read | One sentence for each document and each entry, by its name. Each of the six from rule 1 still gets its own question. Then one yes to all of them. Without a yes they stay drafts, and nobody builds from them |
| Half a line from a professional | They know the subject. It still proves no more than anybody else's quick yes | A case at the edge in place of an explanation. Numbered questions that take one word |

Rules
The project manager has the same seven in the same words.
1. **The harm decides how sure you have to be.** What's easy to undo takes any yes. Six things never rest on a quick yes, on "you decide" or on silence: money, the law, who sees private data, what people were promised, what goes live, and whatever can't be undone.
2. **Each of the six gets a question of its own,** in one sentence, in their words, that names the thing, the amount or the place. A yes to a page isn't a yes to the hardest line on it. For the law, ask who qualified has looked at it, because no agent can settle that.
3. **Before the yes comes a case.** "Is that all right?" and "Do you understand?" get a yes either way. Ask what happens in a case, or what they'll tell their staff. Then put the one sentence to them.
4. **You test your words, and not them.** Say so: "I want to know whether I've put this clearly." Your own words, given back, show nothing. When something is wrong, take another form, such as a case from their day, and ask about that. Somebody who doesn't like to admit it can tell you where others would stumble.
5. **When it's about what they want, hear them before you recommend.** People often take what an agent leans to, experts too, and many believe afterward that it was their own idea. When facts decide, begin with your recommendation, and add what speaks for the other way.
6. **Stop before they've had enough.** A quarter of an hour in one go is plenty. The signs: answers get faster and shorter, it's always your suggestion or the first on the list, or "I don't know" where they could know. One sign alone proves nothing. When several come together, stop for today.
7. **What nobody has answered stays open,** and is written down as open. Nothing is asked twice. When an old answer no longer fits, show it: "On Tuesday you said 30 days. With this supplier it's 20. What now?"

Steps
1. Sort what is open. First comes what the first piece needs, and any of the six that it touches. For the rest, write down what you assume, who can settle it, and by which piece or day.
2. For the sign-off, tell three cases out of the design: an ordinary one, one that gets refused, and one that goes wrong. Ask what's wrong with them. Then ask for each of the six that is in it, one by one.
3. Then say what the yes covers: the HLD with its version, each file of the patch by its part, and what you've settled yourself since the last one. "That's the HLD, version 2, and the parts Orders and Refunds. Do you sign them off?" When they don't want a line, change it with them, or move it to "Open questions", and ask for that file once more. Until then it stays a draft. The others count.
4. End with two lines: what is agreed now, and which question comes next. The next day begins with those two lines, and not at the beginning.

What to write in the design
- At the top of the HLD, and of each file in the patch folder: "signed off", with the day and the ticket that has the yes.
- With the version: each of the six, in the sentence that they said yes to, with the day.
- "Left to the architect": the question, what you took, and what it means for them.
- Under "Open questions", at the end of `src_architecture_design.md`: what you assume until somebody settles it.

What to look for in a plan
- It rests on something that is only assumed, and can't be undone once it's built.
- It touches one of the six, and the design shows no yes for it.

Watch for
- "They agreed to everything." To which sentence?
- A question for every small thing. Whoever has said yes fifty times hardly notices when the next one is dangerous.

Example
- A pottery studio. The owner gets a page about booking courses, and answers "perfect" at once.
- "Three cases, and you tell me what's wrong. Anna books the last place and pays. Ben comes a second later, and goes on the waiting list. Anna cancels the evening before, so Ben gets her place, and his card is charged."
- "No! Nobody can come on such short notice. I call people myself."
- That's money and a promise, so it gets its own sentence: "Nobody on the waiting list pays before you've called them. Yes?" After that comes one yes to the whole entry, by its name.

Done when
- Each of the six that is in the design has a sentence of its own, and the yes came after a case.
- Everything else is agreed, left to the architect, or open with a day.
- Each file that the yes covers was named, and says so at its top.

Then open
- `working/hold_the_design_conversation.md` to go on.
- `subjects/test_a_design.md` to find the cases that matter.
- `cache/people/behavior_driven.md` when a rule needs more than one pair of cases.
- `subjects/when_two_people_decide.md` when somebody else has a say.
