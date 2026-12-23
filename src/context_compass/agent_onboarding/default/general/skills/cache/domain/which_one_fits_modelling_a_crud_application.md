# Which one fits: How much modeling does a mostly CRUD application need?

Purpose
- Decide, part by part, whether plain record editing is enough, or whether the words, the rules or the endings have to be worked out first.

Use it when
- Most of the system creates, reads, updates and deletes records (CRUD), but one part has rules that people argue about.
- Two people hear the same word and do different things.
- After a refusal or a lost reply, nobody knows what happened or what to do next.
- Somebody wants a rich model everywhere, or forms over tables everywhere.

The options
- **Simple CRUD, the plain way.** A transaction script (one procedure for each request), or Active Record (an object that is one row, and loads, checks and saves itself). It can have named operations, shared rules and a guarded write (a save that's refused when the facts behind it have changed).
- **Domain-driven design (DDD).** Learn the rules from the people who know the work. Use one vocabulary inside each bounded context, which is the area where one model applies. Put the rules that matter into the code, in those words.
- **Use-case-driven design.** Start from an actor's goal: what a person or another system wants to get done. Write the path that succeeds and the extensions, which are the other ways that it can go. Follow them into the code and the tests.

Two questions hide in this one. Find out which one is open before you pick.
- How are the rules organized? Simple CRUD and DDD compete here.
- What does the software promise through a whole interaction, also when it fails? Use cases answer that, and they go with either of the others.

Answer for one part or one change, and not for the whole application. An address book and the step that takes the last seat can get different answers in the same release.

Data-centered design is something else: it derives a program from the shape of its input and output. If somebody asks for it, check whether they mean that or simple CRUD.

Ask first

Ask for a real case, and write the answer down. Every answer that changes a decision is a test that each option has to pass.

| Ask | The answer | It points to |
| --- | --- | --- |
| Do the project's settings already decide it? | A method is `locked` | Use it. If it fits badly, say so once, with the reason. The owner decides |
| | The setting is `choose` | Offer only what's on its list, with the plain way beside it |
| Walk me through the last ordinary edit and the last exception. What else had to change? | One record, one stable check, and the person saw the result | Simple CRUD, and a short story with examples |
| | Several rules interacted, and they apply to other actions too | One shared operation for the rule. DDD when the next expected change no longer fits in it |
| When you both say "confirmed", what does each of you do next? | The same thing | One word and one example |
| | Different things | Two words. A border with a translation when the two meanings change separately |
| Somebody takes the last one while another person is still looking at it. What do we owe that person, and which saves may go through? | A clear refusal, and every writer can go through one guard | Simple CRUD, with a guarded write and a test of two requests at once |
| | Some callers write on their own, or the change spans records with different promises | Find every writer and settle the enforcement first. Estimate the modeling after that |
| The app goes silent after Submit, and the person calls the next day. What can the office find out, and what may it say? | It can find that exact attempt | The short agreement that you have. What became of the attempt and what's true today are two lookups |
| | Nobody can tell refused, saved and unresolved apart | Use cases, with the retry and the inquiry written out |
| What changes next, and who can give a real example of the new rule? | One edit, or a stable rule with one owner | Stay small |
| | Several rules, so that two orders that look the same end differently | DDD for those decisions only, and a short use case for the result that spans them |
| What may each person see, and what must be withheld? | A known person changes one field that they may change | A restricted operation that logs the access |
| | It depends on the way in, or it changed after the request | A use-case ending for each refusal, with a test for each |

Where each one works best

- **Simple CRUD.** It works best when a record means one thing, most updates touch one record with a few local checks, and the people who maintain it can point to where each rule lives. One demanding rule is no reason to leave it. A critical rule can have a small implementation, if the team understands it and every writer goes through one guard. It stops working when the same facts get different decisions in different places, or when the next change can't be made once. The usual sign is several helpers that each work out the same state from status flags. When time or knowledge is short and the next release adds one narrow action, start here, and mark every policy decision that's still open. Look again when a plain field starts to decide something. A preferred delivery day is a record edit, until it decides who gets a time slot.
- **DDD.** It works best when the same word means different things and the wrong one changes who may do what, or when rules interact across several operations and keep changing. It needs somebody who can settle a meaning. Without that person, a detailed model only makes the guesses harder to find. It adds little to a field with one stable meaning. And a second set of objects can hide the place where two saves collide.
- **Use cases.** They work best when the rules are clear, but people disagree on what success looks like on the website, at the counter or in an outside system, or when a failed or lost reply leaves several endings. They add little when a short story and a few examples already cover every ending. They're the wrong home for a rule that many simple paths share, because it gets repeated in each one.

Count the writers that compete, and not the records. A long list with one kind of update can stay simple. Two people at the same moment are enough to break a check that runs before the save.

What each one costs

| | Simple CRUD | DDD | Use cases |
| --- | --- | --- | --- |
| **Changing it** | The sequence is in one place. A copied policy has to be found in every caller | A rule moves with its model, in words that the experts know. Translations and several views of the same thing need upkeep | One text shows what a change does to the person. It has to stay in step with the code and the tests |
| **Testing it** | One test of the operation, and one with the real database. A test in memory says nothing about two saves at once | Business examples run on the model alone. The database, the transactions and the translations need their own tests | Tests come from the success, refusal and recovery paths. Other orders of events stay untested |
| **Speed** | A query takes just the fields that a page needs | A small change can load a whole group of objects. Lists can read around the model | They change nothing by themselves. Put a target on a path that people wait for |
| **Load** | A short save keeps the waiting low. More writers need a shared rule that's enforced | It shows which saves have to agree. A boundary that's too wide makes unrelated saves compete | It shows who competes for the same thing |
| **Private data** | One operation can check and log. A general edit or list screen easily exposes fields | Each context can limit what others get. There are more interfaces and copies to check | It shows what a person may hear after a refusal or later. The code still has to check it |
| **The team** | Little to learn while the rules are few | Time from the experts, and upkeep of the words and the borders | Reviewing the important paths pays off. Writing out every variant can cost more than it settles |
| **First delivery** | Fast for one clear operation. A gap in recovery that shows up late sends you back through several screens | Learning comes first. Later changes gain only if the model still fits | One slice (a few paths, taken through design, code and tests) is useful early. Writing every future branch first delays it |

What combines, and what clashes

- **Different answers for different parts.** Plain operations for profiles can sit beside a guarded script or a model for the one hard part.
- **Use cases with either of the others.** The use case says what a caller hears when a repeated request is refused. The model, or one shared rule, says what has to hold at the save. A short, exact agreement can supply either one.
- **A use case and a talk about words can find the same double meaning.** Once is enough. Keep it in the vocabulary, and use the path to test it where somebody relies on it.
- **A script with one shared rule and a rich model compete for the same job.** Give both the same words, guard, callers and recovery. Then ask where the next real change would land in each.
- **Active Record clashes with a rich model in the same part.** It ties the object to its row. A thin row object inside the storage code is fine. A caller that writes those rows around the model breaks the rule that the model protects.
- **Two categories of the config.** DDD is under `domain`. Use-case-driven design is under `people`. A lock on one says nothing about the other.

What would change the answer

- **From simple CRUD to DDD.** Trace one real change of policy, or the next one that you know of. If several operations work out the same decision, try one shared procedure first. Move to a model when the next agreed case still needs several meanings, life-cycle rules or translations that the procedure can't make clear in one place. You need an expert who can settle the meanings.
- **From DDD back to simple CRUD.** Give the plain design the same facts and the same failures. If one shared rule and one guarded write carry every outcome that matters, take the plain one. Prove first that the existing callers, data and logs still work.
- **From a short story to use cases.** Follow a failed or delayed result to the person's next step. If nobody can say whether it worked, what the person may be told or how they continue, write the paths.
- **Back to a short story.** The ending and the recovery already exist, no new permission or state is involved, and a few examples cover the change.
- **More teams or callers join.** Separate meanings ask for a border between contexts. One result that spans teams asks for a use case.
- **Something else is wrong.** If two saves get through at once, or a new writer goes around the guard, fix the guard. If the guard is right and people wait, look at the queries and at what competes. More modeling fixes neither.

Then open
- `cache/storage/transaction_script.md` or `cache/storage/active_record.md` (developer), or `cache/storage/enterprise.md` (architect): simple CRUD.
- `cache/domain/domain_driven.md`: the part where words and rules are disputed.
- `cache/people/use_case_driven.md`: the endings are unclear.
- `cache/domain/which_one_fits_structuring_business_logic.md`: the words are clear, and the question is where one rule lives.
- `cache/people/which_one_fits_discovering_user_needs.md`: nobody can say what the person is trying to get done.
- `cache/data/data_centered.md`: the work is an import, an export or a report.
