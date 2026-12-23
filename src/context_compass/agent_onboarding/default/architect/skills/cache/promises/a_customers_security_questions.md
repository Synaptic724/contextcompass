# A customer's security questions: design version

Purpose
- Say what the design really promises a customer, and notice when a change would make an answer wrong.

Use it when
- The project manager brings you a customer's questions about the design: who can see what, where data goes, what gets deleted.
- You're about to change something that a customer has an answer about.

What changes for you
- **Every answer is a promise, and only the owner gives it.** You say what the software is meant to do. What it does now is for the developer to show.
- **A yes needs a proof with a day on it.** The design isn't one.
- **Answer what is true today.** What is planned, nearly done or half there is a no, and the text says how far it is.
- Say for each protection whose job it is: ours, the customer's or a supplier's. A host's certificate covers the host.
- Write down which meaning you answered. "Encrypted" can be on the way, on the disk, or so that not even we can read it.
- A no isn't a fault yet. When several customers care about it, a goal is missing. Bring it to the owner as a design change, with its cost. Don't add a protection only to turn a no into a yes.
- Before you change a supplier, the place of the data, who gets in or how long something is kept, ask the project manager which answers rest on it. The owner tells those customers before the change goes live.
- When an answer becomes a rule in a contract, go on with `cache/risk/outside_rules.md`.
