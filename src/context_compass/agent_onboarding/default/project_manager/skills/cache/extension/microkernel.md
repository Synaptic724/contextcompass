# Microkernel: planning version

Purpose
- Cut plug-in work so that the pieces don't wait for each other.

Use it when
- A piece adds, changes or retires a plug-in, or the contract that plug-ins follow.

What it changes in cutting, ordering and starting the work
- Put the contract and its tests first. Then each plug-in can be a piece of its own, and it is done when it passes those tests.
- A changed contract touches the core and every plug-in. If they ship together, plan one release. If not, plan three: the core takes both versions, every plug-in moves, the old version goes.
- A feature that needs the new version stays off until every active plug-in has agreed to that version.
- Retiring a plug-in is a piece too. It ends when its open work is settled.
