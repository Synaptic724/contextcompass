# Structured analysis and design: design version

Purpose
- Say exactly what a system must do, as data that moves through processes, and find the gaps before there is code. Then judge how its programs are divided, by coupling and cohesion.

Use it when
- The work is mostly data that moves through steps, to and from many people and systems outside: integrations, imports, schedules, reports, batch jobs.
- Someone has to approve each rule on paper, or has to see where each piece of data goes, such as an auditor.
- The biggest risk is a missing input, output or rule at the edge of the system.
- An action depends on several conditions together, and nobody has listed the combinations.
- Several agents design parts of one system, and the parts have to fit together.
- The owner names data-flow diagrams (DFDs), a data dictionary or structure charts.

## Don't use it when

- **The rules belong to a thing with a long life,** such as an order that gets placed, paid, changed, sent and returned. This method spreads the order's rules over every process that touches it. Put the order in the center instead, or give it a state machine beside the DFDs.
- **The heart of the work is a search or a balance of wishes,** such as a timetable. The method can state the hard rules. It gives you nothing for the search, or for weighing one wish against another.
- **One program turns streams into streams.** Derive its shape from the data instead.
- **Nobody will read the models, or nobody will update them.** Rules that change every week make this worse.
- **The system is closed,** with one screen and no outside parties.
- **The question is about simultaneous requests, load or attacks.** The method has no answer to those. Decide them separately.

Choose by part. In one shop, the stock import, the reminders and the daily report can fit well, while the order itself doesn't.

The plain way is the context diagram and the event list, and nothing more. They take little time and find real gaps. Keep them even when you choose another method.

## Ask first

**Which structured analysis?** Ask an owner who names the method: DFDs with processes, flows and stores, or SADT? In SADT, an arrow can also be a control (a rule) or a mechanism (who or what does the work), so the drawings mean something else. This skill covers the first.

**Does it fit?**

| Ask | What the answer points to |
| --- | --- |
| Who has to approve the rules, and will they read them? | Somebody will: written rules for each process are worth it. Nobody will: stop at the plain way |
| How many people and systems outside send something, or get something? | Many: it fits. One screen: it adds little |
| Is this mostly data that passes through, or mostly things that live long and collect rules? | Passing through: it fits. Living long: put the things in the center. Both: choose by part |
| Who keeps the models current after the first release? | Nobody: the levels drift apart, and the model stops being true |

**What does the system have to do?** An owner without training can answer all of these.

| Ask | What it finds |
| --- | --- |
| What happens out there that the system has to react to? | The events |
| And what if that doesn't happen? | Events that are set off by time: an unanswered offer, a parcel that never came |
| Who really knows this, and who only passes it on? | The true source of a flow |
| Do we lay down how this person does it, or do we only take the result? | Whether the person is inside or outside |
| What does this do to what is already stored? | Rules that a later change can break |
| Who writes this down, and who ever reads it? | A store that nobody reads, a mark that nobody uses |
| How do we know which order this reply belongs to? | A flow that lacks what identifies it |
| How long, how much, and what does "in time" mean? | Values that nobody has decided |
| What should happen in this combination? | Empty columns in a decision table |

**When the config locks this method,** rules 1 to 9 hold for every part. A drawing alone isn't enough. Without the dictionary and the specifications, it is something else under the same name. Where the method fits badly, say so once, with the reason, and let the owner decide.

## What it costs

- A slower start. The model comes before the code.
- Rules about one thing end up in many processes.
- Every process that touches a store depends on the form of its data. A change of form reaches many modules.
- The levels have to be balanced after every change. These checks are mechanical, so an agent can run them each time. The approval stays with the owner.
- Drawing is cheap for an agent, and that is a trap. Hundreds of processes that nobody reads are worth nothing.
- It shows every place where sensitive data comes in, goes out and is kept. It doesn't analyze the threats.

## How it shapes the parts

**Three layers.** Make a change in the highest layer that it touches, and carry it down.

| Layer | What it holds | It changes when | Who approves |
| --- | --- | --- | --- |
| Essential model: what the system must do, as if technology were perfect | Statement of purpose, context diagram, event list, leveled DFDs, data dictionary, process specifications | The rules or the outside parties change | The owner |
| User implementation model: what the owner cares about in how it is done | What people do and what the computer does (the automation boundary), screens and formats, extra manual work, operating limits, the services that carry data | The way of working changes | The owner |
| Design | Which process runs in which program or job, structure charts, module specifications | A program is divided or deployed differently | The architect. The developer has the say on what the code can do. Tell the owner when users will notice |

The layers also tell you who has to act when something goes wrong:

