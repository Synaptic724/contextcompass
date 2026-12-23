# Information hiding: design version

Purpose
- Divide a system so that each likely change stays inside one part, and write down what the other parts may rely on.

Use it when
- You can name decisions that will change, and more than one part would have to know them.
- The parts follow the steps of the work (read, check, save, notify), and every step knows the same data format.
- An outside system can fail, change or be replaced.
- People argue about a rule, so it will be revised.
- Several developers or agents will work at the same time.
- A rule must hold everywhere, such as "every read of contact details is logged".
- Small changes to existing code keep touching the same group of parts.

## Don't use it when

- **The code is short-lived.** A one-time migration, or a prototype that you build to learn something, should be easy to throw away. It doesn't have to be well divided.
- **The program is small, one person keeps it, and nothing outside is involved.** Data that everybody can see is simpler, faster to write and easier to read. When a decision changes, a search finds every place that knows it.
- **The change is imagined.** "We might switch databases one day" is weak evidence. "The new stations open in spring" is strong evidence. For a guess, plain code that is easy to change is enough.
- **Only one part knows the decision already.** Hiding it saves nothing.
- **Speed needs code that sees how several kinds of data are laid out.** Then make that layout part of an interface on purpose, and write it down as a promise.

One system can mix both ways:
- A nightly import can be a plain script of steps, as long as it writes through the interface of the part that owns the data.
- A monthly report can read a view that the owning part publishes for it.

## Ask first

| Question | What the answer points to |
| --- | --- |
| What do you already know will change, and when? | Each planned change names decisions to hide. "Maybe one day" doesn't. |
| Which outside systems are used, and which of them could fail or be replaced? | One part in front of each of them. |
| Which rules do people still argue about? | A person keeps the decision. One part carries it out, and the others ask that part. |
| What have people already been told, and what do they keep: links, letters, files, the order of a list? | Those are promises. They change only with an agreement. |
| Who builds reports from this data? | A view that is published for them, as its own promise. |
| When the answer is no, what does a person do next? And when there is no answer? | Every different next step needs its own outcome. |
| Is there a rule that has to hold everywhere? | One part owns the data and the rule, so that there is no other way in. |
| Who will work on this at the same time? | The interfaces between them come first. |
| How long will this code live? | Weeks: plain and visible. Years: worth dividing. |

## What it costs

| You get | You pay |
| --- | --- |
| A change to a hidden decision is an edit in one part | An interface for each part, to design, write down and keep |
| People and agents can work at the same time, and only have to agree on interfaces | A slower first feature, and a table of parts that a newcomer has to learn |
| Each part can be understood and tested on its own | One more place to open before you know what a call does |
| One part can keep a rule such as "every read is logged" | Every reader has to go through that part, reports included |
| A part can change its storage, add an index, or become its own service later | A little time for each call in one process, and much more over a network |

- Only those changes get cheaper that several parts would otherwise share. A decision that one part knows costs the same in both designs.
- A change that nobody listed can cut across the parts. Then it costs more than in a plain design.
- Count it for the owner. For each planned change, say how many parts have to be edited in the plain design and how many in this one. That is an argument they can check.

## How it shapes the parts

- A **decision** is a choice about how the system does something: how a thing is stored, which provider is called, who comes first.
- A part's **secret** is the decision that it hides. That has nothing to do with security. Every developer may know it, as long as no other part depends on it.
- A part's **interface** is its promise. It is everything that others may rely on: names, values and what they mean, outcomes, order, how long a value stays good, and what a failure means.
- The test is a change. When the decision changes and only its part is edited, it was hidden.

**Divide by decisions, not by steps**
- Parts that follow the steps of the work pass a data format from one to the next. Every part that reads the format knows the decision behind it.
- Start with the decisions that will change, and give each one to a part.
- The steps still matter for tracing a request and for explaining the system. Draw them as a second view. Don't let that view choose the parts.

**Group the decisions**
- Together: decisions that always change together.
- Apart: decisions that change for different reasons.
- One part for each outside system. Only that part knows its interface, its identifiers and its error codes.
- One part for each rule that people argue about. The others ask it "who is next?" and never work out the answer themselves.
- One part for each rule that must hold everywhere, together with the data that the rule protects.

**What looks like hiding and isn't**
- **Private data** (encapsulation). When an operation returns the private data, or something with its shape, every caller still knows the decision.
- **Limited access** (confidentiality). Who may see something is a rule that the interface promises. It isn't the part's secret.
- **A layer in front.** When it passes on the same raw values, it hides nothing.

