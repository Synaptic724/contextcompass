# Responsibility-driven design: design version

Purpose
- Give every decision one owner that has the facts, and choose on purpose where control sits, before anyone decides which data is stored.

Use it when
- The same rule is reached from several places, such as a website, a counter, a reply to a message and a nightly job.
- Several parts have to work together to keep one promise.
- One "manager" makes every decision, and nearly every change touches it.
- Rules, channels or kinds of things are expected to change.
- Someone has to be able to show where each rule lives, and where data is checked and logged.
- The owner asks for responsibility-driven design (RDD) or CRC cards by name.

## Don't use it when
- The work is mostly forms over data, reports or a pipeline, with few rules. Simple records with create, read, update and delete are the right size.
- Each rule is used in one place only.
- The tool is small and stable. One screen with two rules reads better as one object, from top to bottom.
- The hard problem is scale, distribution or the amount of data. This method says little about those. Let other decisions lead, and use it inside a part.
- The language and the style of the project aren't object-oriented.
- Only one area has rich rules. Use it there, and keep simple records for the screens that edit details.
- If the settings lock this method and one of these signs fits, say so once, with the reason. The owner decides.

## Ask first

| Ask | What the answer decides |
| --- | --- |
| From how many places can someone reach this rule? | One: keep it simple. Several: one owner that all of them ask |
| What starts work here? People, answers from outside, something that becomes free, the clock? | The control centers, and who receives each event |
| Which rules do you want to find and change in one place? | Where one controller is the better style |
| Which rules change on their own schedule, such as the refund period? | Which rules get their own owner |
| What went wrong before, and what do you fear most? | The cases for the walk-throughs |
| The outside service doesn't answer. What should happen, and who gets told? | What people get instead. That is the owner's decision. Rule 11 says where the failure is handled |
| Who may ask for this, and for whom? | Where the edges are, and what they check |
| What has to be logged, and what counts as one access? | What the part that owns the data writes in the log, and how often |
| Who can answer when a walk-through raises a question about the rules? | With nobody, the question stays open. Don't turn it into a guess |

## What it costs
- **The plain way at its best.** Simple records can call one shared function for each rule, inside a transaction with a constraint that rejects a clash. That stops a double sale just as surely as this method does.
- **What is left in favor of this method.** Three things. They count only when a rule has several paths, or when rules and channels are expected to change:
  - A shared function reads the fields of other records. When their storage changes, every function that reads them changes too.
  - A layer that holds every rule is a central controller. It grows with every rule.
  - Nothing makes a procedure ask the shared function, so rules get copied under pressure.
- **More objects, and smaller ones.** To see the whole, a reader has to follow the requests from one to the next.
- **Time before the first code,** and someone who knows the rules. For a small system that is a few sessions, not weeks.
- **Judgment.** There is often more than one good owner.
- **An informal result.** A design can look complete on cards and still be wrong in code.
- **Silence about storage, competing requests, distribution and speed.** You have to add those decisions yourself.

## How it shapes the parts
- A responsibility is something that an object has to know, do or decide for others.
- An object is anything that takes part and has a purpose. It can end up as a class, a module or a whole part of the system. Keep that open while you design.

**The kinds of objects.** A role stereotype is a kind of object, simplified on purpose. Its question finds the responsibilities.

| Kind | What it does | The question to ask |
| --- | --- | --- |
| **Information holder** | Knows something, and answers from it | What do others want to ask it, and what must it know to answer? |
| **Structurer** | Keeps the relations between things | Which relations does it keep, and which questions about them does it answer? |
| **Service provider** | Does work on request | Which requests does it handle? |
| **Coordinator** | Reacts to an event, and hands the work out | Which shared work does it see through? |
| **Controller** | Decides, and closely directs others | Which events does it receive, and whose work does it direct? |
| **Interfacer** | Translates between people, outside systems and the inside | What does it translate, and between which levels? |

- A coordinator and a controller differ in where the decision is. Both receive "cancel this order". The controller looks at the order's state and sets it. The coordinator asks the order.
- In GRASP, a Controller is the first object behind the screen that receives an operation. Here that is usually a coordinator. Say which one you mean.
- An object that decides about its own state is still an information holder, a smart one. It becomes a controller when it decides about the work of others.
- Most objects mix two kinds. Name the main one, and check it again as the design grows.
- The kinds are no template: a small feature may need two objects. They are no ranking. And "controller" gives nobody the right to decide for the business.
- In a layered design, coordinators and controllers usually sit in the application layer. Holders, structurers and services sit in the business layer. Interfacers sit at the outside. That is common, not a rule.

**The control styles.** A control center is the place where one task is received and directed. Each one gets a style.

