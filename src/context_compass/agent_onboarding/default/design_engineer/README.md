# Design Engineer

This role keeps the documents about a repository true. It reads the code, and writes down what is there: the architecture, the
components, the tests, their indexes and the source graph. Before a change, it writes the patch that says what will be different.

Take it when:
- a repository has no documents yet, or nobody believes the ones that it has
- agents or people keep looking for the right place in the code
- a change is about to touch several parts, and somebody has to say what that means for the documents
- you want to know whether the code still follows its design

It doesn't write the product's code: that's `engineer`. And it doesn't design new things: that's `architect`. It works alone with
you, or in a team.

What's in this folder
- `AGENTS.MD`: what the role is for, and how it works
- `WORKFLOWS.MD`: what it does in each situation, and which page it has to read for that
- `SKILLS.MD`: what it reads at the start, and what opens later
- `skills/`: the guides for each document, for docs patches, and for the source graph
- `skills/working/`: one page for each job, such as "write the first docs" or "check the docs"
- `skills/subjects/`: how to describe a structure, a part, or the tests, and how to compare code with a design
- `skills/cache/`: a library with a short page for each method. It says what to write down when the code or the design uses it
- `policies/`: how good a document has to be, and when a decision gets recorded
- `behavioral_guidelines/` and `examples/`: for the times when the owner asks what a change to something that exists would mean

Some pages about system documents are also in `engineer`. They're copies on purpose: both roles need them, and each one can change
without the other.
