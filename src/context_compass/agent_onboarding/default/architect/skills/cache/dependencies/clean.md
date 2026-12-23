# Clean architecture: design version

Purpose
- Decide whether business-wide rules, the rules of single tasks and the technology get separate homes, and design what crosses between them.

Use it when
- Some rules hold for the whole business and others for one task only, and they change for different reasons.
- Several channels need the same outcome, each in its own words or with its own next step.
- Screens, frameworks or providers will change while the rules stay.
- The config, a design entry or a design ticket names clean architecture.
- You check a plan for a part that uses it, or a developer says that it doesn't fit.

## Don't use it when

The plain way is one service per task, also called a transaction script. It runs from the request to the transaction, uses the framework's storage directly, keeps each rule in one function, and returns a plain result. It is enough when:

- There is one channel, one store, few rules and a thin screen.
- The screens mostly store and show records. Wrapping every database call protects little there.
- The style is new to the team and the date is near. One routine with one transaction is faster to understand, test and ship.

The plain way keeps the same obligations. Every channel uses the same service. Permission and rules are the same. Private reads are recorded. One guarded save decides, which means that it checks the rules again in the same transaction. A lost reply can be looked up.

Where things run is another question. A circle isn't a process. A process for each circle adds network delays and partial failures, and improves no dependency.

Look at the choice again when only one route with a thin screen is left, because a returned result then does the presenter's job. Look at the whole choice again when a bought service takes over the rules and only a few admin screens remain.

If the config locks clean architecture and it fits badly, say so once, with the reason. The owner decides.

## Ask first

| Ask the owner | What the answer points to |
| --- | --- |
| If this task worked in another way, would this rule still hold? | Yes: it holds for the business and goes with the entities. No: it belongs to the task |
| Who gets the answer, and does each of them need other words or another next step? | Different: a presenter for each. The same: return the result, and word it where it is shown |
| When the screen says "done", what must already be true? | "It is saved": report it only after the save is confirmed. "We have your request": that is another result, and people need a way to learn the decision later |
| Someone got a no and sends the same request again. What do they get? | The same no, and a new request for a new try. Or a new decision each time. Write down which |
| What may a person learn when the answer is no? | What the result may carry. The reason is enough. Whose booking is in the way stays private |
| Who may do this for someone else? | The permission that the use case checks before anything else |
| In which ways is this changed or read today? Think of admin screens and reports | Every change goes through the use case. Every private read gets a permission check and a log |
| What will change on its own: a screen, a provider, the storage? | A change that somebody can name is worth a boundary |

## What it costs

- Every boundary has a translation, an owner and tests.
- A reader follows one task through more files.
- The team has to know the ports, the mapping, the startup and the tests of the real adapters.
- A port that only passes values on takes attention in every review, and gives nothing back.

| | What the separation can buy | What it leaves to other work |
| --- | --- | --- |
| Tests | The rules and every storage answer, "not known" included, run without a database | The real store and the real routes need tests of their own |
| Change | A new form, a new wording or a new provider stays in its adapter | A new store still has to prove the old promises |
| Speed | An overview can have a focused read | Loading things one by one makes a list slow |
| Private data | Narrow requests and results show which data crosses | Permissions, access logs and separate storage have to exist for real |
| Uptime | Work for an outside provider is saved and sent later, so the task doesn't wait for it | A confirmed save still needs a working store |

To compare it with the plain way, trace the same two changes through both designs: one change to a form, and one to a rule. Count the rules, adapters and tests that each one touches. Keep the promises and the load equal, and count refused, late and uncertain answers too.

## How it shapes the parts

| Circle | The question it answers | What goes in | May depend on |
| --- | --- | --- | --- |
| Entities | What holds for the whole business? | Things and rules that every task has to respect. Objects, or plain data and functions | Entities |
| Use cases | What does the system do to reach one person's goal? | One task each: its request, its result, its permission, its steps, and the contracts that it needs. A gateway is such a contract, for storage or another outside service | Entities and use cases |
| Interface adapters | How do we translate for one side? | Controllers turn input into a request. Presenters turn a result into words and next steps. Storage adapters turn a gateway into queries, rows and errors | The use cases' contracts, entities and their own code |
| Frameworks and drivers | Which tools carry it out? | The web framework, the database driver, provider clients, and the startup that connects it all | The adapters and the use cases' contracts. The startup may use everything |