- Two customers buy the last item at the same moment. The rule was already there, and the design didn't make it hold. Change the design.
- The mail service is down for a day. The way of working lacks an answer. Add the events "the service refuses" and "no answer in time", and ask the owner for the response.
- A release breaks a screen. The design was right. Fix the code, and leave the design alone.

**The edge: who is inside, and who is outside.**

| The person or service | What it is | Example |
| --- | --- | --- |
| You lay down how the work is done: the rule and the data | A process inside, whoever does it. The automation boundary decides later between a person and the computer | Deciding by a fixed rule whether a return comes too late |
| It observes or decides, and you only take the result | A terminator, which is an outside party | The warehouse says that a parcel arrived. The payment service says whether money moved |
| It only carries someone else's data | A handler. Show the true source instead. When you must know who carried it, add an optional part to the flow | An employee who types what a customer says on the phone. The mail service |

**The inside.**

- Start with one process for each event. Don't start by splitting the whole from the top. Nothing in the context diagram says how to split it, so you end up copying departments, or one box for each agent.
- Let processes that answer different events talk only through stores. Events happen at different times, so the data has to wait somewhere. A direct flow is right only inside the answer to one event.
- A store is essential when something waits between two events, or when a law asks for it, such as a log of who looked at what. A file that is there only because two programs can't run together isn't essential.
- Group processes that handle closely related data. Hide a store that only one group uses. These groups are your candidates for parts.

**The rules.** Write a rule that must always hold as a postcondition: something that is true after every success. The essential model treats every process as infinitely fast, so it can't show two requests that race. The design has to make the rule hold when they do. Choose between a database constraint, a lock and a single writer. The method doesn't choose for you, so write down your reason.

**The programs.** Decide which processes run in which program or scheduled job. The developer divides each program into modules. Two measures judge the division: coupling (how strongly modules depend on each other) and cohesion (how strongly the parts of one module belong together). Modules that follow the processing steps spread the form of the data over all of them. So when a format or an outside service is likely to change, ask for one module that hides it. The analysis works just as well with modules that are chosen this way.

## Rules

The developer has the same rules in the same words, each with its reason. Rules 1 to 7 are about the model. Rules 8 to 13 are about the program, and you check them in the plan.

1. **Fix the system's edge first, with a statement of purpose, a context diagram and an event list. The three must agree.**
2. **Keep technology out of the essential model: no process named after a person or a machine, no store that only the technology needs, no check on data that the system made itself.** Data from outside does get checked, and a store that a law asks for stays.
3. **Balance every level against the one above it. The flows in and out of a process match the flows in and out of the figure below it.** One flow above can be several below, when the dictionary defines it that way.
4. **Define every flow and every store in the data dictionary, and use every entry.**
5. **Write exactly one specification for each primitive process, which is one that isn't split further. Write none for a process that has a figure below it.**
6. **A rule that must always hold binds every process that writes any store the rule mentions.**
7. **Keep the essential model intact. Implementation decisions go beside it.** The model changes only when the rules or the outside parties change.
8. **A flow is not a call, and a process is not a module.**
9. **Draw the program as a structure chart, and judge it by coupling and cohesion before there is code.**
10. **Pass data between modules, not switches that steer the other module.** A fact about the case is data, even when the module branches on it.
11. **Share data only with the modules that need it. Pass the rest as parameters.**
12. **Give each module one function that one short sentence can name.** Two steps can stay together when the second one uses the result of the first.
13. **Keep the effect of a decision inside the module that decides and the modules below it.**

Free to choose: the symbols, the form of each specification, how deep each branch goes, the shape of the program, and the tools.

## Steps

1. **Write the statement of purpose,** one paragraph at most. It says what the system is responsible for and what it isn't. Leave details out on purpose.
2. **Draw the context diagram.** One process stands for the whole system. Around it are the outside parties and the flows. Show roles, not persons, and true sources, not handlers. Leave out handshakes such as "message received". Leave out prompts too, unless the other side can't know without one that you need something.
3. **List the events.** Name each one from the outside: "Customer sends an item back", not "Return is received". Mark it F (data arrives), T (a point in time comes) or C (a signal without data).
   - Not every flow is an event. An answer that the system asks for and gets at once isn't one. A result that comes days later is.
   - One event can come in by two routes, with different data. A reply by text message has a phone number and no order number. Say how it finds its order.
   - When not every case carries the same data, check whether several events are packed into one. It stays one event when the same thing happened out there.
   - Ask of every event what happens if it doesn't come.
4. **Hold the two against each other.** Every input is needed to notice an event or to answer one. Every output answers an event. Every event that isn't a point in time has an input. Every event has an effect: an output, stored data or a changed state.
5. **Give each event one process,** named for the response with a verb and an object: "Decide return". List its inputs, its outputs, the stores it reads and the stores it writes. A table is easier to read than a drawing here.
   - Split the answer to one event into several processes only when all of them use the same incoming flow, and none needs what another one produces.
   - Let several events share one process only when the answer, the inputs and the outputs are all the same.
