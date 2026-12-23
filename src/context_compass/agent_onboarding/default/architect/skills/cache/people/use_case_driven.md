# Use-case-driven design: design version

Purpose
- Work out every way that a goal can end, and let those endings decide which parts there are and what each one promises.

Use it when
- A request looks like one step, but it can end in several ways that matter to different people or channels.
- Two people or two channels can go for the same thing at the same time.
- A reply can get lost, and somebody then has to find out what happened to their request.
- People use one word, such as "confirmed", for different effects.
- Several teams or an outside supplier need one stable view of the outcome.
- Who may see, do or refuse what has to be explained the same way across many paths.
- The config locks it, or the owner asks for use cases, Use-Case 2.0 or UML use cases.

## Don't use it when

The plain way is a user story, the exact rule, and three examples beside it: it works, it is refused, the reply got lost. Stay with it when:

- The outcome and its few checks fit into one conversation, and the rule is stable. Somebody who sets a preference needs no more.
- One protected operation already does the writing, people can already look up a result, and the change touches one accepted rule. A second copy of the design adds nothing.
- One rule is the whole risk. A narrow contract and a test with competing writers settle it with less reading.

Do something else first when:

- The open question is whether people understand the screen. Let somebody try it. A long written case looks settled before anybody has tried anything.
- The part is bought and proven. Design the integration, and get proof that the product supports the refusals, the recovery and the privacy that you need.

A small goal becomes a full case when one of these changes:

- A second channel offers the same thing, and has its own meaning of "done" or leaves a different record.
- Somebody starts in one channel and has to finish in another.
- A new writer can change the answer, such as an import or a waiting list.

More load alone isn't one of them. A load test answers that. And if the short contract already names the new channel, every writer and the way back to the first result, the short contract still wins.

How much you write and how well the data is protected are two decisions. A short story doesn't excuse an unprotected write, and a full case protects nothing by itself. Both can end in the same simple procedure with a constraint in the database.

If the config locks this for a small goal, keep the method and write less: the subject, the goal, the endings that matter, the rule, and a check for each ending. None of its forms chooses a database or splits the system into services. If the owner names one, add what belongs to it:

- **Use-Case 2.0:** stories and slices. A use-case story is one complete path under concrete conditions, with its checks. It isn't the user story of a backlog. A slice carries one or more stories through five states: scoped, prepared, analyzed, implemented and verified.
- **UML use cases:** the relationships with their exact meaning. The table is under "How it shapes the parts".

## Ask first

Let people finish telling you what they saw before you ask what should have happened. One account shows what one person saw from one place. It isn't the rule yet.

| Ask | What the answer decides |
| --- | --- |
| "Tell me about the last time this went wrong. What did you see, and what did you do next?" | Which endings the usual path hides |
| "What can they finish here and walk away with?" | The goal. Picking a date or pressing a button isn't one. Looking at what you already have is one, although it changes nothing |
| "What are we building, and what stays outside?" | The subject. For a whole application, the website is inside. For an API, the website is a caller, and so an actor |
| "Who uses the software in each channel, and who is it for? Who could be hurt although it worked?" | The primary actor, the beneficiary, and the interests that the guarantees protect |
| "The phone call came in first, but the web request was saved first. Who gets it?" | The moment that counts |
| "What may we tell the one who doesn't get it?" | The words of the refusal, and what stays private |
| "They ask for a change and can't have it. What happens to what they had?" | The promise of every move or swap |
| "The answer never reached them. Who may look it up, and for how long?" | Which results are kept, who may read them, and how long a repeat is safe |
| "Nobody can tell whether the message went out. Wait, or risk sending it twice?" | The owner's choice, when the provider neither recognizes a repeat nor reports a final status |
| "Who sees that it really happened?" | For things in the physical world: the observer. A reply that says "I'm coming" isn't an arrival |

Sort what you hear before you write it down:

- "Put a button beside every club." That is a wish about the screen. Ask what they want to rely on once they have pressed it.
- "I had it open on my screen first." That is something they saw, and maybe they expect a hold. Ask what should hold the thing, if anything.
- "Then I called, and somebody else answered." Another person continues the same work. Ask how that person finds the first request, and whether they may.
- "The teacher can't take more than twelve." That is an obligation. It belongs in the guarantees, whoever said it.

