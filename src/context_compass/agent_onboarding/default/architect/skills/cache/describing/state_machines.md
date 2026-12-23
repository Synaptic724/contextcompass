# State machines: design version

Purpose
- Decide what may happen to a long-lived thing in every situation, so that no rule is left to whoever writes the code.

Use it when
- The answer to the same request depends on what has already happened to the thing, such as an order, a loan or a claim.
- It lives for days or longer, and requests reach it from several places.
- Time changes what's allowed, or something has to happen when time runs out.
- Its record holds yes-or-no facts that can't all be true together, such as canceled and delivered.
- A forbidden step would cost money, or spoil a record that people rely on.
- A change adds a state, an event or a timer to something that already has a lifecycle.
- You're recovering a design, and a status field is tested all over the code.

## Don't use it when

- It's a two-way switch, such as email or text messages. That's a field.
- It's a short procedure inside one request. That's a function. The thing that it creates may have a lifecycle.
- Every change is allowed whenever it comes, as with an address. That's a plain record.
- It runs its steps in order and waits for nothing, such as a nightly import. A small status for monitoring is enough.

If several of the signs under "Use it when" hold, write the table. If none does, plain fields and conditions are enough.

## Ask first

**Ask the owner, with real cases instead of terms:**

1. "When does this begin for you, and when is it over?" The answer gives the subject, which is the one kind of thing that the machine describes, and its limits.
2. "What can happen to it, and who or what does it?" Ask about timers, messages from other systems and late answers too.
3. "It's already canceled, and the customer taps cancel again. What do they see? And what if the courier scans it now?" Go on like this until every case has an answer.
4. "Who may do this, and until when? If they pressed the button in time and we got it two seconds late, does it count?"
5. "These two things happen in the same second. What should come out if this one is first? And if the other one is?"
6. "When it says 'delivered', what do we know for sure?"
7. "The rule changes on Monday. What about the ones that are already under way?"

**Then decide two things yourself:**

**A flat table or a statechart?** A statechart adds groups, regions and history to a flat table. Start flat. Add a feature only when you see its symptom:

| What you see in the flat table | What removes it |
| --- | --- |
| Several rows repeat the same transitions | A group (composite state). The shared transitions are written once, on the group |
| The number of rows is one concern times another | Regions: independent parts of the state that are active together |
| Something has to happen however a set of states is entered or left | Entry and exit actions on a group |
| After an interruption, work has to go on at the inner step where it stopped | History: the group remembers where it was |

**Written down, or run by an engine?** Usually the code follows the table, and tests compare the two. An engine runs the model itself, so the two can't drift apart. In return, the project depends on that engine's rules and has to learn them. It earns that when the machine has groups, regions or history and changes often.

## What it costs

| | Flags and conditions | Flat table | Statechart |
| --- | --- | --- | --- |
| First version | Fastest | Slower by the time it takes to decide the rules | Slower again, unless the problem needs its features |
| Changing a rule | Find every function that it touches | Change a cell or a row. A new event needs an outcome in every state | Shared rules are written once. The kind of transition is easy to get wrong |
| Testing | Guess the combinations | One test for each cell | Flatten it first. Regions and history need cases of their own |
| Who can read it | Nobody sees all the rules in one place | Anyone, the owner too | Someone who knows entry, exit, priority and history |
| Impossible situations | Any code can write one | Can't be written | Can't be written |

A table that nobody updates misleads people. And no machine can keep a rule that spans many things. See rule 8.

## How it shapes the parts

- **One part owns the subject.** Every channel goes through it: the website, the phone desk, a link in a message. Otherwise each channel grows rules of its own. Two things break this: an interface that lets callers set the status field, and a second system that writes the same table.
- **A concern that moves on its own, but starts and ends with the subject, is a region.** The notice to the customer is one: it can be waiting, sent or failed while the parcel waits.
- **A concern that can outlive the subject is a machine of its own.** A refund can still be running after its order was canceled.
- **Two machines talk through named events.** Each event needs an outcome in every state of the machine that receives it. What one machine gave for free now depends on messages, and a message can be late. Name the gap that's left, and let the owner accept it.
- **When different parts own the regions,** each part keeps a machine of its own, and the events between them become the boundary.
- **One event can reach many subjects.** When a whole locker breaks, don't invent a state for each mix of its parcels. Send one event to every parcel, and let each parcel's table answer.

## Rules

The words: the subject is the one kind of thing that the machine describes. An event is something that happens to it. A transition is what an event does in a state. A guard is a condition that has to be true for a transition. Entry and exit actions are work that's done whenever a state is entered or left. A terminal state is an end that nothing leads out of.