6. **Check the stores.** Something writes each one, and something reads it. When a reader is missing, ask before you delete anything. It can be missing from the drawing and not from the business. Then take each rule that must always hold, and list every process that writes a store it mentions. For each of them, ask the owner: refuse the change, or make it and tell the people affected?
7. **Build the levels.** The context diagram is on top. Figure 0 shows the main processes. Figure 1 shows the inside of process 1, with 1.1 and 1.2. Group upward by related data and by stores that can be hidden. Split a process downward when its specification doesn't fit on a page. Aim at about half a dozen processes in a figure, but never group just to reach a number.
8. **Write the dictionary,** starting with the flows at the edge. Those have to be settled with others, and that takes time. Use a fixed notation: `=` is made of, `+` and, `( )` optional, `{ }` zero or more, `1{item}10` with limits, `[a | b]` one of these, `* *` a comment with meaning, unit and range, `@` the key of a store. Give data that has been checked another name than data that hasn't.
9. **Write one specification for each primitive process,** half a page to one page. Pick the form that suits the rule:

   | Form | Use it when | Limits |
   | --- | --- | --- |
   | Structured English | The rule is steps, decisions and repetition | At most three levels deep. With more than two levels of IF, use a decision table |
   | Pre- and postconditions | What must be true matters, and several ways would do | Hard to follow when the output depends on the input in a complicated way. Watch how the owner reacts |
   | Decision table | The action depends on several conditions together | Every combination matches exactly one rule. Multiply the number of values of the conditions to get the number of combinations |

   Use only words from the dictionary, or words that you define in that specification. In conditions, write the normal cases first, then the errors. When several refusals can apply, say which one comes first.
10. **Balance everything.**
    - List the flows that cross the edge of a figure. They must match the flows of the process above it. One flow above can be several below, if the dictionary says so.
    - A store that is drawn on the upper figure is outside the lower one, so its flows count. A store that only the lower figure uses is inside, and its flows don't count.
    - Check each specification against the figure too. Balancing compares the edge of a figure, not each process in it.
    - Nothing drawn is undefined, and nothing defined is unused.
    - When several agents draw, whoever owns the upper figure checks each lower one against it.
11. **Take it to the owner.** Walk through the rules and the decision tables. Don't call it structured English. Call it a precise description of their own rules. Open values are theirs to decide.
12. **Add the user implementation model beside it.** Set the automation boundary. Now show each service that carries data as an outside party, and ask what happens when it refuses, and when it doesn't answer in time.
13. **Decide what runs where, and how each rule holds** when requests arrive together.

How far to go before the first piece depends on `required_before_code`. The edge always comes first. After that, branches can have different depths. Building can start while other specifications are still open, unless the setting asks for the whole design.

## What to write in the design

| Where | What |
| --- | --- |
| HLD | Statement of purpose, context diagram, event list and Figure 0. The user implementation model, apart from them. What runs where. How each rule holds when requests arrive together, and why this way |
| SDD, or the HLD when there is none | The figure of the part. Its processes with their stores. Its dictionary entries and its process specifications. Its open questions, each with the person who has to answer |
| Design entry | The method's name. The numbers of its process specifications, and where they and the dictionary are, because the developer works from this entry. The flows in and out, by their dictionary names. What must stay true: "No return is refunded twice." Which processes are bound by it |
| Design ticket | The numbers of the process specifications that the piece carries out, and the entries that it touches. Ask for a structure chart in the plan |

Write an undecided value into the dictionary as it is: `return-deadline = * days after approval; open, the owner decides *`.

## What to look for in a plan

- The chart shows which module calls which, and what goes in and out of each call. It shows no order, no loops and no conditions.
- It isn't the DFD with every process turned into a module and every arrow into a call.
- Work that two processes share is one module, not two copies.
- The shape fits the work. One main flow of data gives a branch that gets, a middle that computes and a branch that puts. Several kinds of requests give one dispatcher with a handler for each kind.
- The middle reads no store and sends nothing.
- No switch picks the branch inside the called module. A fact about the case may (rule 10).
- One module writes each store that carries a rule. The plan says how the rule holds when two requests arrive together.
- One module knows each outside service.
- The purpose of each module fits in one sentence. When that sentence has "and", "then" or "all data" in it, ask why the module isn't two.
- A refusal comes back as data with its reason. No flag gets set deep down for a module far above to read.
- A module calls about half a dozen others at most. A dispatcher that makes one simple choice may call more.
- Every column of a decision table has a test, and so does every postcondition.
- When the plan needs a flow or a word that the model lacks, the model has a gap. Fix the model.