The moment that counts needs a clear answer, because every contest depends on it. The simple rule is that the first request that qualifies and commits gets it. A screen or a phone call holds nothing. If the owner wants the first one to arrive to win, the design needs three more things: a recorded arrival, one order across all channels, and an end to the priority. Say so before they choose.

## What it costs

- Upkeep. The words, the paths, the parts and the tests have to stay in step. One changed rule touches all of them.
- The owner's time before there is anything to see. They read and settle every important path.
- Late feedback, if you write every case in full first. Write in full only where a misunderstood ending would change the design.
- Stored results and traces. They can hold sensitive data, so they need a permission and an end date.
- A guard that all writers share. The wider it is, the more requests wait for each other.
- A false feeling of safety. A trace that looks complete hides the writer that it leaves out.

You get every ending in one place, each with a part and a check. With user stories alone, rules that belong together scatter over many items as channels are added.

## How it shapes the parts

Work backward from the endings. Ask four questions about the success, about each refusal and about a lost reply:

1. Which record proves that it ended this way?
2. Which part alone may write that record?
3. What still has to be true at that moment?
4. Who may read it later, and from which part?

The answers usually lead to these responsibilities. They can be functions, modules or objects in one application.

| Responsibility | What it promises |
| --- | --- |
| Entry, one for each channel | Finds out who is calling and for whom they may act. Makes sure that the caller has the request's reference before the request is sent. Decides nothing else |
| Offers | Shows what looks possible. It can be out of date, and it holds nothing |
| Decision | Checks every condition, takes what it needs and stores the result, all in one commit. The only way to write these facts |
| Results | Answers "What happened to my request?" from the stored result, under the reader's own permission. Writes nothing |
| Current state | Answers "What do I have now?" The thing can have moved since the decision |
| Messages | Sends what was saved together with the decision. Sending again isn't deciding again |

What follows from it:

- **Conditions that are decided together belong to one part.** If two parts own one condition each, two reads in a row don't give permission to commit. The design then has to say how both conditions hold when one of the parts fails or changes its answer.
- **"Nothing is in the way" can become false through an insert.** Another request adds its record while yours is being saved. A version number on your own new record doesn't notice that. The guard has to be something that both writers touch: a lock or a row for the scope, or a constraint that rejects the second one.
- **The request's reference (often called an idempotency key) is unique over everything that the case covers,** not within a day or a site. Otherwise one reference can pass two guards and commit twice.
- **A wider scope needs a wider guard.** When the same person or thing can now be at two sites, one part decides for both sites. Two parts that send each other copies leave a gap.

If you draw it in UML, the drawing shows the subject, who takes part, and which cases share behavior. It doesn't show order, permission or who wins. For those, write the histories down. If the readers aren't sure of UML, stay with prose.

| Relationship | Only when | Arrow | Not for |
| --- | --- | --- | --- |
| Include | Both cases need the same behavior with the same inputs and results, and it always runs when the path gets there | Dashed, from the case that uses it to the shared one | Code that two cases happen to share |
| Extend | An addition with its own condition, at a named point (the extension point) of a case that is complete without it | Dashed, from the addition to the base case | A refusal that the case owes. That stays in the text |
| Generalization | The special case keeps every promise of the general one | Solid, with a hollow triangle at the general end | Two channels of one case |

## Rules

The developer has the same rules with the same numbers and the same words.

