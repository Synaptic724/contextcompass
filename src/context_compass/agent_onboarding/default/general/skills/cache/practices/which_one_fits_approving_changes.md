# Which one fits: Who may say yes to a change that goes live?

Purpose
- Settle who agrees to which kind of change on the live system, and what may be done when nobody answers.

Use it when
- People are about to depend on the software, and nobody has settled who may change it.
- Somebody has the key to the server, and asks whether they may use it.
- The owner agrees to everything out of habit, or doesn't want to be asked about every small thing.
- A change went out as "routine" and did harm.
- It broke at night, and nobody was allowed to stop it.

While nobody depends on the result, you need none of this. But a test system that can send real messages counts as live.

The options
- **The owner, each time (the plain way).** The person who answers for what was promised looks at each change, and says yes or no. The usual name is a normal change.
- **A standing yes for a known kind.** The owner agrees once to a kind of change that is small, well understood and comes back often. Each use has to show that it fits. The usual name is a standard change.
- **A reviewer who may decide.** The owner passes on a part of the decision. Somebody who knows the service, and didn't make the change, looks at it and may say yes when the checks have passed. The usual name is delegated peer review.
- **Several people together.** Each of them answers for a part that the change touches, such as payments, privacy or a supplier. A fixed group for this is called a change advisory board (CAB).
- **A limit on failures.** When a part has failed more than was agreed, risky changes to it wait. The usual name is an error budget policy. It never says yes. It only says "not now".

Only the first one works by itself. Each of the others needs a line in `special_instructions/live_system.md` that the owner has agreed to. Having the key to the server is none of them.

Ask first
- **Whose promise could this change break?**
  - One person answers for it: that person decides, or passes on a part.
  - Several do, and each knows something that the others don't: several together, for this kind only.
- **What does it touch on its way to people?** Look at the path, and not at what its author meant. A library that formats dates changes what customers read.
  - Nothing that decides, shows or sends what people get, and the author can show that: a reviewer, or a standing yes.
  - Something on that path, or nobody can show that it doesn't: the owner, each time.
- **Does the same kind come back often?**
  - Yes. A failure shows quickly, the way back has been tried, and whoever uses it can check each time that it fits: a standing yes.
  - Yes, but one of these is missing: the owner each time, until it's there.
  - No: a standing yes isn't worth its upkeep.
- **Would you see it fail, and could you take it back?**
  - Quickly, and yes: a lighter way is fine, with a small start.
  - It fails silently, or it can't be undone: more proof first, and the owner.
- **Does a contract or a rule from outside say who has to agree?**
  - Yes: then it's that person, whatever else fits. What a law asks for isn't covered here. Ask the owner.
- **Does this part fail more often than was agreed?**
  - Somebody measures it, and it does: add the limit. Repairs still go out.
  - Nobody measures it: a limit can't work yet.
- **What does the owner see in such a change that no check sees?**
  - Something, now and then: keep that yes.
  - Nothing for months, and never a no: write a standing yes for this kind, when the answers above allow it.

Where each one works best
- **The owner, each time**
  - It works best when changes are few, or when each one can hurt somebody. The owner has to hear what people will see, what nobody could check, and how to go back.
  - It works badly when every question gets a quick yes. Then it costs time, and nobody looks any more.
- **A standing yes**
  - It works best when the kind has a history. Look at the refused and the stopped ones as well, because they show where its limits are.
  - It works badly when the change grows and its name stays. "A new text" becomes a new text with a price in it.
- **A reviewer who may decide**
  - It works best for changes that people don't notice. A review finds missing cases, and a way back that doesn't work.
  - It works badly when author and reviewer have the same blind spot, such as the same test place. And the reviewer doesn't answer for what was promised. In this team, an agent can be that reviewer only for changes that stay off the path to people.
- **Several together**
  - It works best when each one brings a fact or a decision that is missing without them. Example: the developer could go back, but the supplier has already paid money out, and the phones would need more people.
  - It works badly as a second look at familiar changes. They all wait for the next meeting.
- **A limit on failures**
  - It works best when enough happens to count, and somebody really holds the changes back. Settle beforehand who does that, for which part, what may still go out, and what ends it.
  - It works badly with few cases, or when one average hides a small group for whom everything fails. It's never the answer to a leak, or to something that must never happen. Those stop at once, however good the numbers are.

What each one costs

| | The owner, each time | A standing yes | A reviewer | Several together | A limit on failures |
| --- | --- | --- | --- | --- | --- |
| **Wait** | Until the owner answers | None, while it fits | One review | Until all have answered | As long as the part fails too often |
| **Work** | The owner, for every change | Writing it once, a check at each use, and a new look on its day | A review for every change | Everybody's time | Measuring all the time |
| **What it sees** | Whether the risk is worth it | What its conditions name | Mistakes in the change itself | How one part's change hurts another | What has already gone wrong |
| **What it misses** | What nobody told the owner | A change that has outgrown its name | What neither of the two thought of | Details that none of them knows | What this change will do |

