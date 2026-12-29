# Which one fits: repair it, replace it, or write it new?

Purpose
- Decide what happens to old code or an old system by what it stops you from doing, and not by how it looks.

Use it when
- Somebody says: "Let's just write it new. It can't be worse than this."
- The next change has to go into code that nobody dares to touch.
- Somebody wants to put a clean interface in front of an old system, and leave the rest as it is.
- An old way of working is supposed to end, and nobody has said which part goes first.
- A plan says "rewrite", and gives no reason.

The options
- **Leave it.** The plain way. It does its job, and no change is coming.
- **Repair it in small steps (refactoring).** After every step it works, and does the same as before. Correcting a fault is something else.
- **Wrap it.** The old code stays. One part of your own stands in front of it and translates.
- **Replace it part by part (strangler fig).** Every request goes through one entrance. Behind it, one part after another moves to new code.
- **Write it new (rewrite).** New code takes the place of the old code, in one move.
- **Buy it.** A finished product or a service takes over.

Choose for each part, and not for the whole system. Taking out one well-chosen part is usually better than breaking up everything.

Ask first

The owner can answer 1, 6 and 7. A developer finds out 3, 4 and 5. Question 2 takes both.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| 1. What does it stop you from doing? | Nothing. It's only ugly | Leave it. Messy code costs something when it has to be changed, and nothing before that |
| | The next change has to go through it | Repair that part, right before the change |
| | Releases take too long, or one heavy job slows down the rest | Try the smaller fix first: automate the checks, or give the job a process of its own. Then ask again |
| 2. What does it do today, and is that still wanted? | Somebody can say, or you can record what comes out for real input | Repair it, or replace it part by part. The records are the test |
| | Nobody can say, and people rely on it | Find that out first (`team_onboarding/default/software_development/playbooks/old_code.md`). Until then, every option can lose a promise that nobody knew of |
| | It isn't wanted any more, or nobody can define it even then | Write it new, from what the owner wants now |
| 3. Is the fault in how others talk to it, or in what it decides? | In its words, its format or its interface | Wrap it |
| | In what it decides, such as two people who get the same seat | Wrapping keeps that fault. Repair or replace the part that decides |
| 4. Is there a small step that is safe, and a test that would show a mistake? | Yes | Repair it |
| | The tests are missing, but can be written | Write them first, and count them in the price. Missing tests are no reason for a rewrite |
| | No step is safe, and no test can be written | Write that part new |
| 5. Does the platform or the language have to go anyway? | Yes | No repair gets you there. Replace it part by part if one part can move while the rest stays. If not, write it new |
| 6. What has to be ready before the first people can switch? | One task, or one group, can go alone | Replace it part by part |
| | Nearly everything | The new one helps nobody until it's complete. Repair it, buy it, or plan one switch with a rehearsal |
| 7. Does every business have this need? | Yes | Look at finished products first (`cache/existing/which_one_fits_make_buy_or_reuse.md`) |

Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| Leave it | It's stable, and nobody has to change it | Changes keep going through it, or what it runs on is going away |
| Repair it | It changes often, its rules have to hold, and one team owns it | Nobody can say what it should do. Moving code around can't reach the goal. Or the work crosses the border between two services, where it gets much harder |
| Wrap it | What it decides is right, and you can't change it or don't have to, such as a supplier's system | The fault is inside. Or somebody goes around the wrapper "just this once" |
| Replace it part by part | One clearly bounded group can go first, and the others can wait | It only helps when it's complete. Or nobody can list who uses it and who writes into it |
| Write it new | What it does isn't wanted or can't be defined, its platform has to change, or no small step is safe and no test is possible | The reason is that the code is ugly, or that an agent writes fast. Or people rely on things that stand only in the old code |
| Buy it | Everybody has the same need, and a product keeps every rule that matters | It misses one of those rules |

Which part goes first, when you go part by part:
1. The one that the next change needs. What no change needs can wait, or stay.
2. What people need together goes together. When an office can't switch before it can book, change and cancel, these three are the first part.
3. Never cut between facts that have to take effect at the same moment, such as the seat and the booking.
4. Choose the first group by something that never changes for a case, such as the depot that took the parcel. With "10 percent of the requests", one case can land on both sides.
5. Give the end of the old one a ticket and a date before the first part moves. Otherwise the last part stays, and two systems run for months.

What each one costs

