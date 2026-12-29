# Agree on the documents

Purpose
- Settle with the owner which documents this project keeps, how deep they go, and when they get checked.

Use it when
- `documents`, `depth` or `health_check` in `config/roles/design_engineer.yaml` is empty, and you're about to write or check a document.
- Nobody reads what you write, or everybody asks for something that isn't there.

Steps
1. **Look who reads them, and for what.** An agent that looks for the right file needs other things than a person who starts on Monday.
2. **Ask one question at a time.** The table has them.
3. **Show what each answer costs.** A document that goes deep has to be corrected with nearly every change.
4. **Write it down with their yes** in `config/roles/design_engineer.yaml`, with the reason.

| Ask | Why | What you'd suggest when they don't know |
| --- | --- | --- |
| "What do you, or your agents, keep looking for?" | Which documents | Architecture and components first. The two about the tests when there are many tests, and the source graph when the code is large |
| "Which parts change nearly every week?" | How deep | Those in full, and one line for each of the others |
| "What went wrong the last time because a document was old?" | How often they get checked | Before every release, and before a large change |
| "What do you want to hear about, even if nobody asks?" | What to watch for | Drift from the chosen methods, and code that doesn't meet the standards |

Done when
- The four entries hold an answer, or the owner has said that one can stay empty.
