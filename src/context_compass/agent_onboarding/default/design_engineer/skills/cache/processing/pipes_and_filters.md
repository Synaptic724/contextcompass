# Pipes and filters: docs version

Purpose
- Write a pipeline down so that shared state and vanishing items stand out.

Use it when
- A part's design entry names pipes and filters, or its code passes records from step to step.

What to write down, and what shows that the code has left it
- **Steps.** Write the source, the filters in order, the sink and the error lane. For each filter, write its input, its output, what it does with input it can't handle, its state and its effects. Left when a filter has moved, or when a loop calls helpers that all change one object.
- **Arrows.** Draw the data, not the calls. With generators, the two run in opposite directions.
- **Records.** Write the record at each pipe, with its format version. In a patch, write the record before and after, and every filter that reads it. Left when a queue converts or drops something, or when code guesses the version from the values.
- **Shared state.** Filters share nothing but the records they pass. Left when one filter writes a table, a cache or a global that another one reads. Three things are fine: reference data that has its own owner and is named in the contract, a source that reads the record of finished items when a run starts, and an error lane that filters only add to and that is read only at its end.
- **Outcomes.** Every item ends in exactly one counted outcome. Write the outcomes, and the totals that have to add up. Left when an `except` logs and goes on, when a step drops items without a count, or when the totals check is gone.
- **Buffers.** Write each limit, what counts toward it, and what happens when it is full. Left when a queue has no maximum size.
- **Effects.** Write the key, and what happens when nobody knows the outcome. Left when an effect comes before a filter that stops bad items, or when an item counts as done as soon as it is taken.
- **Order.** Write what the reader needs: none, per key or global. Left when a step runs in copies and nothing keeps that order.
- After a move, the same output proves little. Check the rejections, their reasons and the effects too.
