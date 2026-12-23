# Data modeling: docs version

Purpose
- Write down what the tables promise, so that a lost key, a drifting copy or a changed meaning shows when you compare the code with the design.

Use it when
- A patch or a context doc covers tables, keys, constraints or migrations of a part that uses data modeling.
- You compare a database with its design.

What to write down, and what shows that the code has left it
- **Each table:** what one row stands for, its keys, and the rule behind each key. *Sign:* a key is missing, or rows differ only in a generated number.
- **A key that holds only in some status** (a scoped key), with its condition: "unique among open claims". Keep it apart from the other keys. *Sign:* it's declared over all rows, or its condition says something else. Read the condition yourself, because a schema check often can't.
- **Each reference,** and what happens on delete. *Sign:* a column points at another table without a declared reference, or a delete cascades into records that must be kept.
- **The rule map:** each rule, what enforces it, what checks it. *Sign:* a cell is empty, or two places check the same rule differently.
- **Each copy,** with its guard (a reference that keeps it equal to the original), or with its source, refresh and owner. *Sign:* a column stores what the design computes or keeps elsewhere, or one fact has two values.
- **Each empty value,** with its one meaning. *Sign:* code tests for empty and then guesses.
- **Which facts keep history.** *Sign:* a version is edited instead of closed, or `updated_at` is taken for history.
- **Protected facts,** who reads them and where that is logged. *Sign:* a new reader without a log.
- **In a patch,** sort the change first. A new kind of thing, a new copy of a fact, or a changed relationship, bound (how many there may be), key, meaning, rule or time policy is a design change. It needs the architect before the patch. An index, a view, or a constraint for a rule that is already written is ordinary work.
- Use the design's words for things. When the database says something else, report the difference. Never bend the design to match it.
