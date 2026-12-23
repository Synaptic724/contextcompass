# When it breaks: planning version

Purpose
- Keep one picture, one pair of hands on the live system and nobody forgotten, from the first report until everybody who was hit is settled.

Use it when
- People can't do what they were promised right now, or wrong data or wrong messages are going out.
- Several agents want to help with the same fault.
- It works again, and somebody asks whether the incident can close.

Don't use it when
- Somebody may have got in, or has seen what they shouldn't. `cache/incidents/security_incident.md` goes first then, and you tell only the owner.
- Nobody lost what they were promised. When a release is taken back before anybody was hit, its own ticket is enough.
- Somebody is in a hurry, and no harm grows with time: a date that slipped, a busy week, or "just do it". That's an ordinary change, and it can still go fast.

When the owner says only "it doesn't work"
- Ask three things, one after the other: "What did you want to do? What do you see now? A photo of the screen is fine. When did it last work?" Look yourself meanwhile, and don't ask for a browser, a log or steps.
- **Somebody is standing there:** begin with a sentence that the owner can say right now, with only what is sure, such as "I can see that you ordered. I'm finding out about the payment, and you'll hear from us today." Then say what to write down: name, number, amount, time, and how they paid. They take no second payment, and promise no money back yet. Say when they hear more from you.

Do this first
1. **Write one sentence: who can't do what, since when, and how we know.** Not "The server is down", but "Customers who pay by card get an error, since 10:05 at the latest. Two of them called."
2. **Sort it with the table.** When you can't see yet how far it goes, sort it higher for now, and look again soon.
3. **Get one developer to say "I have it".** Pick one whose conversation has room left, because the owner's yes doesn't pass to the next one.
4. **Hold every other change to that part,** also tonight's release. Otherwise nobody can tell what helped.
5. **Tell the owner in the chat** what is wrong, and what only they can decide: a step that `special_instructions/live_system.md` doesn't cover, the words for the people, or help that no agent can give, such as somebody at the phone.
6. **Write down when the next look is, and who looks.** An agent looks only while its session is open. A look that falls after that needs a person, who knows what to do when it's bad.

How bad is it, for how many, and how soon does it get worse or harder to undo (impact and urgency)?

| | Worse before the next look | It holds for today | It doesn't get worse |
| --- | --- | --- | --- |
| **A group has no safe way, or nobody knows what's right** | Everything else waits, and more agents help | One developer now | Today, with a name |
| **A few are hit, and their way around works** | One developer now | Today, with a name | In line, as a defect with a day |
| **A small thing, and the main thing works** | Show them the right way now, repair it today | In line, as a defect | In line, as a defect |

- Who calls, and how loudly, doesn't count. Look at the case that runs out of time first, and not only at how many there are.
- The limits are a start, and the owner can change them.

The rules that make it what it is

The developer has these in the same words:
- **Begin with what people can't do, since when, and which group.** Every part can report "healthy" while they can't. Silence means unknown, not good. It began after the last good result, and not with the first complaint.
- **Take the smallest step that stops it growing, before anybody knows the cause.** A bigger one also stops the people who are fine.
- **Being in a hurry makes the step smaller. It doesn't replace the owner's yes, or the line in `live_system.md` that covers it.** A repair that somebody thinks of on the way is a new step, and nobody has tested it.
- **One agent changes the live system. The others look, and tell that one what they see.** Two repairs at once undo each other, and nobody can tell which one helped.
- **A way around counts only while it works for those who were hit, and has room for all of them.** When it fills up, the harm is back.
- **"It works again" is said for each group that was hit.** Somebody who didn't make the change goes that group's way to the result. One good try on a new page says nothing about the pages that were already open.
- **There are four moments: the harm has stopped, it works again, everybody who was hit is settled, and the cause is gone.** The incident closes with the third, when each open case has somebody who took it. The fourth gets a ticket of its own when it was serious, a user noticed first, or it has happened before.

For you:
- **"I've seen it" isn't "I have it".** It's taken when somebody says what they take over, and when they look next. Until then it's yours. Say by when you need the answer. When it doesn't come, ask the next one, and then the owner.
- **Every wait has a name and a time.** "Waiting for the supplier" needs who asks again, when, and what happens when no answer comes, such as the owner calling somebody higher up there.
- **The supplier's case isn't your incident.** They can say that their system works. Whether your users get their result, only a look of your own can say.

How to run it with this team
- **Plan.** One developer and one who checks are enough when the fault is known, the remedy is tested, and the step can be undone. Get more help when the first remedy fails, the way around fills up, nobody knows what became of the earlier tries, or two agents can't act, check and find out in time.
- **Get ready.** Give each helper one question, and a source of its own. They look, and change nothing. Two who read the same dashboard are one opinion.
- **Look.** Has it stopped growing, or do we only turn people away? What did we ask for, what is in effect, and what did a user get? Does the way around still have room? What would change the next decision? Is the next message due?
- **Replan.** When a look shows something worse, sort it again, and write down why. When a conversation gets too long, its agent writes down what is in effect, what was tried, what must not be repeated, what is still owed, and what would make us stop. It has changed hands once the next one says back what it takes over and what it decides next. A new developer looks at the live system first, and asks the owner again.
- **Close.** Each open case has somebody who said that they take it. When nobody takes one, or an unknown one can still do harm, the incident stays open. Before you lift the hold on other changes, ask whether the repair is in today's code. Otherwise the next release brings the fault back.

Keep the current state in one place on the ticket, so that nobody has to read all the comments. For example:
- In effect: paying by card has been off since 10:22. Seen on both servers, and on a page that was open before.
- Changes the live system: the second developer. Checks: the third.
- Next decision, at 10:50: open again for new orders, when three payments of our own have arrived.
- Next message to the customers: 10:45.

What changes for the other roles
- **Developers:** one changes the live system, and another one checks. The rest go on with other work, until you have a question for them.
- **Architect and design engineer:** nobody waits for them while the incident is open. Afterward the architect sorts what it becomes, and the design engineer writes a known fault and its safe way around into "Running It".
- **Owner:** says yes to a step, agrees to the words for the people and sends them, and decides about the cases.

Watch for
- **It looks like the old fault.** When the known remedy doesn't help, it's a new one. Sort it again.
- **A pause that is still there a month later.** What stays in place for now needs somebody who looks at it, and a condition that ends it.
- **The same emergency again and again.** The ordinary way has a hole. Ask why on a ticket of its own, and don't make the exception permanent.
- **Times that don't match.** Keep "it began" and "we noticed" apart. A supplier may write in another time zone.

Done when
- Somebody who didn't make the change has seen each group get its result.
- Every case is settled, or somebody has said that they take it.
- The last message is out, the holds are lifted, and what stays in place has a name and an end.

Then open
- `team/incident_loop.md` for whose turn it is, if you haven't read it
- `subjects/tell_people.md` as soon as you know what people can't do
- `working/put_a_decision_to_the_owner.md` for what only the owner can decide, and `working/when_the_owner_is_away.md` when they don't answer
- `cache/incidents/repair_wrong_data.md` when wrong data was written, or something wrong went out
- `cache/promises/suppliers.md` when a supplier failed
- `cache/incidents/problem_management.md` when it comes back, or works again and nobody knows why