1. **Only transitions change the state.** That includes admin screens, scripts and imports. If someone has to put a thing back by hand, design that as a transition, with its own guard.
2. **Every pair of a state and an event is decided: a change, a repeat or a refusal.** A change moves the state or the data, and saves one event record. A repeat asks for what is already true: nothing changes, and nobody sees an error. A refusal changes nothing and says why. Timers and messages from other systems are events too. Nobody waits for their answer, so their refusals go to a log.
3. **Every state has a written meaning, including what it doesn't mean.** "Sent" can mean that the provider took the message. It doesn't mean that the message arrived.
4. **Guards only read, and for one event in one state at most one of them is true.** Every guard is a policy, so the owner decides it. When you add a second transition for the same event, narrow the old guard as well, or both will be true.
5. **A terminal state stays terminal until the design changes.** It still answers, so that a late request hears "this was already canceled". Reopening is a new business decision, and usually a new thing with a record of its own.
6. **The events of one subject are processed one at a time, each to its end.** Say in the design what keeps them in order when requests arrive together. It's often a write that fails if the subject has changed since it was read.
7. **Both orders of two competing events have an outcome that the owner accepts.** You can't choose which one comes first. You can choose guards that give a right answer either way.
8. **A rule that spans many subjects is enforced across them. A guard may only check it early.** Two guards can both say yes at the same moment. Name the constraint or the lock that decides, and the states that count.
9. **Entry and exit actions run on transitions, never on loading.** Creating many things at once isn't loading. Each one enters through the same first transition, with the same guard, as one that's made alone.
10. **An unknown outcome is a state of its own. Asking settles it, not guessing.** You need one wherever another system does the work and its answer can get lost. From there, ask that system what it knows: it was done, it failed, or it never arrived and you send it again.
11. **The order of events, the clock and the fate of a late event are written down.** A diagram shows none of them, and tools differ. UML leaves open which waiting event goes next. SCXML first finishes everything that the last event set off.
12. **The table and the code say the same, and a check shows it.** Another check has to find writes that go around the machine, because the table can't show those.

These three apply only to a statechart:

13. **A change that has to start a group over leaves the group and enters it again.** Say which kind of transition it is. An external one leaves the group, so the old timer stops, a new one starts, and the group begins in its default state. A local one stays in the group, so the group's timer keeps the old time. An internal one leaves nothing, so an old confirmation survives too.
14. **Each region has its own table and its own data.** An event that isn't one of a region's own leaves that region where it is. Decide shared transitions once, on the group. The states outside the regions need an outcome for every event. If two regions use the same event, decide the combined outcome too.
15. **History restores a position, not its validity.** Shallow history returns to the outer step and starts that step from its default. Deep history returns to the exact inner position. Name a default for the first visit, check the facts again on the way in, and clear the history when the activity starts over.

How the pieces of a statechart work together:
- A guard in one region may test the state of another, such as "the notice failed, and the parcel is still waiting". Work such a combination out each time that you need it, and don't store it.
- An action can raise an event that moves another region.
- A group can move on when every region in it has finished.
- An entry action can't change the state by itself. If a check on the way in fails, let it raise an event that names the reason, such as `item_gone`, and give the state a transition for that event.
- One step on the way in or out is an entry or exit action. Work that lasts as long as the state, such as asking another system again and again, belongs to the state itself. Then leaving the state stops it.

## Steps

**Design one**

1. **Choose the subjects.** A thing gets its own machine when it lives long, starts and ends on its own, and answers the same event differently depending on its past.
2. **Write its limits in one sentence:** whose life this is, from when to when, and what's left out.
3. **List every event,** with who or what sends it and the data that it carries.
4. **Find the states by what can happen next.** Two histories belong in the same state when every later event gets the same answer. So "moved to a new date" is often no state, because a moved thing answers just like a new one. For each fact, decide where it goes:
   - It changes which events are allowed, or what they do: consider a state.
   - It only changes values: keep it as data.
   - Only time changes the answer: choose between a guard and a timer. A guard that reads the clock is smaller, but a report has to work out what's late. A timer that moves the state makes "late" visible, but it has to be stopped on every way out.
   - Some facts can go either way, such as "confirmed". As a state, nobody can forget to clear it when the thing starts over. As a field, every such change has to clear it. Write down which one you chose.
5. **Fill in every cell.** An empty cell is a rule that nobody has decided. Take it to the owner. An agent that fills it in by guessing makes a business decision without the right to.
6. **List the guards:** the rule, who decided it, and what someone sees when it's false.
7. **List the rules across subjects:** the states that count, what enforces each rule, and where a guard checks it early.
8. **Pair up the events that can cross, and decide both orders.** Look for a reply and a change of the thing that it replies to, a timer and the event that should have stopped it, and a request close to its deadline.
9. **Write down what the diagram doesn't show.** See the questions in "What to write in the design".
10. **Check the table.** Every cell is decided, every state can be reached, and nothing leads out of a terminal state. The table doesn't make anything end. If every subject has to end some day, name the person or the timer that sees to it.
11. **Write examples that the owner can read:** a state, an event, the outcome. Then draw the diagram from the table, never the other way round. A diagram usually leaves out the repeats and refusals.