**In one process, or over a network**
- The principle is the same. The price isn't.
- A call over a network can get no answer. The interface needs that as an outcome, and a safe way to ask again, such as an identifier that the caller sends with the request.
- Both sides are released separately. The old and the new interface have to work side by side for a while.
- Over a network, others really can't reach the data. In one process, that takes an agreement and a check in the build.
- For a small team with a small budget, parts in one process give almost all of the benefit. A part with a well-kept secret is also the easiest one to move out later.

## Rules

The developer's version has the same rules in the same words, with the reason for each. Use the numbers when you argue.

1. **One part knows each decision.** A decision that is likely to change is known by one part. When two parts have to agree on it, it isn't hidden yet. Merge the parts, or move the decision into one of them.
   - In the design: the table of parts gives each decision to one part.
2. **Callers use only what is promised** (program to an interface, not an implementation). A caller never reads a private name, never takes a returned value or an identifier apart, never works out the part's rule a second time, and never checks which version it got. It never relies on an order, a timing or a format that nobody promised.
   - In the design: when a caller needs more, add it to the promise.
3. **Interfaces use the caller's words.** What goes in and what comes out is in the words that the caller thinks in. It never has the shape of the storage, and it never uses an outside provider's words. The one exception is a layout that several parts need for speed. It becomes part of the interface on purpose, written down as a promise.
   - In the design: check every interface for rows, positions, keys and a provider's name. What you find goes out, or it is that exception.
4. **Never hand out what you protect.** A part returns a copy or a value that can't be changed, never its own data that a caller could change.
   - In the design: say which data only this part may change.
5. **Translate at the edge.** Errors, codes and identifiers from an outside system become the part's own outcomes before they leave it. A bug in our own code is not an outcome. It stays an error.
   - In the design: list the outcomes that a failure outside can lead to. Leave its codes out.
6. **Hide how, never what the caller needs to act.** Every case that needs a different next step has its own outcome. A failure never comes back as a "no".
   - In the design: write the next step beside each outcome.
7. **Write the promise down.** It says what each value means, which outcomes there are, in what order results come, how long a value stays good, what a failure means, and whether a call is safe to repeat. What isn't written isn't promised. Where callers would guess, write "not promised".
   - In the design: answer the six questions in "What to write in the design" for every interface.
8. **What has left the code is a promise.** A decision inside a link, a file, an export or a letter is out of reach. Old values keep their old meaning, and are never read with the new one. An old form goes when that is agreed and nothing uses it anymore. Only the owner makes an exception.
   - In the design: list everything that leaves the system, and check that no secret is inside it.
9. **A secret changes freely, a promise changes by agreement.** A part's secret can change without asking anyone. A promise needs everyone who relies on it, and the owner when it reaches the people who use the system. When they can't all move at once, add the new way beside the old one, move the users, then remove the old one (parallel change).
   - In the design: beside each promise, name who has to agree to a change.
10. **Hold a part, don't inherit from it** (composition over inheritance). Reuse a part by holding it and calling what it promises. Inherit only from something that was made for it: a small interface, a documented hook of a framework, a family of errors, or a true subtype that can replace its parent everywhere.
    - In the design: never call one part a kind of another only to share its code.
11. **Don't reach through one part to get to another** (Law of Demeter). Ask the part that you have, or take the value that you need as input. This is about structure that can change. It doesn't apply to published values such as dates, to calls that return the same object, or to plain records whose fields are the promise.
    - In the design: parts pass each other the values that are needed, not a way into their structure.
12. **A separate interface earns its place.** It needs a second version, an outside system behind it, a test that needs a stand-in, or another team on the other side. Without one of these, callers use the part directly. With several versions, one place chooses which one runs.
    - In the design: write the reason beside each separate interface.
13. **Hide what is known to change, not what might.** A planned change, an outside system, an expected failure and a rule that people argue about are evidence. Without evidence, write plain code that is easy to change, and hide the decision when the second reason to change it arrives.
    - In the design: write the evidence beside each hidden decision.
14. **Hidden is not protected.** Who may see or do something is a promise, and it is checked on every request. A private name or a token without meaning is not an access check.
    - In the design: write who may do what as a promise, and how each use is logged.

## Steps

1. **List the decisions.** Go through what the system has to do, and write down every choice about how: how things are stored, which outside system is called, what comes first, which rule chooses. Leave out what the problem itself fixes.
2. **List the likely changes.** Use what is known: planned features, outside systems, failures that people expect, rules that people argue about. Write where each change comes from, and how soon it comes.
3. **Separate promises from secrets.** What people or systems outside rely on is a promise. The owner settles every decision that reaches the people who use the system.
4. **Give each secret one part.**
5. **Write each interface in the words of its callers.** The six questions in "What to write in the design" say what belongs in it.
6. **Walk every likely change through the parts.** Name each part that would have to be edited.
   - One part: good.
   - Several parts, because a promise changes: that spread is honest. The change needs an agreement anyway.
   - Several parts, and no promise changes: the grouping is wrong. Move the decision, or merge the parts.
