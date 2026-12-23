# Pipes and filters: planning version

Purpose
- Get the steps of a pipeline built side by side.

Use it when
- A design names pipes and filters, and you cut it into pieces.

What it changes in cutting, ordering and starting the work
- First check that the design has the owner's answer on bad, late and repeated items. If it doesn't, ask the architect.
- Each step can be its own piece. It is ready when its contract and the records it reads and writes are agreed, with an example for every outcome.
- From then on, the steps can run side by side. None waits for its neighbor.
- Order, waiting and recovery only show in the whole pipeline. Send one item through every step early, and make the test of every outcome the last piece.
- A changed record touches every step that reads it. Order that work: accept both formats, switch, remove the old one.