The circles are a guide. Add a boundary where two rules change for truly different reasons.

**Where a rule goes.** Ask why it would change. Take a school where students join clubs:

| The rule | Its place | Why there |
| --- | --- | --- |
| A student is never in two clubs at the same hour | Entities | Joining, swapping and moving a club to another hour all have to respect it |
| Older students join first, during the first week | The use case "Join a club" | It is about how this task is offered. It can end, and no other task notices |
| A refused swap keeps the old place | The use case "Swap clubs" | Only this task has an old place to lose |
| "This club is full now" | The presenter | Only the words change |
| Two students never get the last place | Stated by the use case, enforced by the store | Only the store sees both requests at once |

That two screens share a rule is a reason to share the code. It doesn't prove that the rule belongs to the whole business.

**Return the result, or hand it over.** A use case can return its result, and the caller words it. That is enough for a short task with thin wording. An output port is a contract that the use case owns for handing its result to a presenter. Use one when callers bring different presenters, when the presentation has behavior worth testing by itself, or when the result goes through a mechanism that is useful by itself. The dependencies point inward either way.

**Storage.** Plain facts cross the boundary, and the use case builds the entity from them. In onion architecture, the store hands back the finished business object. The promises are the same. With one database technology, one outer module can do the mapping and call the driver. It then sits with the drivers. Split them when the mapping is shared or useful by itself.

**Permission and logs.** Who may do it belongs to the use case. So does the duty to record a private read. Passwords, connections and the technology of the log belong outside.

**What it combines with.** It works inside one module of a modular monolith, and inside one service. Domain-driven design can supply the entities (`cache/domain/domain_driven.md`). When it keeps rules out of use cases, it means the rules of the business. Who may do a task, in which order and until when still goes with its use case. One design can also be onion, hexagonal and clean at once. Use the name whose question is still open. Clean asks which rules belong to the business, and which to one task. Onion asks who owns the business model. Hexagonal asks which conversations cross the edge, and who starts each one.

## Rules

The developer has the same rules, with the same numbers and the same words.

1. **Let every dependency point inward.** This is the Dependency Rule. An outer part may use anything further in. An inner part never names anything further out, and never takes data in its shape. Arguments, results, errors and shared helpers all count.
   - Why: a new form or a new database then changes a translation, and the rules stay as they are.
2. **Place a rule by the reason it would change.** A rule that holds across the business goes with the entities. A rule about how one task is done goes with its use case.
   - Why: a change to one task then leaves every other task alone.
3. **Each use case owns its request and its result, in business words.** No result speaks of web pages or database rows.
   - Why: the same answer then serves every channel. A web status such as 200 hides whether something was saved or only looked free.
4. **The use case owns the contracts that it calls.** The outside implements them. This is dependency inversion.
   - Why: the call can go outward while the dependency points inward.
5. **The presenter chooses the words and never changes the outcome.** It adds no facts, and it offers no action that the outcome doesn't support.
   - Why: "Please join again" after an unknown result starts a second request.
6. **Report success only after the save is confirmed.** Work that was only accepted for later gets a result of its own.
   - Why: a free place on a screen is an offer. Only the confirmed save gives it to someone.
7. **Keep refused, not saved and not known apart.** Each one has its own safe next step.
   - Why: a refusal is a decision. A failure that is proven can be tried again. Anything else has to be looked up first.
8. **Check permission first, then look for an earlier result, then decide.**
   - Why: a caller without permission learns nothing, and a repeat gets its own answer even when the place is taken by now.
9. **The use case states the guarantee, and the store enforces it when it saves.**
   - Why: two callers can both see the last free place before either of them saves.
10. **Send every change through its use case, whichever route it comes from.** A read of private data needs its permission check and its log as well.
    - Why: a direct update goes around the permission, the rules and the log.
11. **Choose the concrete parts at startup.** Shared setup may live as long as the process. A transaction and the data of a presenter live for one request.
    - Why: otherwise one person can see the data of the person before.