7. **Write it down.**

Do step 6 before there is code. Finding the same spread after a release costs far more.

**When there is code already, these signs show a decision that isn't hidden**
- One shared data structure that most parts read and write.
- An outside system that is called from many places.
- The same sum or format in several places.
- Files that keep changing together. Read those changes and ask which decision they share. Sometimes there is none.

**When the list turns out wrong**
- A change comes that nobody listed. Find every place that knows the decision, move it into one part, and add the change to the list.
- A change never comes. A small part can stay. A part whose layers nobody uses gets folded back.

**When to take a boundary out**
- Every change to the part also changes its only caller.
- The interface has an operation for each caller, and each one only forwards to one other part.
- The decision hasn't changed for years, the planned change never came, and people keep opening the part to understand its callers.
- Taking it out is safe when nobody outside relies on the interface. Otherwise the interface is a promise, and ending it follows rule 9.

## What to write in the design

- Write which decision is hidden, not what it is today. What it is today is what the code does now, and that belongs in the context docs. A design entry is right when it stays true after its secret changes.
- Name information hiding in the design entry. The project manager copies it to the design ticket, and that opens the coding version for the developer.

| Where | What |
| --- | --- |
| HLD | The list of likely changes. The table of parts: what each one hides, what it promises, who uses it. The walk-through, with a verdict for each change. |
| SDD | The interface of the part, one row for each operation: what the caller gives, what it gets, what is promised, and what isn't. |
| Design entry | What the part hides, what it promises, what it doesn't promise, who has to agree when a promise changes, and the likely changes. Its line "Details" says where the interface is, because the developer builds from it. |
| Your answer to a plan | The secrets that the change may touch, and the promises that it must not break. |

**Six questions for every interface**

| Question | What to write |
| --- | --- |
| What does each value mean? | The meaning in the caller's words, such as "local time at the station". |
| What can happen? | Each outcome by name, and what the caller does next. |
| In what order do results come? | The rule, and what decides a tie. For names, say which language's alphabet. |
| How long does a value stay good? | Its lifetime, such as "the page token works until the end of the day". |
| What does a failure mean? | Which failures the caller sees, and how they differ from a "no". |
| Is it safe to repeat? | What a second call does when the first answer was lost. |

- Write down what isn't promised, such as "this door was free when you asked, and only the reservation decides". It tells callers where not to look, and it tells the next developer what can change without asking.
- A part may offer more to one kind of caller, such as an admin tool. Write that wider interface down as a promise of its own.

**When a promise has to change, write first**
- The change, and the secrets that change with it.
- Each promise that it touches, and everyone who relies on it. Include links, files and reports that are already out.
- How the old and the new way work side by side, how the users move, and when the old way ends.
- What has to be live before the secret itself may change.
- Who decides.

## What to look for in a plan

For each edit, ask two questions. Whose secret does it touch? Does it change a promise?

| In the plan | Say |
| --- | --- |
| The edit stays inside the part that owns the decision | Fine. Nobody else has to agree. |
| A second part repeats a sum, a format or a rule | Ask the owning part for the result (rules 1 and 2). |
| An operation returns a position, a row, a status code or a whole table | Return what the caller needs (rule 3). |
| The caller handles a provider's keys, codes or callback addresses | Write the interface in the caller's words, and fit the provider to it (rules 3 and 5). |
| One answer covers cases that need different next steps | An outcome for each (rule 6). |
| An identifier, a link or a file name is built from internal parts | It will leave the code and become a promise. Use a value that means nothing (rule 8). |
| A format changes, and nobody lists the links, files and reports that are out | Find every outside user first (rule 8). |
| A subclass overrides or switches off part of a parent that wasn't made for it | Hold the parent instead (rule 10). |
| An interface stands in front of one class, with nothing outside behind it, no stand-in and no other team | Use the class (rule 12). |
| Two parts get a shared helper because their code looks alike | Do they change for the same reason? If not, each keeps its own copy. One helper would turn two secrets into one shared decision. |
| People outside see the change, or were told something else | The owner decides (rule 9). |

**Leave to the developer:** everything behind the interface, the size of a part in code, and how its privacy is kept. An argument about the inside of a part isn't an argument about the design.

## Watch for