## Watch for

- **Modeling today's system in detail.** Most of it gets thrown away. One rough sketch is enough, to see where the trouble starts today.
- **A Figure 0 that copies the organization:** "Sales", "Warehouse", "Management".
- **Technology in the essential model:** a store "nightly import file", a process "Validate the order again", an arrow named after a protocol.
- **A drawing that balances and is wrong.** Balancing proves that the levels agree. It doesn't prove that the edge, the fields or the rules are right. Only people can check those.
- **A flow to an outside party that shows up only on a lower figure.** That is a change to the edge that nobody approved. With sensitive data it is the first thing to stop.
- **A process that only takes in, or only gives out.** Look for the missing half before you delete anything.
- **A rule checked in one place.** The order is checked against the stock. Later a stock correction leaves the order without stock, and nobody is told.
- **A value that you made up.** What "in time" means and how high a deposit is belongs to the owner.
- **A DFD read as a flowchart.** It shows which data each process needs. It says nothing about order, conditions or who calls whom.

## Example

A shop wants to handle returns.

| Event | Type | The system learns of it through | Response |
| --- | --- | --- | --- |
| 1. Customer asks to return an item | F | `return-request` | Approve it, or refuse it with a reason |
| 2. Returned parcel arrives | F | `arrival-notice`, from the warehouse | Record it, and ask for the refund |
| 3. Approved return hasn't come in time | T | Time | Remind the customer |
| 4. Payment service reports a refund | F | `refund-result` | Record it, and tell the customer |
| 5. Refund has had no result for too long | T | Time | Tell the shop's manager |

The answer to event 1. `[ ]` is an outside party, `( )` a process, and `= =` a store:

```text
[Customer] --return-request--> (1 Decide return) --return-reply--> [Customer]
=ORDERS= --order--> (1)        (1) --return--> =RETURNS=
=RETURNS= --open-return--> (1)
```

What the questions brought up:

- Events 3 and 5 came from "and what if that doesn't happen?". Nobody has decided what "in time" is. The dictionary says that it is open.
- An employee types the request when a customer phones. The customer is still the source. The flow gets an optional part, `(entered-by)`.
- The payment service decides whether money moved, so it is an outside party. A refund settles days later, so its result is an event of its own. The mail service only carries reminders. It stays out of the essential model, and shows up beside it with the event "mail service refuses a message".
- "A refund is never higher than the price paid" mentions ORDERS and RETURNS. It binds every process that writes either of them. That includes the one that lowers a price afterward.
- The decision depends on three things: faulty, in time, opened. That makes 2 x 2 x 2 = 8 combinations. Nobody had an answer for "faulty, but too late".

| Rule | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Faulty | yes | no | no | no |
| In time | - | yes | yes | no |
| Opened | - | no | yes | - |
| **Action** | Refund in full | Refund in full | Refund minus the opening fee | Refuse |

The dash means that the value doesn't matter. Rule 1 covers four combinations, rules 2 and 3 one each, and rule 4 two. That is all eight, each exactly once.

The specification of process 1 ends with what must be true afterward. It leaves the way to the design:

```text
Approved:  RETURNS holds one new return for the item. No item has two open returns.
Refused:   RETURNS is unchanged. return-reply names the first reason that applies,
           in this order: order not known, return already open, too late.
```

The order itself has a long life and many rules. It gets a state machine. This method keeps the returns, the reminders and the daily report.

## Done when

- The purpose, the context diagram and the event list agree.
- Every event has been asked "and what if that doesn't happen?".
- Every level balances. Every flow and store is defined, and every entry is used.
- Every primitive process has one specification, in the dictionary's words.
- Every combination in a decision table has exactly one rule.
- Every rule that must always hold names all the processes that it binds. The design says how it holds when requests arrive together.
- Open values are written down as open, with the person who decides.
- The owner has approved the essential model and the user implementation model.

## Then open

- `cache/data/which_one_fits_designing_around_data.md` when the hard part may be what the facts mean, how one file is read, or how long a read takes. It doesn't compare this method.
- `cache/describing/state_machines.md` for a thing with a long life.
- `cache/domain/object_oriented.md` when the rules about one thing scatter over many processes.
- `cache/data/data_modeling.md` for what the stores hold. Work on it beside the DFDs. Each one shows what is missing in the other.
- `cache/data/data_centered.md` for a single program that is shaped by its streams.
- `cache/principles/information_hiding.md` when a format or an outside service is likely to change.
- `cache/people/use_case_driven.md` when the owner thinks in goals of users. It covers much of the same ground as the event list, from another side.
- `subjects/rules_that_must_never_break.md` when you decide how a rule holds for simultaneous requests.
- `cache/risk/threat_modelling.md` when sensitive data crosses the edge.