| Style | Fits when | The price |
| --- | --- | --- |
| **Centralized:** one controller decides | The policy is small and stable, and the owner wants it in one place. Or there are two rules and one screen | The controller comes to depend on what the others store. Changes ripple through it |
| **Delegated:** a coordinator hands each decision to the object that has the facts | The same rules are reached from several channels, and rules or channels change | More objects, and more reading before you see the whole |
| **Dispersed:** each step in a chain does a little | Data flows one way through simple steps, such as a nightly import | In ordinary cooperation it leaves objects that only pass a request on, along long, fixed chains |

- No style is better in itself. All three can give the same results. They differ in where the next change lands.
- One system can use all three. Similar tasks get the same style.

**The edges.** A trust region is an area where requests are trusted. Draw an edge where something comes in from people, from another system, or from code that someone else designed.
- The objects at the edge check who is asking, and whether the request is readable, known and on time. The objects inside don't check that again.
- A precondition is something that has to be true before a request, such as "this item exists". Say which edge makes it true.
- Trust ends the repeated checks of form. It doesn't end the business rules. Two perfect requests can still want the last lamp.
- Where access has to be logged, the part that owns the data writes the log, once for each request. The edge passes in the person and the reason.

## Rules
- These thirteen rules have the same words in the developer's version, so that you can argue about the same sentence. Under each one is the condition.

1. **Each decision has one owner.** Everyone else asks that owner and acts on the answer. Nobody repeats the check.
   - Holds for every rule that more than one place can reach.
2. **A decision goes to the object that has the facts.** When the facts belong to several objects, the one that relates them holds the step, and asks each owner while it holds it.
   - The second half holds when the facts have to be right together. No owner gives up its decision. If a rule needs facts that the object can't have, such as a limit for the whole shop, it needs another owner.
3. **Only an object changes its own state,** through an operation that first checks whether its life allows the change. Nobody sets another object's state.
   - Holds in a delegated design, for everything that has states. A centralized controller sets the state of simple records, and that is part of its price.
4. **A shared limit is checked and saved in one step.** Every writer goes through that step, and it reads the facts after the step has begun.
   - Holds when two requests can want the same thing. The method says who decides. It doesn't say how the step stays whole. A lock is enough for one running program. With several copies, the database has to do it. Write down which one you need.
5. **A coordinator asks, passes on and reports.** It holds no business rule.
   - Holds where you chose the delegated style. In a centralized center, the controller holds the rules, on purpose and in writing.
6. **Each control center has one chosen style,** with its reason, and similar tasks work alike.
   - Always holds. Different centers may have different styles.
7. **The edge checks form and identity once, and the inside trusts it.** A business rule is not a form check, and it stays with its owner.
   - Holds inside one trust region. Code that someone else designed is outside.
8. **Every precondition is checked at a named edge, or the object that owns the decision refuses it.** Nothing falls in between.
   - Always holds. Check it again for every new channel, because a new channel is a new edge.
9. **A client relies on what a role promises,** never on the data inside the object that plays it.
   - A role is a set of responsibilities that different objects can play, such as "deliver one notice". Give it a name when several objects play it, or when the promise needs one.
10. **An interfacer translates, and holds no business rule.** It reports a failure in the words of its role.
    - Holds for screens, message gateways, imports and links to other systems.
11. **A failure is handled as close to it as possible:** where the outside is touched, then by whoever asked, and only last by whoever directs the work.
    - The place is a design decision. What people get instead is the owner's decision.
12. **A rule that changes on its own schedule gets its own owner.**
    - If it never changes alone, leave it with the facts that it uses.
13. **Nothing is built for a case that nobody has yet.**
    - Holds for objects, roles and options. Note the later case, and what would open the decision again.

## Steps
1. **Write the designer's story.** One or two quick paragraphs: what the system is for, what it resembles, what makes it a success and what is hard. Add what you know, and what you still have to find out. Pull out the few themes where the work is.
2. **Collect candidates,** which are possible objects, for each theme. Look from six sides:
   - the work that is done
   - the things that it is connected to
   - the information that flows
   - the decisions and the coordination
   - the groups and structures
   - the real things in the world