1. **One case for each goal. Channels with the same endings and the same rules share it.** A copy for each channel drifts away from the others. In the design: one text, plus only those differences that change an ending, what is shown or the way back.
2. **A condition that can change before the decision is checked at the decision. It makes an ending, not a precondition.** As a precondition, it leaves the case silent exactly when the system has to refuse. In the design: one numbered ending for each such condition.
3. **The commit decides. What a screen showed, or which request came in first, holds nothing unless the case says so.** Requests from different channels have no common order before that. In the design: the moment that counts, and why the owner chose it.
4. **Every write that can change the answer goes through the same guard.** A guard stops only those who use it. In the design: the guard, what it covers, and every writer: all channels, moves, cancellations, imports, overrides by staff, scripts.
5. **A refused request changes nothing but its own recorded result.** People plan with what they still have. In the design: what stays, for each ending. Say it about this request. Another one can change the same thing a moment later.
6. **A move keeps the old until the new is taken. Both happen in one commit.** They asked for a swap, not for a cancellation. In the design: an ending for the refused move, with the old one untouched.
7. **Success is only reported from the committed result.** Somebody acts on it, and an open write can still be undone. In the design: which record allows which word.
8. **Within the retry period, the same request again gets the first result. It adds no effect, even if the decision would come out differently now.** People repeat because they didn't see the answer. In the design: how long that period is, and that the permission to see the result is checked again.
9. **The same reference with other content is a conflict. It changes nothing.** One reference stands for one intention. In the design: what counts as content. It is what the person chose. What the system picked itself, such as a seat number, belongs to the result.
10. **Unknown is its own answer. It is never shown as a refusal, and it allows no fresh request until the first one is settled.** The first request may still commit. In the design: who settles it, and how.
11. **Asking what happened changes nothing, and it has its own permission.** Reading a result and asking for something new are two rights. In the design: who may read which results, and for how long.
12. **What was decided then and what is true now are two answers.** The thing can have moved since. In the design: two goals, "What happened to my request?" and "What do I have now?"

## Steps

1. Write the subject in one or two sentences: what is inside, what is outside. Choose the boundary at which people can talk about the outcome. A timer inside the system is a trigger, not an actor. An outside system that asks for something is an actor.
2. List the goals. For each one, name the actor, the goal and the ending that the actor would recognize. Include goals that only look something up. Read the list back to the owner.
3. Write at the level of a user goal. A summary goal, such as "get children into clubs", holds several of them. A subfunction, such as "find the child's record", becomes a case of its own only when several cases need exactly the same result from it.
4. Choose the form for each goal. A brief gives the goal and its gist, and is enough while the goal is still being found. A casual one adds the important endings in a few paragraphs. A fully dressed one has every field and numbered paths. Take the one in which the open disagreement is easiest to see.
5. Write the usual path (the main success scenario). Each step is one intention of the actor or one responsibility of the system, in the owner's words. "Takes the place and records the result together" is an obligation. "Calls the place service, then the result service" is already a design.
6. At every step, ask what can be different here. Hang each ending (an extension) on the step where its condition shows up: 4a, 4b. The table below has the usual ones.
7. Write two guarantees: what is true on every ending, and what is true when the goal is reached. People have to be able to check both from outside.
8. Take each open ending to the owner as two short histories that differ in one thing. Say what each choice costs. Write down the choice and its reason.
9. Give each ending its part and its record. This is the realization of the case. Then walk through complete scenarios with real facts. Walk through each contest in both orders.
10. Say which endings the first live slice owes. A slice is a piece of work that carries whole paths to a usable ending. A trial with made-up data can leave refusals for later. A live slice can't.

| Ask at each step | The usual ending |
| --- | --- |
| Not allowed, or can't be verified? | Refused, with the permitted way to go on. It doesn't say whether the thing exists |
| Nothing fits? | Nothing has happened. Offer a wider search or another route |
| They change their mind before sending? | Back to the choice. No conflict |
| Taken since it was shown? | Refused, nothing taken, no names. They may choose again, as a new request. Write one ending for each condition that can fail |
| The same request again? | The first result |
| The same reference, other content? | Conflict. Nothing changes |
| An expired reference? | Refused without an effect. It doesn't prove that the first attempt failed. Offer the lookup |
| It never got in? | "Not available, try later." Only when the system can show that the request had no effect |
| Nobody can tell? | Unknown, with a way to check. Silence is never a yes |
| The reply got lost? | Look it up with the reference, also through another channel |
| The reference is lost too? | Search the person's own requests by what they asked for. Without one clear match, it stays open. Finding nothing doesn't allow a fresh request |
| Somebody else takes over, or the permission ended, after it may have been saved? | A new action needs all checks again. What may already be saved gets looked up first |
| Asked later, after a move? | The old result as it was, and the way to the current state |
| An optional extra fails, such as a printout? | The case still ends well. If it is the only usable result, it isn't optional |