| Option | What you pay | When it starts to help | If you stop halfway | How it usually goes wrong |
| --- | --- | --- | --- | --- |
| Leave it | Nothing now | - | - | Changes start to go through it, and nobody asks again |
| Repair it | Time without a new feature, and the tests that are missing | With the next change to that part | It works, and you keep what you have | It doesn't stop, although the next change is easy by now |
| Wrap it | The translation, its tests and its upkeep | At once, for whoever calls it | The old way still works | The fault is still inside |
| Replace it part by part | The list of everybody who uses it or writes into it, the one entrance, and two versions for a while | After the first part | It works, and you look after both | The last parts never move |
| Write it new | All of it, the old data and the switch, before anybody gets anything | After the switch | Nobody got anything | Promises that stood only in the old code are gone |
| Buy it | Moving the data, learning it, the fees, and a supplier to depend on | After the switch | Nobody got anything | The demo convinces, and the one rule that matters isn't kept |

- **"It can't be worse" is wrong as long as people rely on it.** The old one keeps promises that stand nowhere else, and a new one starts without them.
- **An agent writes new code fast. That makes one line of the sum smaller, and not the others:** finding out what the old one promises, moving the data and the people, and looking after two versions. And fast writing easily makes changes that are too big to check.
- **What a repair brings comes later, and nobody can prove it beforehand.** It pays when more changes to the same part follow. Say that to the owner, and don't promise a number.
- **A repair seldom needs a ticket of its own.** It belongs to the change that needs it. The exception is a tangle that has been in everybody's way for months. Give that one a fixed time.
- **When the date is close,** make the change first and repair afterward. Until then, each further change costs more, so write it on the ticket.

What combines, and what clashes
- **Repair, then change.** Reshape the part until the change fits in easily. Then make the change. A commit reshapes the code or changes what it does, never both.
- **Wrap, then replace.** The wrapper becomes the one entrance. It's a good first step, and often not enough by itself.
- **New code and old tests.** Keep the old tests, also in a rewrite, and run them on the new code. Give real cases to both, and compare the results one by one. Where they should differ, the owner has said yes to it. Let the callers move one after another, if they can.
- **A border around a mess that you can't repair.** Translate at the border. Don't tidy up inside, and watch that the mess doesn't spread.
- **Old data, moved once.** What the translation can't read goes to a person, and not into the new system.
- **Clash: two systems that both accept work.** "Each seat goes to one person" then holds in neither of them, and the old mistakes come back. One writes. The other one follows, and you compare.
- **Clash: new code and new wishes in one step.** When the results differ, nobody can tell a lost promise from a wanted change.
- **Clash: "repair" as a name for a new rule.** A repair keeps every promise, so the design stays as it is. A new rule, or a record with a new form, is a change, however small. The owner has to agree to it.
- **Clash: a quick repair of something that others call.** You can't change their code along with yours. The old form stays beside the new one until the last of them has moved.
- **Clash: a new framework that one agent builds ahead, for later.** It can turn out wrong, and the others go around it or wait for it. Let the next real change say what it needs.

What would change the answer
- **From leaving it to repairing it:** changes go through it again and again.
- **From repairing it to writing one part new:** no safe step leads any further. Write that part new behind the old tests, and leave the rest.
- **From part by part to one switch:** what is left only helps as a whole, such as payments that aren't safe until they're complete.
- **From writing it new to part by part:** somebody can say after all what the old one does, and people still want it.
- **From going on to stopping:** after each part, compare the result with the reason why you began. When it's good enough, stop, and decide on purpose what happens to the rest.

Write the choice down with its reason, and with the fact that would reopen it.

An example: a school signs pupils up for classes with an old program. The rules change every term, and sometimes two pupils get the last place. Everybody knows what it should do. So the developer writes tests for signing up, moves the check for the last place to one spot, and then corrects it there. The reports are just as ugly. They stay, because nobody has to change them. **Now one fact is different:** the platform goes away next summer, and no repair helps. Signing up, changing and canceling move first and together, because the office can't switch with less. The reports follow.

Then open
- `subjects/changing_what_exists.md` for the way across: the steps, who writes when, and how to go back. The switch itself is a release (`team_onboarding/default/software_development/playbooks/managing_the_environment.md`)
- `cache/principles/refactoring.md` for repairing in small steps (developer)
- `cache/objects/adapter.md` and `cache/objects/facade.md` for wrapping (developer)
- `cache/existing/which_one_fits_make_buy_or_reuse.md` before you buy something, or write what everybody needs
- `working/recover_a_design.md` when nobody can say what the old one does (architect)
- `subjects/cut_and_order_the_work.md` to put the parts in order (project manager)
- `cache/running/switch_off.md` when the old one goes for good