12. **Add a boundary only when it protects a separate reason to change, or a test that can find a real problem.** Return the result directly unless an output port has a job of its own.
    - Why: every boundary has to be translated, owned and tested.

## Steps

To design it:

1. Take one real task before you draw the whole system. There are three good ways in:
   - A goal, such as "join this club": which facts decide it?
   - A change, such as "the office wants another message": which result carries the meaning already, and who picks the words?
   - A failure, such as "the page closed after I pressed the button": which record settles it, and what may the next screen show?
2. Write what the person wants, and what the use case has to decide for it.
3. Place each rule by the reason it would change.
4. Write the request: only what the caller wants. What the system works out itself stays out. Who is asking comes from the sign-in, never from the form.
5. Write every result: what is true then, the safe next step, and what it may reveal. When two reasons can be true at once, say which one comes first.
6. Write what the save guarantees: which rules it checks again, and what it keeps together.
7. Decide for each channel: a returned result, or an output port with a presenter.
8. Draw two views: who depends on whom, and who calls whom. Only the first one has to point inward.
9. Set the plain way beside it, with the same obligations. Let the owner choose, unless the config locks the choice.
10. Write it down, and leave simple screens plain.

To find out whether code follows it already:

1. Take one thing that a user does. Write down the entry point, what the startup connects, the request, the use case, the rules that it applies, and the adapter that writes.
2. Then read it backward. The storage adapter should name the contract that it implements, and every type in that contract should belong to the use case.
3. Look for a rule that exists twice, and for changes that go around the use case.

To judge a change later:

| Someone wants to | What it is |
| --- | --- |
| Reword a message, with the same meaning and the same next step | A change of the presenter. The design stays |
| Use another provider or database that keeps the same promise | A change of an adapter and the startup. The design stays, and the new one has to prove the promise |
| Use a store that only queues the save | A change of the promise. "Joined" would now mean "received". Decide it first |
| Drop an output port that only passes the result on | Fine, when the result and its meaning stay. Update both views |
| Keep a report that reads the tables directly, and nobody decided it | A finding. Ask the owner what was meant. Then give it a use case, or an allowed read with its own log |
| Offer a new kind of thing | A design change, with its own steps below |

To add a new kind of thing, such as online clubs that need no room:

1. Write the old promise and the new one, and who decides.
2. Make the kind explicit. A pretend room called "Online" would allow only one online club at a time.
3. Give each circle its part: the rule, the results, the views and the outside client.
4. Prepare the storage and every reader before the first one can be saved.
5. Switch it on where the save is decided, and shut out old versions there. A setting that an old process has already read doesn't stop it.
6. Say how it is undone. After the first real one, stop new ones and keep a version that can show, change and cancel it. A version that can't read it is no way back.

To answer a pushback:

- Ask for the real change that hurt, and trace it together.
- Drop a port or a mapping that only passes things on. Keep the direction.
- When a boundary protects a promise, say which promise.
- When few rules are left and most edits touch every circle, offer the plain way with the same obligations. If the config locks clean architecture, bring that to the owner first.

## What to write in the design

In the HLD:

- Which parts are built this way, which stay plain, and why.
- What would reopen the choice.
- What is fixed and what is free.

In the SDD, or in the HLD when the part has none, for each use case:

- The request, and who may send it for whom.
- Every result, from the table below.
- What the save guarantees, and what is stored together.
- The order of the checks.
- Each contract that it calls, with what the other side has to promise.
- The two views from the steps.

In the design entry, write only what must stay true. No files and no classes. Say where the requests and the results stand, because the developer works from the entry. Name clean architecture there. The project manager copies it to the design ticket, and that opens the versions of the other roles.

| Result | What is true | Safe next step |
| --- | --- | --- |
| Done, such as "joined" | The save is confirmed, and the result carries a reference | Show the reference |
| Refused by a rule | Nothing changed. When a refusal is final, it is stored with the request key | A new request with a new key |
| Not allowed | Nothing was decided, and nothing is revealed | Sign in differently, or get help |
| Key conflict | The same key came with other content. The earlier request stands | Look at the earlier one, or start a new one |
| Not saved | The store proved that nothing was written | The same request again, with the same key |
| Not known | It may be saved, and the confirmation got lost | Look it up with the same key |
| Received, only when the design accepts work for later | The request is stored, and nothing is decided | Come back for the decision |