3. **Write down questions, too.** "Who decides whether one is left?" is a responsibility that looks for an owner.
4. **Keep a candidate only when** you can name it, say its purpose in one sentence, and give it a kind and one or two responsibilities. A case has to need it. Things that differ in the world but behave alike are one candidate with different facts. When you can't choose between two, keep both for now, with a question mark.
5. **List the responsibilities before you give them away.** Look at the use cases, and even more at what they leave out: control, errors, timing and display. Look at what happens to each thing during its life. Take a goal, and ask "what if, then, and how?" State each one with a strong verb: "reserve an item, refusing more than there are", not "manage stock".
6. **Give each responsibility an owner.** Keep behavior with the information that it uses. When two owners look equally good, choose one for now, and walk three different paths through it. Keep the choice if no other object has to learn the rule.
7. **Find the control centers.** List everything that starts work: people, answers from outside, something that becomes free, and the clock. Group the list by task. Name who receives each event. Choose a style for each group, with the reason.
8. **Walk the cases through:** the good one, the failures that you know, and the edge cases.
9. **Clean up crowded cards.** First say the responsibilities shorter and stronger. Split the object only if it is still too much. A responsibility that doesn't fit the purpose sentence belongs to someone else.
10. **Draw the edges.** Say who stands at each one, and which edge checks which precondition.
11. **Write the contracts** for the few requests that matter most. For each of them, list the likely failures, and who recovers.
12. **Take the open questions to the owner.** Then write the design down, with the walk-throughs beside it.

**How to walk a case through**
- A CRC card (candidate, responsibilities, collaborators) holds an object's name, its purpose, what it is responsible for, and whom it asks. Start with the few core cards. Bring in another one only when the case needs it.
- Treat what people do as events. Say "the customer asks to cancel", not "the customer clicks a button". Ask who receives the event, and what happens then.
- Play one card at a time. Use only what is on it, and what the object was told. When it has to know more, write "I need to ask", and note a gap.
- Stay on one level. Don't go down into tables and screens.
- Write down each step: who speaks, what happens, the gap and the fix. A fix adds a collaborator, adds a responsibility, or brings in a new object.
- Ask: is the order right, does each object really know enough, and what about the edge cases?
- Stop when the small set of objects does its job.
- A walk-through shows where a decision belongs. It can't show that the code keeps the decision and the record together. Ask for a test of that.

**When the code has no design yet**
1. Take each large class. Write what each of its methods is responsible for, as knowing, doing or deciding.
2. Name the kind that each line implies. Several kinds in one class show which objects are hidden in it.
3. Find where each rule is decided. A condition that turns up in a page, a handler and a job has three owners now.
4. Check your summary against what the code really does. Then ask the owner which of the rules were meant.

**When the design changes later**
1. Walk the new cases through the cards that you have. That shows which responsibilities are missing, which cards change, which contracts are at stake, and which cards stay as they are. That list is most of what you have to write down.
2. Give the new responsibilities an owner by the same rules. The coordinator receives the request, and that is no reason to give it the rule.
3. Write down what you start from, the new and the changed cards, the contracts, the styles, the edges and who recovers. Then write what stays the same, the checks, and the open questions.

**When a new kind of thing arrives**

| Choice | Take it when |
| --- | --- |
| Add facts to the object that is there | Everyone who uses it can still treat every kind the same way |
| Add a second object in the same role | It has to do something itself, not only know another fact |
| Make a subclass | It adds something, and keeps every promise that it inherits |

- A gift card needs no shelf. If the stock was promised a shelf for every item, a subclass that answers "no shelf" breaks that promise. Change the promise openly instead: "a shelf, when the item needs one".

## What to write in the design
- **The objects,** each with its kind and its purpose in one sentence. In a design entry, write what the part knows, does and decides, and what it doesn't decide. Leave out the classes. The rest goes into the SDD, or the HLD when there is none. The entry's line "Details" says where, because the developer builds from the contracts and the walk-throughs.
- **The responsibilities and their owners,** with the reason for each choice.
- **The control centers:** what starts each one, who receives it, the style, and why.
- **The edges:** who checks what, and which edge makes each precondition true.
- **The contracts** of the requests that matter, in this form:

| | What it must do | What it can rely on |
| --- | --- | --- |
| **Client** | Make every precondition true before it asks | What is true after yes, and after each named refusal |
| **Server** | Keep the promise after yes. After no, leave everything as it was | What an edge has checked, so that it doesn't check it again |

- **The failures:** what fails, who notices, who recovers, and what they do. Mark every recovery that the owner hasn't agreed to.
- **The walk-throughs,** with their gaps and fixes. Cards alone don't carry the design. A reader who wasn't there can't see why the stock alone decides. After a long conversation, that reader is you.
- **The decisions,** each with the option that you turned down and what would open it again.
- **The open questions,** each with the person who can answer it.