**Change one that's in use**

| The change | What to decide |
| --- | --- |
| A new state | An outcome for every event, what leads into it, and whether it counts for each rule across subjects |
| A new event | An outcome in every state, the terminal ones too |
| A new or changed guard | That the guards for one event still exclude each other, with an example at each limit |
| A new timer | What stops it on every way out, and both orders against each event that it can cross |
| A new region or machine | How long it lives, who owns it, and the events that connect it |
| An old state with a new meaning | Every guard, report and test that relied on the old meaning. This is the most dangerous change, because the table looks the same |
| A state that's renamed or removed | Where everything that's stored in that state goes |

Write the change as a list that a reviewer can hold against the table: what's added, what's changed, what stays the same, every new cell, the events between machines, both orders of every new race, and who decided. Then answer three questions about what's under way. Does everything still have a valid state? Do the new rules apply to old things? What does a timer do that was started under the old rules?

**Recover one from code**

1. List every place that writes the status, and every condition that reads it.
2. Look for the parts that nobody named. Several dates used as flags are one state. A set of states that's always tested together is a group. A second status column is a region. A "last step" field is history. A job that looks for overdue records is a timer.
3. Build the table from that. Every cell where the code is silent is a question for the owner.
4. A write that goes around the machine is either a mistake or a decision that nobody recorded. Ask which one.

## What to write in the design

This goes into the SDD of the part, or into the HLD when there is none. The table of states may stand in the design entry itself when it fits on the page.

| Piece | What it says |
| --- | --- |
| Subject and limits | Whose life, from when to when, and what's left out |
| Events | Each event, who or what sends it, and the data that it carries |
| States | What each one means, and what it doesn't mean |
| Table | Every pair of a state and an event: a change, a repeat or a refusal |
| Guards | Each rule, and who decided it |
| Rules across subjects | The states that count, and what enforces the rule |
| Crossing events | The outcome of both orders |
| Running rules | The answers to the questions below |
| Examples | Cases that the owner has read, and that become tests |

| Running rule | A usual answer |
| --- | --- |
| In what order are events processed? | One at a time for each subject. What an event sets off is finished before the next request |
| What puts requests in order that arrive together? | The write. It succeeds only if nothing has changed since the read |
| Which clock do guards read? | The server's, in the time zone of the place, when the event is processed. If you use the time when the request arrived instead, a customer isn't punished for a slow system. The owner chooses |
| What happens to a late event? | Every state has an outcome for it |
| What do replies, links and timers carry? | The revision that they were sent for. That's a number that goes up only when the thing that they answer has changed, such as the date |
| What does a timer guarantee? | Only that an event is sent. Stopping a timer can fail, so check the state again right before anything goes out |
| What does loading do? | It puts the subject in its state, and starts nothing |

In the design entry, write what must stay true: who alone changes the state, what each state means, which ends are final, and which states count for a rule across subjects. For example: "Only Lockers changes a parcel's state. A collected or returned parcel never changes again. A box holds one parcel, and `waiting` and `expired` take it up."

Write in the design entry that the part uses a state machine, and in its line "Details" where the table stands and in which version. The project manager copies the name to the design ticket, and that opens the developer's version. The ticket also says which cells the piece adds or changes, and which guards aren't decided yet.

## What to look for in a plan

- It names the version of the table, and every cell that it adds or changes. The developer didn't fill in any cell or guard alone.
- Every way to change the state goes through the machine, with admin screens, scripts and imports.
- When two requests arrive together, the second one can't overwrite the first. It reads again and decides again.
- The new state and its event record are saved together, or not at all.
- Loading starts no timer and sends no message.
- A change that starts a group over stops the old timer and clears what has to be cleared.
- Replies and timers carry the revision that they were sent for, and a guard checks it.
- Every rule across subjects has a constraint or a lock behind it.
- A lost answer from another system leads to a state of its own.
- There's a plan for stored things and for timers that are already running.
- There's a test for each cell, for the limits of each guard, and for both orders of each race.
- The code is no heavier than the table. A flat table needs no engine, and no class for each state unless the states have a lot of behavior of their own.

## Watch for