When an accepted case changes:

1. Find the sentence in the case that the change would make false. Start there. If no sentence becomes false, only the code changes.
2. Weigh the options. Include "leave it as it is" and a simpler rule that does for now.
3. Follow the change through the goals, the paths, the guard and its writers, the results, the messages and the checks.
4. Work out the new limit on both sides: exactly on it, and just short of it. Then take both orders of a contest.
5. Say what old records and requests mean. A missing field gets its old meaning. A stored result keeps the rule that it was decided under. A pending request is decided by the rule in force when it commits.
6. Let a replacement wait until the first request is settled: closed with a stored result, or done. Silence or expiry doesn't settle it.
7. Order the switch. Old records get their new fields, and every writer goes behind the new guard. Old workers that could still write past it are stopped. Only then do people get the new choice.
8. Say how to go back. The old rule can return for future requests. What people already have stays, and has to be served.

## What to write in the design

- **HLD:** the subject, the list of goals, the words below, the rules that several cases share, the moment that counts with its reason, and which goals get a full case.
- **SDD, or the HLD when there is none:** the full case, in the form below.
- **Design entries:** for each part, the endings that it stands behind, written as promises. "Places: a place and its result are stored together. A refused request leaves every place as it was. The yearly import comes through here too." The line "Details" says where the case is, because the developer builds from it. Name `use_case_driven` there. The project manager copies it to the design ticket, and that opens the versions of the other roles.
- **Design ticket:** the case, the numbers of the endings that this piece builds, and those that it leaves out, with the reason why that is safe.

```
Case: <verb and object, as the actor would say it>
Subject and level:
Primary actor, for whom, who else has an interest:
Trigger:
Preconditions: <settled before the first step, and by whom>
Minimum guarantee: <true on every ending>
Success guarantee: <true when the goal is reached>
Usual path: 1. ... 2. ... 3. ...
Other endings: <4a> <condition>: <what changed>, <what stayed>, <what the person learns>, <where it goes on>
Parts: <step or ending>: <part>, <record that proves it>
Guard: <what it covers>, <every writer of the same facts>
Repeats: <how long the same request gets the first result>, <what counts as content>, <who may read a result, and for how long>
Special: <privacy, logging, time limits>
```

Fix the words that people will read. Each one has its own proof:

| Word | Say it only when |
| --- | --- |
| Received | A part that can answer for it has the request |
| Pending | The system knows this request, and knows that it is still open |
| Unknown | This route can't find out. Another one may |
| Refused | This request is finished and had no effect |
| Done, such as "booked" | The record is committed |
| Sent, delivered, answered | Somebody saw exactly that. None of the three follows from another |

A time limit needs its first moment, its last moment and the requests that count. "A first status within two seconds" and "a final result within two seconds" are two goals. Add up the expected times along the path before you settle the parts. Calls to other parts in a row and the wait for the guard often decide it. The sum can rule a design out. It can't prove that one is fast enough.

## What to look for in a plan

- It names the case and the numbers of the endings. For each ending that it leaves out, it says why the piece is safe without it.
- It goes in through the route that people use, or it says that it is a trial with made-up data.
- The checks and the write are one guarded step. "Look first, then save" is a break, however short the time in between.
- It lists every writer of the same facts, and says how it looked for them. Ask about imports, overrides by staff, scripts, the other channels, and the old system if it still runs.
- The tests of a refusal read the stored facts, before and after. The error message proves nothing about them.
- Each contest is tested in both orders, with one condition at a time, on the storage that will be used.
- The reference is unique over the whole case, and it is stored with what the person chose.
- Messages come from the committed result.
- A timeout leads to "unknown" and a lookup. It never starts a new request.
- The plan may be simpler than your drawing. Hold it against the endings. If every ending holds, take the simpler one.

## Watch for

