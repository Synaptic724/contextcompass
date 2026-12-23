# Event sourcing: planning version

Purpose
- Order the work so that every stored event can still be read after each release.

Use it when
- A design entry or a design ticket names event sourcing (the saved history is the truth).

What it changes in cutting, ordering and starting the work
- A changed event takes two releases: first the code that reads both forms, then the code that writes the new one. Make them two pieces.
- Get the answers on deleting personal data before the first event is stored. Afterward, only a rewrite of the store can fix it.
- Ask each provider early how it treats a repeat. The answer can change the design.
- A fix to a view includes a rebuild over the whole history.
- The first delivery takes longer. Before it goes live, somebody has practiced a restore.
