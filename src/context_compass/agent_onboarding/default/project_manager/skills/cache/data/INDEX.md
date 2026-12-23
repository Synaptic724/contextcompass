# data: which form keeps the result right, and how it may change

For the project manager. Open one of these, not all of them.

## What it changes for you

- `data_centered.md` (199 tokens): Data-centered design: planning version
  - Cut work on imports, exports, reports and event handlers where their data allows it.
  - Open it when: A design entry or a ticket names data-centered design or Jackson Structured Programming (JSP).
- `data_modeling.md` (195 tokens): Data modeling: planning version
  - Order the work so that nobody builds on tables whose meaning is still open.
  - Open it when: Pieces create or change tables, keys or stored values in a part that uses data modeling.
- `data_oriented.md` (204 tokens): Data-oriented design: planning version
  - Put measuring before building, so that nobody polishes what is already fast enough.
  - Open it when: A piece promises speed or less memory, adds a cache or a summary table, or moves many rows.
- `schema_evolution.md` (219 tokens): Schema evolution: planning version
  - Order data changes so that every step is safe and the last one isn't forgotten.
  - Open it when: A piece renames, splits, requires or removes stored data, or changes a file that another system reads.
- `structured_analysis.md` (202 tokens): Structured analysis and design: planning version
  - Start building where the rules are settled, while the rest of the model is still open.
  - Open it when: A design entry or a ticket names structured analysis and design.