- **An interface that says too little.** It doesn't hide more. Callers look at what the part does today and rely on that.
- **An interface that hides too much.** One "it didn't work" keeps the storage secret, and nobody knows what to do next.
- **A secret that was sent out.** Once it is in a message on somebody's phone, it is a promise, whether anyone meant it or not.
- **The order of a list.** People learn it and rely on it. The rule is a promise. How the part gets there is a secret.
- **A token that can be read.** Encoding isn't enough. When people can take a value apart, they will.
- **A token that is a key.** Whoever holds it can use it. What it allows, when it ends, and how its use is logged are promises.
- **A record that travels between parts.** One part owns it. Its fields are a promise to everyone who receives it.
- **A report that reads the tables.** It knows how everything is stored. Publish a view for it.
- **A part for a guess.** It costs upkeep every day, and the change that does come cuts across it.
- **A design rewritten to excuse the code.** When the design says "secret" and the code made it public, the code gets fixed.

## Example

A parcel service puts parcels into lockers. Each station has numbered doors in three sizes. The courier's app reserves a door, and the customer gets a message with a pickup code. The owner says: "In spring we get stations with more large doors. And our message provider was down twice this year."

**What will change**

| Likely change | Where it comes from | Decision that it touches | How soon |
| --- | --- | --- | --- |
| Stations with other doors | Planned by the owner | How doors are numbered and picked | Spring |
| Another message provider | It failed twice | The provider's interface and error codes | Any time |
| Who gets the last free door | The couriers argue about it | The order of waiting parcels | Likely |

**Promise or secret**
- "A pickup code opens only the door with its own parcel" is a promise. What a code contains is a secret.
- "A code works for three days" is a promise. The customer was told.
- How the doors are numbered is a secret.
- Who gets the last free door is the owner's policy, and one part carries it out.

**The parts**

| Part | Hides | Promises | Used by |
| --- | --- | --- | --- |
| Station | How doors are numbered and picked | A door for a size: reserved, no room, or try again later | Courier's app |
| Waiting list | The order of waiting parcels | Which parcel gets the next free door | Station |
| Pickup codes | What a code contains | A code opens only the door with its own parcel, for three days | Station, station screen |
| Messages | The provider and its error codes | Says whether the provider accepted the message | Courier's app |

**The walk-through**

| Change | Parts to edit | Verdict |
| --- | --- | --- |
| Stations with other doors | Station | Good |
| Another message provider | Messages | Good |
| Another rule for the last free door | Waiting list | Good |
| Codes that work for five days | Pickup codes, and the text of the message | A promise to customers changes, so the owner decides |

**One row of the station's interface**

| Operation | Caller gives | Caller gets | Promised | Not promised |
| --- | --- | --- | --- | --- |
| Reserve a door | Parcel, size | Reserved with a code, no room, or try again later | "Try again later" never means "no room". Asking again for the same parcel gives the same code. | Which door it is |

**The design entry of the pickup codes**
- Hides what a code contains.
- Promises that a code opens only the door with its own parcel, once, for three days. After that the answer is "expired".
- Doesn't promise what a code looks like.
- Whoever holds a code can use it, and each use is logged.
- The owner has to agree when a customer would notice the change.
- Likely change: stations with other doors.

**The trap**
- A plan builds the code from the station and the door: "S7-14". That is quick, and it looks harmless.
- The door number is the station's secret, and now it is on every customer's phone.
- In spring the doors get new numbers. Door 14 holds another parcel. The old code still works, and it opens somebody else's parcel. No check fails, because the door and the parcel both exist.
- So a code has to be a value that means nothing. Codes that are already out keep the old numbering until they expire, and after that the answer is "expired", never a guess.

## Done when

- Every likely change is on the list, with where it comes from and how soon.
- Every secret has one part.
- Every likely change was walked through. Where it touches several parts, the design says which promise changes.
- Every interface answers the six questions, and says what isn't promised.
- No interface uses a provider's words. None shows how something is stored, unless that layout is promised on purpose.
- Nothing that leaves the system contains a decision that may change.
- The owner has agreed to every promise that reaches the people who use the system.
- Every design entry stays true if its secret changes tomorrow.
- No part exists only for a guess.

## Then open

- `subjects/contracts_between_parts.md`: when you work out one interface in detail.
- `subjects/changing_what_exists.md`: when a promise has to change while people rely on it.
- `cache/principles/grasp.md`: when the question is which part gets which job.
- `cache/principles/which_one_fits_duplication_and_coupling.md`: when sharing code would tie two parts together.
- `cache/dependencies/hexagonal.md`: when the whole application has to be kept apart from its outside systems.
- `cache/deployment/modular_monolith.md`: when each area of the business needs a boundary that the build checks.
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md`: when somebody wants a boundary to be a network boundary.
- `cache/contracts/api_design.md`: when callers outside the team use the interface.
- `cache/data/schema_evolution.md`: when stored data or messages change while old readers still exist.
- `cache/data/data_oriented.md`: when speed depends on a data layout that several parts have to know.
- `subjects/security.md`: when the question is who may see or do something.