A request key, also called an idempotency key, is an identifier that stays the same when the same request is sent again. Keep the results that can happen in this use case. Input that is broken or unclear never becomes a request, because the controller sends it back.

What stays fixed when a project asks for clean architecture, and what is free:

- **Fixed:** dependencies that point inward, business-wide rules apart from task rules, a request and a result for each use case in business words, contracts that the use case owns, and changes only through use cases.
- **Free:** the number and names of the circles, functions or classes for the ports, a returned result or an output port, one storage module or two, and one process or several.

## What to look for in a plan

- The request and the results use business words. Send back a status code, a page text or a column name, even inside a class that the use case owns.
- Each new rule has a place, and the reason why it would change.
- Every presenter handles every result. After "not known" it offers a lookup, never a fresh start.
- No controller and no presenter works out a business rule by itself.
- The forms that real clients send today go through the controller in a test, older versions included.
- Two callers at once are tested on the real store. A stand-in can't show a race.
- The expected results come from the design, not from the stand-in.
- Every new port has a reason. One that only passes a value on goes back.
- "Saved" didn't quietly become "queued".
- No presenter keeps data from one request to the next.
- The checks fit the change. An ordinary change needs checks for what it changes or could break. A new boundary needs two: the direction of the dependencies, and a run through the real route.

## Watch for

- **Inward on paper.** A class inside the use case has a field for the web status. The import check is green, and the decision still speaks web.
- **The right folders and the wrong route.** A general admin screen updates the table and goes around the use case. Follow the routes, not the folders.
- **A presenter that guesses.** "The chess club has a place" is true only after a fresh search that this person may do.
- **A refusal that tells too much.** It names the other person, or answers someone who may not ask.
- **A signal from outside that becomes a fact.** A click on a link doesn't prove that someone took part. The owner decides what counts.
- **The framework's storage class as an entity.** The entity then depends on the outside. Keep that class in the mapper.
- **An entity that serves one task.** A rule moved inward because two screens share it. Now one task can't change without the others.

## Example

A school lets students join clubs online. The office signs up students who call.

- **For the whole business:** a student is never in two clubs at the same hour, and a club has a fixed number of places. Joining, swapping and moving a club all respect both.
- **For the task "Join a club":** older students join first, during the first week. A student joins only for themselves. The office may do it for any student.
- **Results:** joined with a reference, club full, hour clash, not open yet, not allowed, key conflict, not saved, not known.
- **Two presenters,** because the next step differs. A student reads "This club is full now" and gets a link to the list. The office reads "Full" and gets a button that searches other clubs. Neither one says that another club has a place before a search has found it.
- **The save guarantees** that the last place goes to one student, and that no student ends up in two clubs at the same hour. That holds for two requests at once.
- **What stays plain:** the list of rooms is a simple screen.

The design entry then says what must stay true:

- "Joined" means saved. Nobody sees it earlier.
- A repeat of the same request gets the same answer, a refusal too.
- A refused swap keeps the old place.
- No result speaks of web pages or database rows.
- Every sign-up goes through the same use case, from the site or from the office.

## Done when

- Every rule has a place, and you can say why it would change.
- Every use case has its request and all of its results, each with a safe next step.
- The guarantee names every shared thing and what is stored together.
- Each channel has a returned result or a presenter, with a reason.
- The plain way stood beside it with the same obligations, or the config locked the choice.
- The design says what stays plain, and what would reopen the choice.

## Then open

- `cache/dependencies/which_one_fits_dependencies_inside_an_application.md` while the choice is still open
- `cache/dependencies/onion.md` when one rich model of the business is the heart of the part
- `cache/dependencies/hexagonal.md` when the question is which conversations cross the edge, and who starts them
- `cache/storage/enterprise.md` when the plain way wins
- `cache/people/use_case_driven.md` to find the tasks and their results with people
- `subjects/contracts_between_parts.md` to write what each side promises
- `subjects/what_happens_when_it_fails.md` for lost replies and outages
- `cache/data/schema_evolution.md` when a new kind of thing has to live beside old records
- `cache/describing/decision_records.md` to record the choice
