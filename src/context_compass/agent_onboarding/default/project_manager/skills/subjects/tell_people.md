# Tell people: planning version

Purpose
- Tell the people who use the software what they can do now, early enough to help them, and nothing that isn't true.

Use it when
- Somebody asks what to tell the customers, because something that they were promised doesn't work.
- It works again, or an earlier message was wrong.
- Something wrong went out, such as a wrong price.
- A planned stop is coming, or a release changes how people work.

Don't use it when
- It's about one person's own order. Answer them where somebody checks who is asking.
- Somebody has got in, or has seen what they shouldn't. Then the owner decides who hears what (`cache/incidents/security_incident.md`).

What a law or a contract wants people to be told isn't covered here. Ask the owner at once, because there can be deadlines.

Ask first
- What doesn't work, for whom, and who has seen that? What still works?
- Does what people already have still stand, such as an order or a payment?
- Should somebody who saw an error wait, or try again?
- Where can they go instead, and how many can it take? Ask whoever answers the phone before you send everybody there.

The rules that make it what it is
- **Write as soon as it changes what people do, also when nobody knows the cause.** They can decide without it.
- **Say four things, in this order:** what doesn't work, whether what they have still stands, what they can do now, and when they hear more. Somebody who stops after two sentences then knows what matters most.
- **Promise the next message, and not the end.** Name a time for the repair only when there is a good basis for it. Half an hour to the next message is a good start. Keep that time, also when nothing is new, and write earlier when the advice changes.
- **Claim only what somebody has seen.** "We are sending", not "we have sent". "Works on pages that you open now", not "all fixed".
- **Say who should wait.** Whoever saw an error holds the second try until the first one is clear. Otherwise they pay or order twice.
- **"It works again" and "we're still going through the earlier ones" stand in one message.** Don't say that it works before somebody has tried it for each group that was hit.
- **Use the same words everywhere:** on the page where people look (a status page), on the phone and at the desk. Whoever answers there gets them before the callers do. Have a second place that doesn't go down with the first, and let people know about it beforehand.
- **Correct a mistake where it stood,** for the same readers, and say what changes for them. The old message stays visible.
- **What went to certain people is corrected with each of them.** Stop the sending first. List who got it, by order and not as a number. Tell each one what was wrong, what is right, and what to do now. When that's a mail to many at once, ask the developer first. A sudden thousand can land in the spam folder.
- **Leave out names and order numbers, because anybody can read it.** Leave out blame for a supplier, and a cause that isn't known. People need to know what to do, and not whose fault it is.

How to run it with this team
1. Ask the developer what was seen, and for which group. Strike every sentence that nobody has checked.
2. Give the owner the finished text, the place, and the time by which it has to be out. The owner agrees, and sends it. A text that waits for the yes is still due. When a first message should go out without them, that takes a line in `special_instructions/live_system.md`, with the words.
3. Hand over "nothing new yet" together with it. Then the owner can keep the promised time when no agent is running.
4. Let somebody open the page from outside, as a customer. "Published" says where it stands, and not that anybody has read it.
5. Write on the ticket who was told what, and when.

Notices to copy, from a shop. Keep the order, and change the facts.

**The first one**
> **Paying by card fails for some orders** (Tuesday, 10:15)
> Some of you see an error when you pay by card. If you have our confirmation, your order stands. If you saw an error, please don't pay again yet. We're checking whether your first payment went through. You can still order and pay by invoice. Next update here by 10:45.

**Nothing new yet**
> **Paying by card still fails for some orders** (Tuesday, 10:45)
> If you have our confirmation, your order stands. If you saw an error, please keep waiting, and don't pay again. Paying by invoice works. Next update here by 11:15.

**A correction**
> **Correction to our update from 11:15** (Tuesday, 11:25)
> We wrote that paying by card works again. That's true only for pages that you open now. If you have our confirmation, your order stands. If your page was already open, reload it before you pay. If you saw an error, please don't pay again yet. Next update here by 11:45.

**Working again**
> **Paying by card works again** (Tuesday, 11:45)
> If you have our confirmation, your order stands. If your page was already open, reload it first. If you saw an error before 11:40, please don't pay again yet. We're still going through those payments, and we'll write to each of you. Next update here by 17:00.

**A planned stop**
> **You can't order on Sunday from 06:00 to 08:00** (Wednesday)
> The shop is closed for these two hours. Orders that you place before then go out as usual. If something can't wait, please order by Saturday evening. We'll write here by 08:00, also if it takes longer.

Watch for
- "We are experiencing technical difficulties." Nobody learns whether their order stands, or what to do.
- Advice that stays up after it's over. Give it a day on which it goes, and somebody who takes it down.

Done when
- Everybody who was hit has heard what became of their case, and the last message says that it's the last one.
- The ticket says who was told what, and when.

Then open
- `subjects/when_it_breaks.md` while it's still broken
- `cache/incidents/repair_wrong_data.md` when something wrong went out
- `cache/practices/release.md` for a planned stop, or a release that changes how people work
