# Bring people along: planning version

Purpose
- Get the owner's own people to work with the software, and not around it.

Use it when
- The owner's own people have to work with it, and they don't want to, or they keep the old way beside it.
- "The people in the shop don't want it."
- "They all had the training, and they still keep the old list."
- Something new will change their working day, and nobody has asked them yet. That's the best moment, because their answer can still change something.

## Don't use it when
- Nobody does anything differently afterward, such as the same screen on a faster computer. One line is enough.
- It fails, or it doesn't do what was promised. Then they're right. Sort it at the door in `team_onboarding/default/software_development/general/team/running_loop.md` first.
- They're customers. They can stay away, and nobody can give them an hour to practice. `cache/people/user_centered.md` fits better.
- Only the owner works with it. The design conversation has asked them already.

## Ask first
The owner:
- "Whose working day changes, and on which shift?" Ask also for the stand-in, the weekend, and the person whom everybody asks.
- "Which of your people leads the change in the daily work?" It can't be you. You don't see the counter, and your session ends. You prepare what that person needs.
- "When do they get an hour to practice, and who does their work in that hour?" Only the owner can give that time.
- "When does the old way stop?" Look in section 6 of the HLD first.

Somebody from each job and shift. When they can't come to your chat, the person who leads the change asks them, and brings you their own words:
- "Tell me about the last time it went wrong. What did you need then?"
- "What gets slower for you? What did you decide until now, and don't any more?"
- "What does the old way do for you that the new one doesn't?"

## The rules that make it what it is
1. **Ask while the answer can still change something.** A message tells people, and asks nobody. Whoever said something hears what became of it, also when it's a no.
2. **Say openly what somebody loses, such as time, or their say in something.** An extra minute for each order is a cost, also when the software works as it should. Put it beside the gain. The owner decides: take the extra work away, give time for it, or say that it stays.
3. **Look at what people can do, and not at who came.** A list of names shows who was at the training. It doesn't show who can do the job.
4. **"They're fine with it" is a guess when somebody else says it.** Ask which jobs and which shifts that person has watched.
5. **When the people who need it on the first day aren't ready, the release isn't ready,** however well the software runs.
6. **One place counts.** When the old list and the software can both promise the same thing, such as the last free place, don't open. Once there are entries in the new one, going back means carrying them over first.
7. **Whoever keeps the old way has a reason.** Find it before you propose anything. More training helps only when they can't do it yet.
8. **Write down what a job needs, and never what you think of a person.** Names stay in the private folder.

## How to run it with this team
**Plan.** Go through one working day, and answer six questions for each job and shift. Here they are for a bike repair shop:

| Question | Example |
| --- | --- |
| What do they do today? | Everybody looks at the paper list on the wall |
| What do they do differently on the first morning? | They take the next bike from the tablet, and mark it when it's done |
| What do they lose: time, or their say? | A minute for each bike. And until now, the longest-serving mechanic said which bike came first |
| What gets in the way? | Nobody touches a tablet with oil on their hands |
| What do we do about it? | A screen on the wall shows the next three bikes |
| What shows that it works, and who looks? | Everybody finds the next bike without asking. The shop lead looks on the first morning, after a week and after a month |

What gets in the way often belongs in the design. Take it to the architect while the design is open. The practice, the note and the look afterward are pieces in the plan, each with a person and a day.

**Get ready.** Everybody who uses it on the first day does their own job in the practice place first, and nobody helps:
- One ordinary case, and one that goes wrong, at the speed of a busy hour.
- They say what they'd tell a customer in that case.
- They get help the way they'd have to, while the person whom everybody asks is away.
- One of them hasn't heard the explanation.

When two of them do it differently, change the screen or the instructions (`team_onboarding/default/software_development/engineer/cache/screens/a_manual_that_gets_used.md`, developer). Then somebody new tries it.

**Look.** On the first morning, the person who leads the change is there, and may stop it. In the evening, ask that person: what was done the new way, what the old way, and which question came up twice? One good day proves little. Wait until every shift has had its turn, and the first hard case has come. Count jobs and shifts, and not single people. What a law says about watching people at work isn't covered here. Ask the owner.

**Replan.** Somebody keeps the old way. Ask about the last case in which they did, and look here:

| What you hear | What can be behind it | What to do |
| --- | --- | --- |
| "I write it down twice, to be safe" | They don't trust it. Perhaps an entry was gone once | Let them compare both lists line by line, in both directions. The totals can match while one is missing and another is there twice. Fix what differs, then close the old list |
| "For this kind I take the paper" | The software can't do it, or takes too long | It's about the software, and not about them. The architect says whether it was promised |
| "I just ask Toni" | They can't do it alone yet, or the instructions are wrong | Practice that one case with somebody who shows and corrects. Here training helps |
| "Not on Saturdays" | Nobody has asked that shift | Start at the beginning, with that shift |
| "It's more work for us" | They have the work, and others have the gain | The owner decides, as in rule 2 |
| Nothing, and the old list grows | Whoever spoke up before got the blame | Give them a way to say it in private, and show what became of it |

**Close.** The plan can end when everybody works with it. Whether they still do after a month is a line on the service ticket, with the day, and the person on the owner's side who looks. Perhaps no agent runs then.

## What changes for the other roles
- **Architect:** what the old way does better is a finding about the design. It says whether the design changes, or why it stays.
- **Developer:** builds the practice place, with made-up cases, where nothing real can happen. When the old list is a file or a program, it can only be read from the first morning on.
- **Owner:** tells people what it's for, gives them the time, and decides about what they lose.

## Watch for
- "Everybody has been trained" as proof.
- More training, or a reminder, as the first answer.
- A second list turns up: a notebook, a chat group, a file of somebody's own. The old way is back.
- Only the loud ones were heard. People with little say often carry the extra work.
- Practice on the busiest morning of the week. You planned somebody else's time.

## Done when
- Everybody who uses it has done their own work with it alone, also a case that went wrong.
- Nobody writes in the old list any more, and nobody needs to.
- Every objection has an answer, and whoever made it has heard it.
- The service ticket says who looks again, and when.

## Then open
- `working/let_somebody_try_it.md` for the practice, and `subjects/tell_people.md` for the note.
- `cache/running/open_for_the_first_time.md` for the first opening.
- `cache/running/did_it_help.md` to see whether it brought what it was made for.
- `cache/running/switch_off.md` when the old way is a program that has to go.
- `cache/managing/pm2.md` when the owner runs the project by PM².
