# Object-oriented analysis and design: docs version

Purpose
- Write down what each part decides and which step protects each shared limit, so that a second home for a rule shows up at once.

Use it when
- The design entry says that the part uses object-oriented analysis and design, and you describe it, patch it or compare it with the code.

What to write down, and what shows that the code has left it
- **Who decides what.** Write one line for each decision, with its one owner and who asks it. The code has left it when a second place tests the same condition, such as a screen that looks for room before it saves.
- **What keeps its identity.** Write what stays the same when the details change. The code has left it when a move makes a new record.
- **The life of each thing.** Write one row for each event: from which state, the guard (what has to be true), and the effect. The code has left it when something outside the object sets its state, when an event works that has no row, or when a new status value appears.
- **Each shared limit.** Write the limit as a sentence, the step that checks and saves it, and every writer: screens, jobs, imports, reply handlers, repair scripts. The code has left it when a writer goes around the step, or when the check and the save are in two places.
- **What a reply means.** Write what is already saved when the code says "done". The code has left it when "done" comes from a queue, or when a timeout is reported as "no".
- **Facts that stay apart.** Write what was agreed, said, sent and seen as separate facts. The code has left it when one flag stands for two of them, or when a late answer is applied without its revision.
- Follow every write, not the class names. Code with the right names can still go around the object that should decide.
- Say which kind of difference it is. If the code broke the design, the developer repairs the code. If the promise itself has changed, the architect changes the design first.
