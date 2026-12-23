# Responsibility-driven design: docs version

Purpose
- Write down what each part knows, does and decides, and where control sits, so that a rule that was moved or copied shows up at once.

Use it when
- The design entry says that the part uses responsibility-driven design, and you describe it, patch it or compare it with the code.

What to write down, and what shows that the code has left it
- **The purpose of each part.** Write one sentence with verbs: what it knows, does or decides for others. Never write a list of its fields. The code has left it when the part has only fields, and something else reads them and decides.
- **Who decides what.** Write one line for each rule, with its one owner. The code has left it when the same condition is in a second place, such as a page, a message handler or a job. It has also left it when something outside an object sets its state.
- **Where control sits.** For each task, write what starts it (a person, an answer from outside, the clock) and who receives it. Name the style: one controller, a coordinator that asks the owners, or a chain of steps. The code has left it when a coordinator reads the fields of others and decides.
- **The edges.** Write which part checks what comes in, and what the inside may rely on. The code has left it when a new channel skips the check, when the inside repeats it, or when a screen or a gateway holds a business rule.
- **The contracts that matter.** Write what the client brings, what is true after yes, and what is true after no. The code has left it when a refusal changes something, or when a client reads the data behind the contract.
- **Who recovers.** For each failure from outside, write who notices and who acts. The code has left it when a gateway retries without a limit, or hides the failure.
- **What keeps "decide and record" together,** and for how many running copies. The code has left it when the check and the save are two steps, or when a second copy runs beside a lock that covers one.
- Keep the walk-through that led to a decision next to it. A list of parts without its cases can't be understood later.
