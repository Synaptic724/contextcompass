# Data-centered design: design version

Purpose
- Give a program the shape of the data that it reads and writes, so that no group gets lost, merged or sent out too early. The detailed method is Jackson Structured Programming (JSP).

Use it when
- A part's work is to read and write structured streams (records or events, one after another): an import, an export, a report, a batch job, a handler for messages.
- The records come in groups, a group has optional parts, or a group can be empty.
- The output is grouped or ordered differently from the input.
- One stream mixes the events of many orders, parcels or customers.
- Existing stream code keeps growing flags and special cases, or loses its last group.
- The owner names data-centered design or JSP.

## Don't use it when

- **Someone asks and the system answers,** such as a screen for changing an order. There is no stream to follow.
- **The stream is flat:** a list of identical records, or a single record. Its structure is one loop. The method adds nothing beyond saying so.
- **The hard part is a calculation or a search.** Then the program's own data decides its shape. Split that work by what it computes. A function like this can still sit inside a program that is shaped by its streams.
- **The hard part is two requests at the same moment.** That takes transactions and locking.
- **A query can do it.** The data is already in a database, and one query returns it in the needed shape.
- **The rules run across many business entities.** Model those first.
- **The code runs once** and is thrown away.

The plain way is one loop that reads a record and writes a result. It is enough when there is one level, nothing is optional, and the output follows the input.

## Ask first

**What does the owner mean by "data"?** Several subjects share the word. All of them can be true in one system, and none replaces another.

| The owner means | Then |
| --- | --- |
| The files, reports or events that a program works through | This skill |
| What the system stores, and how it relates | `cache/data/data_modeling.md` |
| Data laid out in memory so that it is fast | `cache/data/data_oriented.md` |
| One shared database that joins the parts | `cache/communication/which_one_fits_integrating_parts_of_a_system.md`. This method says nothing about it |
| Screens that create, show, change and delete records | `cache/domain/which_one_fits_modelling_a_crud_application.md`. This method says nothing about it |

**Then ask the owner of each stream.** An input belongs to whoever produces it. An output belongs to whoever reads it. Ask each of them only about their own stream, before anyone talks about the program.

