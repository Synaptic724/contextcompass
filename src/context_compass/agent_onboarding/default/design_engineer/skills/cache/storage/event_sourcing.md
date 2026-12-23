# Event sourcing: docs version

Purpose
- Keep the list of events and versions true, and notice when the events stop being the truth.

Use it when
- A design entry or a design ticket names event sourcing (the saved history is the truth, and the current state is rebuilt from it).
- A patch adds or changes an event, a view or an outside effect in such a part.

What to write down, and what shows that the code has left it
- **Each stream** (the ordered events of one thing): what it's about, and the rule that it protects.
- **Each event:** its name, what it means, its data and its schema number. Add the older schemas that are still stored, and the code that reads each one (its upcaster).
- **Each view:** the question that it answers, its version, how far behind it may be, and how it's rebuilt.
- **Each outside effect:** the row that it comes from, who sends it, and who settles an unknown result.
- **Personal data:** every copy that holds it, and how it's deleted there.
- In a patch for a changed event, name both releases: the first one reads both forms, and the second one writes the new one.
- **The test for the whole part:** could every table be rebuilt from the events alone? If not, the tables are the truth. Write that, and report it.
- The code has left the design when:
  - an event or a schema number isn't in the design's list, or one on the list can't be read
  - something changes or deletes a stored event, and the design names no such exception
  - the code that replays events checks a rule, reads a clock or looks something up
  - a script or an admin screen writes to the events or to a view directly
  - a replay or a rebuild sends something, or a command calls a provider itself
  - another part reads these events or views
  - an event is named after a row, such as `CardUpdated`, so nobody can tell a correction from a normal step