- **A state's name taken as proof.** It says what the system knows, not what happened outside.
- **A diagram without a table.** The blank cells are hidden in it.
- **A state that means two things.** People disagree about what it promises, or the code reads a second field to find out.
- **An event that's set aside for later.** That fits only when the event will certainly be allowed soon and its sender doesn't wait for an answer. When a person waits, refuse now and say what they can do.
- **History used to reopen something.** Use it to go on with an interrupted activity, such as a form that asked for a sign-in halfway. It never undoes a decision, and it doesn't give back what was released on the way out.
- **Half a rule in an inner state and the other half in the group's guard.** The inner state answers first. Put the whole rule in one of the two.
- **A group that only makes the diagram tidy.** Every group adds a question to every transition: does it leave the group, or stay inside?
- **The order in a file that decides who wins.** Make the guards exclude each other.
- **Regions taken for threads.** They move independently, but the machine still takes one step at a time.
- **A transition without an event, whose guard stays true.** It fires forever, and no other event gets a turn.
- **Terms that change between notations.** SCXML's `internal` transition, from a group to one of its own states, is what UML calls local.
- **"The state machine takes care of it."** It doesn't keep rules across many subjects, so people stop looking there.

## Example

**Subject:** one parcel in a pickup locker. It starts when the courier shuts it in a box. It ends when the customer takes it out, or the courier takes it back. The trip to the locker isn't part of it.

| State | Means | Doesn't mean |
| --- | --- | --- |
| `waiting` | The parcel is in a box, and the customer can open it | That the customer knows about it |
| `expired` | The deadline has passed, and the courier may take it back | That it has left the box |
| `collected` | The box was opened with the right code | That the right person has it |
| `returned` | The courier scanned it out of the box | That the sender has it |

| State | `collect` (customer, with the code) | `extend` (customer) | `deadline_passed` (timer) | `take_back` (courier's scan) |
| --- | --- | --- | --- | --- |
| `waiting` | -> `collected` | -> `waiting`, two days longer [not extended yet] | -> `expired` [set for the current deadline] | refuse: the customer has time |
| `expired` | refuse: the deadline has passed | refuse: the deadline has passed | repeat | -> `returned` |
| `collected` | repeat | refuse: it was collected | refuse, logged | refuse: it was collected |
| `returned` | refuse: it went back | refuse: it went back | refuse, logged | repeat |

`extend` lands in `waiting` again, and still it's a change: the deadline moves, and a record is saved. A repeat changes nothing at all. Tell them apart by their effect, not by where they end.

**What the empty cells asked the owner:** may a customer still open the box an hour late, when the courier hasn't come yet? The owner said no. What does a courier see who comes too early? How often can a customer extend?

**Crossing events:**

| What crosses | This one first | The timer first |
| --- | --- | --- |
| `extend` and `deadline_passed` | The deadline moves. The timer was set for the old one, so it's refused and logged | The parcel has expired. The customer hears that the deadline has passed |
| `collect` and `deadline_passed` | It's collected. The timer is refused and logged | It has expired. The box stays shut, and the screen says whom to call |

**Rule across parcels:** a box holds one parcel. `waiting` and `expired` take up the box, the other two don't. A constraint on the box decides. The guard "the box is free" only gives an early answer.

**Two machines whose messages cross.** A shop holds the last item for 15 minutes while the customer pays. The payment has a machine of its own, because a refund can still run after the order has ended. The order sends `hold_ended` to the payment, and the payment sends `paid` to the order. Both can be on their way at the same time.

| What happens | The order | The payment |
| --- | --- | --- |
| It's paid, and then the time runs out | It was placed, and leaving the hold stopped the timer. If the timer's event still comes, it's refused and logged | It stays `paid` |
| The time runs out, and the payment goes through after `hold_ended` has arrived | It was released, and it stays released. It doesn't take the item back | It goes straight to `refunding` |
| The payment goes through while `hold_ended` is on its way | It was released, and refuses the `paid` that's coming | It's already `paid` when `hold_ended` arrives. It has to go to `refunding`. If that cell says "refuse", the shop keeps the money and the item |

## Done when

- Every cell is decided, for timers and other systems too.
- The owner decided every guard, and has read the examples.
- Every state says what it means, and what it doesn't.
- Every state can be reached, and nothing leads out of a terminal one.
- Both orders of every pair that can cross have an outcome.
- Every rule across subjects names the states that count, and what enforces it.
- The running rules have answers.
- For a change: stored things and running timers have a decision, and no old state got a new meaning unnoticed.

## Then open

- `subjects/rules_that_must_never_break.md` for the rules across subjects.
- `cache/failure/resilience.md` when an outside system can lose an answer.
- `cache/failure/integration.md` when two machines in different parts have to work together.
- `cache/processing/which_one_fits_processing_and_coordination.md` when it turns out to be a process with steps, and not one thing with a life.
- `cache/storage/event_sourcing.md` when the history itself has to be kept.
- `cache/risk/formal_specification.md` when there are too many orders to check by hand, and a wrong one is very expensive.
- `subjects/changing_what_exists.md` when stored things have to move to new states.
- `cache/describing/structural_and_behavioral_views.md` to draw it.