| Ask | What the answer decides |
| --- | --- |
| What comes first, what comes last, and what repeats in between? | The structure |
| Can a group be empty? Do you still want to see it in the result? | Whether the input has to mark the group. If an empty route leaves no record, no program can report it. Then the input's owner has to add one |
| Is there always at least one? Is the first one special? | How to write it: see step 2 |
| Can the same group come twice? | A rule that is often missing. Keep it as an open question until it is answered |
| Does something at the end decide about everything before it, such as an approval? | Whether the group has to wait. Nothing from it may leave before that record |
| What should happen to a record that fits nowhere? Can the whole file go back? | Refuse the whole stream, or give such records their own branch |
| Which counts and totals have to be right? | Checks on values, beside the shape |
| Does the result have the same order and the same groups as the input? | Whether there is a structure clash (two streams that can't be worked through together), and which kind |
| Does one run see all of it, or does it go on next week? | Whether something has to be remembered between runs |
| What if the same day runs twice, or a run stops halfway? | What a rerun does with the earlier output |
| Who reads the result, and what don't they need to see? | Fields to leave out, such as names on a list that only needs numbers |

**When the config locks this method,** it covers programs that read or write streams, and nothing else. A schema, a shared database or a set of screens never satisfies it. A stream with one record does, with a structure of one box. When a part has no stream, say once that the method doesn't fit, with the reason, and let the owner decide.

## What it costs

- Some work up front, to draw the structures and to ask the owners of the streams. It pays back with the first unexpected input.
- A sort for every ordering clash, in time and memory.
- Saved state, when the work goes on after a run. Someone has to version it, protect it and recover it.
- Code with saved state no longer shows its structure. The drawing has to stay in the design, or nobody can check that code.
- The notation is small, but clashes take practice.
- It covers few parts of an interactive system. Don't stretch it over the rest.
- A ready-made parser for CSV or JSON already handles the lowest level. What is left for the method is the grouping above the records.

In return, a change to a format stays inside the components that its structure names. The structures also supply the list of tests.

## How it shapes the parts

**The unit is one program, or a few programs joined by streams.** The method says nothing about the database, the screens, or how parts share information.

**Split by group, not by step.** The first idea for an import is often "validate, compute, report". The first step flattens the groups, and the last one has to rebuild them. An empty group is gone by then. Make "process one route" the component instead, and put the route's line at its end. This holds when the work follows the groups in the streams. Split by function when the shape comes from what is computed.

**A structure clash splits a program.** It comes from the problem, not from the method. To tell the kinds apart, list the items of both streams without their groups. Are the two lists the same?

| What you see | What it is | How to resolve it |
| --- | --- | --- |
| Same items, same order, but the groups cross, such as weeks and months | Boundary clash | Two programs, joined by a stream of the items that both share. Here that is days |
| Same items, different order | Ordering clash | Two programs, joined by a sort or by a store that can be read in the new order. The reordering is a step with a name |
| Many separate sequences mixed into one stream, such as the scans of all parcels | Interleaving clash | One process for each sequence, a main program that separates them, and often a step that puts the results together |
| Only one stream is involved. The record in hand doesn't say which branch it belongs to | Recognition difficulty. This is not a clash | Keep one program. Use the next table |

| The record that decides is | Do this |
| --- | --- |
| A fixed, small number of records ahead | Read that many records ahead (multiple read-ahead) |
| At the end of a group that is small and has a limit | Read the whole group into memory, then decide |
| Any distance away, in a group that can get very large | Backtrack. Posit one branch, which means going on as if it were right. Keep everything undoable, and quit to the other branch when the deciding record proves it wrong |

**Two inputs matched by a key,** such as a bank's daily file against your own payments, need both sides sorted by that key. Describe each side as matched and unmatched records. Then decide what a key produces that is missing on one side, or on both.

**Memory can replace a split.** When one run sees all the data, and everything that the output needs fits in memory, one program can read it all and then write. That is a legitimate choice. Name the clash anyway, and write down the size that you counted on. Otherwise the next developer tries to fix it with flags. Split when the stream has no known limit, when the work outlives a run, or when each half is much easier to check alone.

**How the programs run is a separate decision.** It can change later while the structures stay the same.

| How they run | What it costs | Prefer it when |
| --- | --- | --- |
| Two phases. The stream between them is written out in full | Storage. The second phase waits for the first | The stream is small, or a saved copy helps with checks and reruns |
| Two processes at the same time, with a queue between them | Concurrency: starting, stopping, errors on both sides | The two sides really run at different times or on different machines |
| One program as a subroutine of the other, one record for each call (program inversion) | Little. What it remembers lives as long as the run | One run handles the whole stream |
| The same, but what it remembers is saved (a separated state vector) | Saved state to version, protect and recover | The work outlives a run, or one definition serves many parcels or orders |

## Rules

The developer has the same rules in the same words, each with its reason. Rules 1, 2, 3, 6, 7 and 8 are settled in the design. Rules 4, 5 and 9 show up in the plan.

1. **Describe every stream that the program reads or writes, as its owner understands it. Use only sequence, selection and iteration.**
2. **Derive the program's structure from all of its streams, not from one. Keep only the parts that handle one stream, and that stream's structure must come back.**
3. **Never bend a structure to make parsing easier. Read further ahead, or backtrack.**
4. **Give every operation one place, chosen by how often it happens. Close a group at the end of its own component, never from inside the next group.** Two tests on a key are fine: as the condition of the group's own loop, on the record read ahead, and as "has the key changed?" in a process with saved state, when the design keeps the structure that it carries out.
5. **Read once after opening, and once after each record is used. Every condition tests the record that was read ahead.** When the next record isn't enough to decide, rule 3 applies.
6. **Name every structure clash, and write down how it is resolved: programs joined by a stream, a sort or saved state, or everything held in memory when it fits.**
7. **Do nothing that can't be undone in a posited branch, which the program only assumes to be right. Hold the group's output until the deciding record has been read.**
8. **Decide for each stream what happens to a record that fits nowhere. Refuse the whole stream when it can go back to its owner. Give the record its own branch when the stream can't be refused.**
9. **Check counts, totals and identities as operations of their own. A legal shape can carry wrong values.**

Free to choose: the notation, the language, how the programs run, where saved state lives, and how a structure gets checked.

## Steps

1. **Draw the network.** Streams in round brackets, programs in square ones, arrows for the direction: `(MANIFEST) --> [LOAD VANS] --> (LOADING-LIST)`. Say which parts lie outside the method.
2. **Get the structure of each stream from its owner.** Draw it as an indented tree, or write it on one line. `A = B, C` is a sequence. `A = B | C` is a selection, exactly one of them. `A = B*` is an iteration, zero or more. Every box is exactly one kind.
   - Show a group that an output needs, even when no record marks it.
   - Write an optional part as a choice between the part and `(empty)`. Then the work for "not there" has a place.
   - Write "at least one" as `B, B*` when the first one needs its own work. Otherwise keep `B*` and check the count.
3. **Pair the structures,** two at a time, from the top down. Two components correspond when all three are true:
   - They occur equally often.
   - They occur in the same order.
   - The output can be produced from what has been read so far.

   Then check the components above them. Those must correspond too, and both must be the same kind. A component without a partner is fine. It gets its own place in the program.
4. **When a pair fails,** try an equivalent form of one structure, as long as its owner still recognizes it. If that fails too, leave this pair and try another one. When the output needs a pair and it still fails, you have found a clash or a late decision. Name it, and decide it with the tables above.
5. **Merge the structures** along the pairs into one program structure.
6. **Project it.** Keep only the components that handle one stream. That stream's structure must come back. Do this for every stream. It shows on paper that the program can't skip a group, merge two groups or misplace an empty one. It says nothing about the operations inside.
7. **Sort the side effects** of each group that is decided late.

   | Side effect | Example | What to do |
   | --- | --- | --- |
   | Harmless. Forgetting local data undoes it | A list of parcels in memory | Nothing |
   | Recoverable. It can be undone, at a cost | Rows in a staging table that nobody reads yet | Delete them when the branch was wrong |
   | Unacceptable. It can't be undone | A row that a customer sees, a message that is sent | Never before the deciding record |

8. **List the places where a process waits,** when it lives on between events. For each place, write down the events that it allows, and where each one leads. Every other event is counted and changes nothing.
9. **Decide how the programs run,** and what a failed or repeated run leaves behind. A rerun is only safe when it replaces the output of the earlier run. Say what the reader sees after each failure: nothing at all, or everything except one group that is named.
10. **Leave the rest to the developer.** The operations, the conditions and the reads follow from the structure. They belong in the plan.

**When a stream changes,** start at the stream, not at the code.

1. Ask its owner for the new structure, and mark what is new.
2. Redo the pairs around it. Look for a clash that came or went. A change that looks like one more column can bring an ordering clash, such as a total for each depot out of a file that is sorted by date.
3. Change only the components that the change touches. When these are many, doubt the old structure.
4. When state is saved between runs, say what the first run after the change does with the old state.

## What to write in the design

| Where | What |
| --- | --- |
| HLD | The network. Which parts are designed from their streams, which aren't, and why |
| SDD, or the HLD when there is none | For each stream: its owner, its structure and the agreed facts. The pairs, also those that only hold for a whole group kept in memory. The structure of each program. Each difficulty with its kind, the decision, the reason and the options you rejected. How the programs run. Open questions |
| Design entry | The method's name, and the structure of each stream on one line. Where the program structures and the decisions about clashes are, because the developer works from this entry. What must stay true: "Every route gets a line, also an empty one." "A held route sends nothing to a van." "A rerun replaces the day." "A scan after delivery is counted and changes nothing." |
| Design ticket | The streams that the piece touches, and the promises that its tests have to prove. The project manager copies the method's name from the entry |

Say so when output waits for the end of a group on purpose. A reviewer would otherwise take it for a mistake.

## What to look for in a plan

- Every stream is in the plan, the outputs too.
- The loops nest as deep as the groups do. Each loop is one iteration of a structure.
- Every operation has one place. Ask "how often does this happen?" for each of them. When one has no obvious place, the program structure is most likely wrong. That can be your structure, not the plan.
- There is no `previous` key, no `first_time` flag, and no closing work repeated after a loop. The two tests on a key that rule 4 allows are fine.
- The plan isn't "validate, compute, report". If it is, ask where an empty group goes.
- Nothing leaves a group before the record that decides about it.
- No loop tests two kinds of group boundary. If one does, the plan found a clash that the design didn't name.
- A reordering is a step with a name, not a set of look-ups inside a loop.
- For saved state, every row in the table of waiting places has a branch. Every other event goes to one branch that counts it.
- The tests cover zero, one and many for each iteration, each branch of each selection, a group that crosses the other boundary, and a legal shape with a wrong total.

## Watch for

- **Pairing by name.** Two groups are both called "week", but they occur in different numbers.
- **A structure that no owner recognizes.** It was bent to suit the code.
- **The empty group that nothing marks.** No program can fix it. Ask the input's owner before there is code.
- **An ordinary update taken for this method.** A screen that finds a row, changes it and saves it has no stream. An update for each event belongs here only when someone described the sequence of events and derived the update from it.
- **More design than the problem needs.** Two programs and saved state, for a few hundred records that one run can hold.
- **A normal state read as a bug.** A parcel without a scan may just be waiting. Write down which states are normal.
- **A guess about a misfit.** An event that arrives at the wrong place gets counted and shown to someone. It never gets applied to whatever seems closest.

## Example

A depot loads its vans from a manifest that arrives each night. Each route lists its parcels, and ends with a release that says yes or no. The star marks an iteration. The small o marks one of several alternatives.

```text
MANIFEST                                  LOADING-LIST
    HEADER                                    ROUTE-LINE *
    ROUTE-GROUP *                                 LOADED-LINE  o
        RELEASED-ROUTE  o                         HELD-LINE  o
            ROUTE, PARCEL *, RELEASE (yes)    TOTAL-LINE
        HELD-ROUTE  o
            ROUTE, PARCEL *, RELEASE (no)
    TRAILER
```

A route corresponds to its line: one each, in the same order, and both are selections. A parcel has no partner in the list. The trailer goes with the total line.

| Found | What it is | Decision and reason |
| --- | --- | --- |
| Only the last record of a route says whether it may go | Recognition difficulty | Hold the route's parcels in memory until then. A route has a few hundred at most, and nothing from a held route may reach a van |
| A route without parcels still needs its line | Empty group | The manifest has a ROUTE record for every route. No special case |
| The file is cut short, or has an unknown record | Fits nowhere | Refuse the whole file. The planning office can send it again |
| Routes don't end where a cage of 40 parcels ends | Boundary clash | Two programs, joined by a stream of parcels |
| The gates want the parcels by gate and time, not by route | Ordering clash | A sort by gate and time, between two programs |
| The scans of all parcels arrive in one stream | Interleaving clash | One process for each parcel, with its state on the parcel's row. A scan after delivery is counted and changes nothing |
| Customers change an address on the website | No stream | Outside the method |

The process of one parcel follows `COLLECTED, SCAN*, (DELIVERED | RETURNED)`. It waits at one of three places:

| Waits at | Allowed next | Then waits at |
| --- | --- | --- |
| Start | Collected | Scans |
| Scans | Scan | Scans |
| Scans | Delivered or returned | End |
| End | Nothing | |

## Done when

- The owner of each stream has agreed to its structure, with its empty groups and with what happens to odd records.
- Every projection gives back the stream's own structure.
- Every clash and every late decision has a name, a decision and a reason.
- Nothing that can't be undone happens before the record that decides about it.
- The design says what a repeated run and a failed run leave behind.
- The parts without a stream are named as outside the method.

## Then open

- `cache/data/which_one_fits_designing_around_data.md` when you are still choosing between ways to design around data.
- `cache/processing/pipes_and_filters.md` when the resolved clashes give a chain of programs.
- `cache/describing/state_machines.md` when one sequence has many places to wait and many events.
- `cache/contracts/event_driven.md` when the events come from other parts and need an agreement.
- `cache/data/data_modeling.md` for what the system stores.
- `subjects/what_happens_when_it_fails.md` for failed and repeated runs.
- `subjects/rules_that_must_never_break.md` when two requests can collide.
