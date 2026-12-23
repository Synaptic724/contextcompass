# Model-driven design: docs version

Purpose
- Keep it clear what is modeled, what is derived and what is written by hand, so that nobody edits the wrong file and a lost rule shows.

Use it when
- A design entry or a design ticket names model-driven design.
- The code has generated files, a generator in the build, or a small language of its own.

What to write down, and what shows that the code has left it
- **Each model and its language, with both versions.** The docs have drifted when they name version 1 and the build uses version 2. The method was given up when nothing is derived from the model any more.
- **Each target,** with the transformation and the platform choices behind it. Write "generated from", and never describe such a file as one to edit. The code has left the design when a generated file changed, and no model, template or declared input did.
- **Each seam** (a place where hand-written code does what can't be derived): the rule that the target can't carry, with its condition, who owns the code, and which test covers it. The code has left the design when a business rule sits in a template or a protected region, and no seam names it.
- **Each declared input,** such as extra SQL that the build adds. The code has left the design when a rebuild in an empty folder gives something else than what is committed.
- **What is interpreted at run time,** and which values are copied onto records.
- **What the live target holds.** The code has left the design when the database lacks a rule that the model has, or has a column that the model doesn't know. The files can all be correct and still not show this.
- **Marks such as "sensitive",** with the code that acts on them. A mark that nothing uses protects nothing.
- **In a patch,** the model version before and after, the targets that get regenerated, and, in a list of its own, what is changed by hand: seams, existing records, and older versions that stay in use.
- **A difference** doesn't say which side is right. Keep the changed file. If the meaning changed, the owner decides, through the architect. If only the technique did, it goes to the developer.
