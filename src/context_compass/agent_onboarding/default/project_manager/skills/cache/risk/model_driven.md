# Model-driven design: planning version

Purpose
- Cut the work by source, so that one change reaches everything that is derived from it.

Use it when
- A design ticket names model-driven design, or the code has generated files.

What it changes in cutting, ordering and starting the work
- Plan the language and the generator before the pieces that use them. A rule that the language can't say waits, or gets written by hand. The architect decides.
- One piece changes a source and regenerates every target that depends on it. Don't cut by generated file.
- Plan the migration of existing records as extra work. The generator doesn't write it.
- Give the independent tests to someone who didn't write the generator.
- If nobody can own the generator later, tell the owner before the first piece starts.
