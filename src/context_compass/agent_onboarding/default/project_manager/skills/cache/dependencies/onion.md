# Onion architecture: planning version

Purpose
- Cut and order the work on a part that has a model of the business at its center.

Use it when
- A design entry or a design ticket names onion.

What it changes in cutting, ordering and starting the work
- Cut by business operation, from its entry point to its storage.
- Start when the design names every answer of load and save, "incomplete" and "not known" included.
- In existing code, first test the old write, then move the rules. The work may stop there.
- Replacing the store is separate work: compare, copy, shut out the old writer, switch. Start each piece when the one before is proven.
- For a piece that changes what gets saved, done includes two callers at once on the real store, and a run through every entry point.
