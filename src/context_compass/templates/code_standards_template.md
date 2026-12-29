# Code standards of this project

<!-- The engineer writes this with the owner (agent_onboarding/default/engineer/skills/working/agree_on_how_we_code.md).
     The engineers write by it, and the design engineer watches for it. It belongs in special_instructions/design_engineer/.
     Agreed with the owner on {{day}}, {{ticket}}. -->

**How to use it:** hold the changed code against each line. What doesn't meet it goes on the ticket, under `Not by our standards`, with
the place and the line of this page. Nobody repairs it on the side, and it doesn't hold up a piece unless the last column says so.

| About | How it looks when it's right | How it looks when it isn't | When it isn't |
| --- | --- | --- | --- |
| **Docstrings** | {{Every public class and method says what it promises, what it takes, returns and raises}} | {{"Gets the user."}} | {{Before the piece is done}} |
| **Comments** | {{Say why, and are never deleted without a reason}} | {{A comment that repeats the line below it}} | {{With the next change to that file}} |
| **Names** | {{The word that the owner uses for it}} | {{`data2`, `handle_stuff`}} | |
| **Size** | {{A method has at most about 60 lines of code}} | | |
| **Errors** | {{Caught where somebody can do something about it}} | {{An `except` that swallows everything}} | |
| **Cleanup** | {{Whoever makes something ends it}} | | |
| **Tests** | {{At least 10 for each 100 lines, 20 where it's complex. Each promise in a docstring has one}} | {{A test that only repeats what the code does}} | |
| **Our methods** | {{What `config/roles/architect.yaml` names, and how that shows in the code}} | {{A new way around it}} | |

**What a tool checks already:** {{the commands in `run_checks`}}

**What this page doesn't cover:** {{old code in ..., generated files}}

## An example that is right

```text
{{ten to twenty lines from this project}}
```
