# Constraint-based design: docs version

Purpose
- Record which conditions have to hold together, where the code keeps them and what they rest on, so that a broken one shows.

Use it when
- A design entry or a design ticket names constraint-based design, or lists hard constraints.
- A change touches a limit, a key, a way to write, or a fact that the design took as given.

What to write down, and what shows that the code has left it
- **In the context docs, how the code keeps each hard constraint of the design entry,** with both sides: what has to succeed, and what must never happen. Write "must" for these, and "prefers" for a preference.
- **Also there, where the code checks the assumptions of the design entry,** such as "every start is on the quarter hour". The code has left the design when an import or a setting lets another value in.
- **Also there, the one place where a change becomes final,** and every writer that goes through it. The code has left the design when a writer goes around it, or when only a screen checks.
- **What is stored to show a conflict.** The code has left the design when the rule covers more than the key does. A key on the start alone misses two loadings that overlap.
- **Views that only help people choose,** apart from the final decision. The code has left the design when something is confirmed from such a view.
- **What a refusal says.** The code has left the design when it gives away who holds the place, and that is private.
- **"Impossible", "best" and "always"** only with what was held fixed, and with how it was shown: argued for every case, or tried on named ones.
- **In a patch,** which given fact or promise changes, what happens to existing records, and how every writer gets to the new rule before it applies.
- **A difference between code and design** can be a defect, or a promise that the owner now wants changed. A defect goes to the project manager. A new promise goes to the architect before the code changes.
