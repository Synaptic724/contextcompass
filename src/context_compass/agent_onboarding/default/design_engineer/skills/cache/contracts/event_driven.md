# Event-driven design: docs version

Purpose
- Keep the list of events true, because nothing else shows what sets off what.

Use it when
- A part publishes events or reacts to them.
- A change adds, changes or removes an event, a field or a consumer (a part that reacts).

What to write down, and what shows that the code has left it

Write one row for each event in `src_architecture`, because events cross the parts. In a patch, write the row as it will be after the change:
- What it means, and when it becomes true. Use the past tense and the words of the business: "Order canceled", not "order row updated".
- Its one owner, its type with the version, and its fields. Say what each field means, and which clock a time uses.
- Every consumer, what it does, and which version it reads.
- For each consumer: what counts as a repeat, what it does with an older revision, what it keeps after a removal, and for how long.
- For a process with several steps: who holds the state, and what happens on failure and on silence.

The code has left the design when:
- It publishes an event that isn't in the design's catalog, or has a consumer that isn't. These two are the most common, because such an edit feels local.
- Nobody publishes an event of that catalog any more. Either the feature went away, or a publish call got lost.
- A consumer reads a version that's no longer published.
- Two parts publish the same fact.
- A field means something new under the same type, or the payload has a field that the contract doesn't name.
- A publish call sits outside the transaction that saves the change.
- A consumer rejects what an event reported, or a sender waits for one particular event.

A broker, names in the past tense or a table of events prove nothing by themselves. Read what the messages mean.