## What to look for in a plan
- **A rule in a second place.** Look for this first. A new channel, such as a chat assistant, copies a rule into its own code. It should ask the rule's owner.
- **Checks everywhere.** A plan that adds the same check to every method hasn't found the edge. A plan that drops a business rule as "already checked" has mistaken it for a form check.
- **A coordinator that starts to decide.** The first `if` about the business in a coordinator changes the control style. That is your decision.
- **A question that lets someone else decide.** A new "give me your state" request means that the decision has moved out of its owner.
- **An answer that is used too late.** "May you?" is asked before the step, and the change comes after it.
- **A step without a mechanism.** The plan has to say what keeps "decide and record" together, and for how many running copies that works.
- **A precondition that nobody checks.** Ask which edge makes it true for this channel.
- **A failure without an owner.** Look for "retry until it works", and for failures that nobody reports.
- **Objects that only pass a request on,** and roles with one player and no second one in sight.
- **Weak verbs.** "Manage", "process" and "handle" hide a responsibility that nobody has stated.
- **No list of what stays untouched.** A small change names what it leaves alone. If it reaches into a second part, ask why.
- When the developer offers another owner, walk the same case with both. Take the one where fewer objects have to know the rule.

## Watch for

| Mistake | How it shows in a design |
| --- | --- |
| Data first, behavior later | Objects are described by their fields. None has a purpose sentence |
| The overgrown controller | One card holds most of the decisions |
| Control all over the place | No style was written down. Responsibilities turn up on cards where nobody expects them |
| Two owners | Two cards both "check" the same thing |
| Passing the buck | A card whose only responsibility is "forward to" |
| The template | One object of each kind for every feature |
| Imagined needs | An object that no current case uses |
| Rules in the screen | A screen or a gateway with a responsibility that decides |
| Cards without the conversation | A list of objects, and no cases beside it |

- **The forgotten starter.** The clock starts work as surely as a customer does. A due reminder and a nightly import need an object that receives them. The clock itself decides nothing.
- **Names that hide.** "Manager" says nothing about what it does. "Order record" suggests stored facts, and "order" can decide something.

## Example
- A shop sells on its website and at the counter. A customer can order an item, get a message when it is ready, and answer X to cancel.

| Step | Who speaks | What it can say from its own card | The gap, and the fix |
| --- | --- | --- | --- |
| 1 | Text gateway | "I have an X and a phone number. Which order?" | Nobody remembers what was sent. A notice now knows its order and its number, and the gateway asks it |
| 2 | Order desk | "I don't decide that. I ask" | None |
| 3 | Order | "I'm ready, and nobody has picked me up. Yes" | None |
| 4 | Stock | "Then the lamp is free again" | None |
| 5 | Order desk | "Who tells the people who wait for a lamp?" | Nobody reacts. The order desk now tells the waiting list |
| 6 | Text gateway, with two orders under one number | "Which of the two?" | A question for the shop owner. It goes on the open list |

- The text gateway knows nothing about when an order can be canceled. The website and the counter meet the same rule, because they go through the same desk.
- Steps 3 and 4 need two owners. The stock relates the orders to the items, so it holds the step, and asks the order while it holds it.
- The failing case: the website and the counter sell the last lamp at the same moment. In the first sketch, each screen asked "is one left?", and then saved. Both heard yes. Each screen had half of the decision, and nobody had the whole. Now the stock decides and records in one step, and both screens ask it.
- The contract for "reserve an item": the client brings an item that an edge has checked. After yes, an order holds the item, and no more orders hold it than there are items. After "none left", the stock is exactly as it was.

| Control center | Style | Why |
| --- | --- | --- |
| Ordering and canceling | Delegated. The order desk receives every request | The same rules are reached from the website, the counter and the text replies |
| Sending notices | Centralized in the notice sender. The clock starts it | A small, stable policy that the shop owner wants in one place |
| The supplier's price list at night | Dispersed. Read, check that it is complete, translate, replace | Simple steps, and the data flows one way |

## Done when
- Every object has a purpose in one sentence, and every responsibility fits it.
- Every decision has one owner, and that owner has the facts or asks for them inside its step.
- Every event has a receiver, the clock's events included, and every control center has a style with a reason.
- The good case, the known failures and the edge cases were walked, and each gap is closed or on the open list.
- Every precondition has its edge, or the object that owns the decision refuses it.
- Every likely failure has someone who recovers, and the owner has agreed to the recovery.
- The walk-throughs and the reasons are written down beside the objects.

## Then open
- `cache/construction/which_one_fits_tests_and_object_responsibilities.md` when you still choose between this method and one plain operation.
- `cache/domain/which_one_fits_modelling_a_crud_application.md` when simple records may be enough.
- `cache/domain/object_oriented.md` when identity, states and late answers are the hard part.
- `cache/domain/domain_driven.md` when the same word means different things in different parts.
- `cache/principles/grasp.md` when two owners still look equally good.
- `cache/people/use_case_driven.md` when the cases still have to be found.
- `subjects/contracts_between_parts.md` for the promises between parts.
- `subjects/what_happens_when_it_fails.md` for the failures and who recovers.
- `subjects/security.md` for an edge that faces the outside.
- `cache/dependencies/hexagonal.md` when many outside systems meet the same core.
