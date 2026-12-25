# Take structure out: design version

Purpose
- Make a design simpler by taking out a piece that no longer earns its place, without losing what it quietly does.

Use it when
- Somebody says "there are six layers for one form, make it simpler", or a developer pushes back with "this layer only passes values along".
- An interface has one implementation and no stand-in in any test, or a plug-in point has one plug-in, years after it was built.
- Every change has to go through a piece, and none gets easier because of it. Or two parts change together every time.
- The machinery around a few rules is larger than the rules, and changes more often.
- The reason for a structure is gone: a provider was dropped, the heavy reads were solved another way, or nobody asks about the history.

## Don't use it when

- The piece stands in front of something that you don't control, such as a provider that is still in use. One implementation is reason enough there.
- The next agreed piece of work needs it.
- Nobody works in this code, so it's in nobody's way.
- People would lose something that they use. That's switching it off: `cache/running/switch_off.md`.
- Nobody knows what the part should do. Start with `working/recover_a_design.md`.

## Ask first

The code and the developer answer these:
- What would a caller lose without it: in what they may do, what they get back, or what they can rely on?
- Which likely change does it keep away from the callers? Try one on paper, such as moving the data to another store.
- What was it built for, and what shows that this reason is gone? When nobody wrote it down, say so. Don't make one up.
- Who uses it from outside: another team, an extension, an old version of the app, a saved link?

The owner answers these:
- Is something agreed that needs it?
- Will somebody ask about the past, such as why a refund was refused? How long does that have to be kept? A law can decide that, and laws aren't covered here.

## What it costs

A piece that stays is one more stop in every change. Taking it out costs more, the more it has stored or sent:

| What goes | How much work that is | What can't go with it |
| --- | --- | --- |
| A class, an interface or a layer that only forwards | A refactoring, with the same tests before and after | The duties in the next table |
| A functional core that only hands values through | One operation at a time goes back into its handler | The time as an argument, the guard, the order of effects |
| A presenter or a view model that copies the model | One action or one value at a time | The model apart from the screen, and its check at the write |
| A model or a store made for reading | The new way to read stands beside the old one, and both get compared | The choice of fields, the request keys |
| A plug-in | It gets no new work, finishes the old, and answers for what it has sent | The plug-in itself, until every case is settled |
| Event sourcing | The table with today's state becomes the truth. Every writer moves to it, and writes a log entry with each change | The old events, read-only. The list of messages to send (outbox) |
| A service of its own | Going back into one program is a project, and it isn't covered here. Start with `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` | The same duties |

## How it shapes the parts

**Give every duty a new home before the piece goes.** Look for all of these:

| What it may carry | Where that can live without the piece |
| --- | --- |
| The permission check | In the one operation that every way in calls |
| The log | In the same operation, so that nobody gets the data without it |
| The choice of fields | In a function or a view that returns only what this reader may see |
| The guard: a version check or a lock at the write | At the write, or as a rule in the database |
| The request keys, which make a repeat safe | In the store. A retry on the next day still has to get its first answer |
| The order of effects: save first, then tell others | In the handler. The list of messages to send is saved with the change |
| What an answer means, such as "refused", "not available" or "as of 8:30" | In the new way. Otherwise the old way stays until nobody relies on it |
| What is still open: stored records, waiting messages, links that are sent | With an old reader, until the last one is settled |
| The facts behind a past decision | In a record, with the version of the rule that was used |

## Rules

- **Judge a piece by what its callers would lose, and not by its length.** A method of one line can keep a promise, such as hiding how the data is stored. Many calls that only pass through (an architecture sinkhole) are a reason to look. No number decides.
- **Flexibility counts when you can name the change, and who wants it.** An interface can come back on the day that a second implementation arrives. History that nobody recorded can't. So be quick with an interface, and slow with stored data.
- **"It's only a read" is no reason.** A read can need a permission, a log entry and a choice of fields.
- **Take out only what is dead.** When one harmless read goes through four layers, a named shortcut for that read can be enough. It may only read, and it returns only what all its callers may see. It ends when the result starts to promise more.
- **Stop new use first, then finish what is open, and delete last,** whenever the piece has stored or sent something.
- **Taking a piece out keeps every promise.** When a promise changes, it's a change of the design, and not a simplification.

| What goes | Who agrees |
| --- | --- |
| A piece inside one part that the design doesn't name, when every promise stays | The developer. It's a refactoring |
| A piece that the design names, when every promise stays | You. The design entry changes first |
| A promise, stored data, something that others have built on, or a structure that the owner chose or locked | The owner, before anything starts |

## Steps

1. Walk one real case from its entry point to the saved data and back. At each stop, note what changes: what goes in, what comes out, what is promised, and who can take the next step.
2. Walk one that gets refused, and one that comes in twice. They show the checks and the keys that a normal case hides.
3. Find every other way in: jobs, exports, scripts, caches, old versions of the app. Ask the developer too, because some of them don't stand in the code.
4. Decide for each stop: it stays, one read gets a shortcut, or it goes.
5. Give each duty its new home, get the yes that it takes, and write it into a design patch.
6. Set the order of the work. Inside one part, the same tests are enough. When data is stored or others depend on it, the new way stands beside the old one, and both get compared: also with empty results, refusals and a busy hour. Then the callers move in groups.

## What to write in the design

- What went, what it had been for, and what shows that the reason is gone.
- The new home of each duty.
- What would bring it back, such as a second provider.
- What stays for a while, such as an old reader or an archive, and what ends that.
- When you keep the piece after all: why. Then the question needs new facts the next time.

## What to look for in a plan

- A class gets deleted, and the plan doesn't say what it carried.
- The pages move. The nightly job, the export and the old app don't.
- The tests only try what is allowed. A stranger, a double click and an old link are missing.
- An error, a stored format or the order of results changes, and the plan calls that "no change".

## Watch for

- You defend a piece as "clean" or "flexible", and can't name the change that it helps.
- Each new case breaks an abstraction open. The guess behind it was wrong. A table or one function may fit what really changes.
- Two views of the same data become one, and a private field shows up where it was left out before.
- A cache that answers before the permission check and the log.

## Example

A shop's return form goes through a page, a controller, a service, a manager, a repository and a table.
- The controller and the manager hand on the same values, and only this page uses them. They go.
- The repository has one implementation, no test replaces it, and it returns the table's own rows. It goes too.
- The service looks almost as empty. But it checks that the order belongs to this customer, leaves out the fraud note, and remembers each request's key, so that a double click makes one return. It stays.

## Done when

- For each stop that is left, you can say what its callers would lose without it.
- Every duty has a home, and something shows that it works there.
- The design says what went, why, and what would bring it back.

## Then open

- The structure's own skill, such as `cache/code/layered.md` or `cache/storage/event_sourcing.md`, for what it promises.
- `cache/describing/which_one_fits_an_unknown_structure.md` when nobody knows what it is.
- `subjects/changing_what_exists.md` when others have built on it.
- `working/answer_a_pushback.md` when a developer asked for it.
- `subjects/record_a_decision.md` to write it down.