What combines, and what clashes

Combines:
- **A standing yes for the routine, a reviewer for what stays inside, and the owner for the rest.** The limit lies on top of all three.
- **Three questions with three answers.** Does it work? A review and the checks say that. Is the risk worth it? The owner says that. Is now a good moment? Whoever runs the release says that.
- **One change with several yeses.** Installing it, opening it, and showing it to more people are decisions of their own.
- **When one says "go" and another says "hold", it holds.** A yes doesn't lift the limit, and good numbers aren't a yes.

Clashes:
- **Two that both have the last word on the same question.** Then the slowest one decides. Write down which question each one answers.
- **A key, a green check or a good review that is taken for the yes.** They are the yes only when the owner said so in the file.

What would change the answer
- **To a standing yes:** the owner has given the same answer for a long time, and you can say which conditions decided it.
- **Back to the owner:** a use did harm, a supplier or an account has changed, or the day has passed.
- **To several together:** two changes have got in each other's way, and nobody saw it coming.
- **Away from several:** they have added no fact and changed no decision for months.
- **To a limit:** each release looks safe by itself, and the service still gets worse.

The lines for `special_instructions/live_system.md`

**Ask the owner once, before the first go-live, with real examples.** Take a new text, a library update, a new price, a message to customers. May it go out without you? Who else may agree? What do you want to see first? Then ask: "It's two at night, wrong messages go out every few minutes, and you're asleep. What may we do?" The project manager drafts the file. A line counts once the owner has said yes to it in the chat.

| Kind of change | Who says yes | What has to be shown first | Until |
| --- | --- | --- | --- |
| Everything that isn't named here | Owner, each time | | |
| A new text on a help page. No prices, links or messages. One at a time, by the developer on the ticket | Nobody, it may go | The page before and after, seen by a second agent. The old text is ready, and goes back when anything else has changed. The ticket says what went out, and when | March 31 |
| A change that touches nothing on the way to customers | A developer who didn't make it | The checks on this package, and why it touches nothing | March 31 |

**A standing yes has six parts:** who gave it and until when, what it covers and what it doesn't, who may use it and how often, what has to be shown each time, when to stop and how to go back, and what gets written down. The line about the help page has all six. What you leave out gets decided by whoever uses it.
- When one proof is missing, this use waits. The standing yes stays.
- When the way of checking turns out wrong, the standing yes stops at once, and somebody looks at the earlier uses. Example: the screen showed the new text, and customers got the old one for another day.

**A condition is something that a named person can see.** "If it seems safe" gives the decision to nobody. Look at each condition right before the start. When one fails, the start waits. When the change has become another one, ask again.

**The emergency rule** gets written while it's quiet:
1. **Which harm counts.** It hurts people now, and it grows with time: wrong prices, messages to the wrong person, lost orders, somebody sees what they shouldn't. A deadline, a late release or "just do it" doesn't count.
2. **Who decides, and how long you wait.** The owner decides, by phone too. Set the minutes by how much harm comes in that time.
3. **What an agent may do without an answer.** The smallest step that stops the harm from growing, and only from a list: pause a sender, switch a part off, go back to the version before when that one can read today's data. Each step also has to be allowed in Claude Code's own settings, which only the owner changes. Somebody tries it once by day. The step holds until the owner decides, so keep trying to reach them.
4. **What never happens without the owner.** New code, a change to people's data or to money, messages to customers, more access for anybody.
5. **What the owner looks at within a day.** Was the harm real? Was the step as small as it could be? Why did the ordinary way let it through? When the same kind of emergency comes back, repair the ordinary way, and don't widen this rule.

**An agent may hold the controls that stop something.** Opening it to more people always takes the owner's yes.

**Sessions that an alarm or a clock has started** get a line too, even if it only says that there are none.

Then open
- `team_onboarding/default/software_development/playbooks/managing_the_environment.md`: for the yes to one release.
- `cache/practices/release.md` (project manager, developer): for conditions, stops and the way back of one release.
- `cache/practices/which_one_fits_release_frequency_and_control.md`: when changes should go live by themselves.
- `subjects/read_a_change.md` (developer): when you are the reviewer.
- `cache/practices/update_a_library.md` (developer): when the change is a new version of a library.
- `cache/promises/service_levels.md` (project manager, architect): when you want a limit on failures.
- `working/put_a_decision_to_the_owner.md` (project manager): when you bring the owner the draft.
- `working/when_the_owner_is_away.md` (project manager): before they leave.
- `team_onboarding/default/software_development/playbooks/something_is_broken_now.md`: when it does harm now.