| What you see | What to do |
| --- | --- |
| The actor is "the website", and the website is part of the subject | Go back to the subject. Name the roles, such as parent and office |
| Steps with clicks, tables or calls | Write what the system owes. The parts come later |
| "The place is free" as a precondition | Make it an ending at the decision |
| A case for each screen or each channel | Write one case, and note only the differences that change an ending |
| "Free when shown" as the promise | It has no moment that counts. Ask who wins |
| An ending that says "shows an error" | Say what changed, what stayed, and what the person can do now |
| "It expired, so it didn't happen" | Expiry settles nothing. Look it up |
| A refusal that the case owes, drawn as an optional extension | Move it into the text of the case |
| A drawing as the answer to "Who wins?" | Write the two histories |
| A correct "unknown", and a person who still can't tell whether to come | Let somebody go through the recovery alone. If they need help, it doesn't work alone yet |
| A list of writers that nobody has checked | Ask how it was made. The missing one does the damage |

## Example

A school lets children join clubs. Parents sign up online. The office does it for parents who call. A club has a fixed number of places, and a child can't be in two clubs at the same time.

Case: Take a place in a club. The actor is the parent, or the office for a parent on the phone. It is for the child. Other parents want the same places, and the teacher can't take more children than there are places.

- Minimum guarantee: a request takes at most one place. A refused request takes none and leaves every other place alone. Nobody learns anything about a child that they may not act for.
- Success guarantee: the child has one place in the chosen club, and the caller can fetch that result again.

1. The parent asks for clubs for a child. The system checks that they may act for this child.
2. The system shows clubs with free places. These are offers and hold nothing.
3. The parent asks for a place in the chess club. Their side keeps the request's reference before it sends.
4. The system checks both conditions, takes the place and records the result together.
5. The system shows the place. The parent can fetch it again.

| At | Condition | Ending | Part and proof |
| --- | --- | --- | --- |
| 1a | They may not act for this child | Refused, with the way to get permission. It doesn't say which clubs the child has | Families. No request exists |
| 4a | The last place went while they were choosing | Refused: full. No names. They may choose again, as a new request | Places. A stored refusal and no place |
| 4b | The child has another club at that time | Refused. The other club stays | Places, under the same guard |
| 4c | The connection breaks, and nobody can tell | Unknown, with a way to check. No new request until it is settled | Entry. It can't see the record, so it doesn't say "refused" |
| 5a | The reply got lost | They ask with the reference, or they call the office. Asking takes no place | Results. The stored result |
| 5b | The child has changed clubs since | The old result as it was, and the way to "See my child's clubs" | Results for then, Places for now |

What the endings did to the parts: in the first sketch, a Timetable part owned "no other club at that time", and Places asked it first. Then one parent takes a place in chess online while the other one takes a place in judo by phone, for the same child on the same Monday. Timetable says yes to both, and both get saved. So Places decides both conditions now.

Moving to another club is a case of its own. Its most important ending is this one: the new club is full, and the child still has the old place.

## Done when

- The owner has agreed to every ending that the first slices need. Open endings are marked, with the question and the person who answers it.
- Every ending says when it happens, what changed, what stayed, what the person learns and where it goes on.
- Every ending has a part and a record that proves it. Every writer of the guarded facts is on the list.
- Each contest was walked through in both orders.
- A newcomer can go from a sentence in the case to its part and its check.

## Then open

- `cache/people/which_one_fits_discovering_user_needs.md`: you aren't sure that use cases fit
- `cache/people/behavior_driven.md`: two people give different results for the same ending
- `cache/people/user_centered.md`: an ending is right, but nobody knows whether people understand it
- `subjects/rules_that_must_never_break.md`: before you choose the guard
- `subjects/what_happens_when_it_fails.md`: for lost replies, repeats and messages
- `cache/domain/responsibility_driven.md`: it isn't clear which part should own a decision
- `cache/domain/domain_driven.md`: teams mean different things by one word
- `cache/contracts/contract_first.md`: others build against the interface
- `cache/risk/formal_specification.md`: a rule has to hold in every order of events, not only in those that you wrote down
- `subjects/changing_what_exists.md`: people already use the case that you are changing
