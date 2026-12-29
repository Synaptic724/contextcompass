# Agree on how we code

Purpose
- Work out with the user how code, docstrings and tests look in this project, and write it down so that others can hold the code against it.

Use it when
- `code_standards` in `config/roles/engineer.yaml` is empty, and you're about to write more than a small fix.
- The user corrects the same thing for the second time, or the design engineer raises something that the page doesn't cover.

Open first
- Your role's own guidelines on docstrings, comments, length, cleanup and tests, and `special_instructions/`. They're the beginning, and not a blank page.
- What `config/roles/architect.yaml` has chosen. The standards support it.

Steps
1. **Look at the code that is there.** Take three files that the user likes, and ask for one that they don't. What do the good ones have in common?
2. **Fill in the form** (`templates/code_standards_template.md`) from your role's guidelines and from what you've seen. Write each line so that somebody who didn't write the code can say yes or no to it. "Clean code" can't be checked. "Every public method says what it raises" can.
3. **Go through it with the user,** a few lines at a time. Show an example from their own code for each: this is how it looks when it's right, and this is how it looks when it isn't. They can make a line stricter, or take it out. For tests, your role's numbers count until they say something else.
4. **Mark what matters most.** For each line: does it get repaired right away, or with the next change to that file?
5. **Put the page where it's read:** `special_instructions/design_engineer/code_standards.md`. The design engineer reads that folder at every start. Name it in `config/roles/engineer.yaml`, in `code_standards` and in `reads`, so that every engineer reads it, too.
6. **Fill in the other entries** of `engineer.yaml` on the way: `run_tests`, `run_checks`, `changes`, `patterns`.

What a tool can check, a tool checks
- Line length, imports and unused names belong into the formatter or the linter, and not onto this page. Name the command in `run_checks`.

Write down
- The page, and the entries in `engineer.yaml`, each with the user's yes.

Done when
- Somebody who doesn't know the code could hold a file against the page, and come to the same answer as you.
- The user has seen every line, with an example.
