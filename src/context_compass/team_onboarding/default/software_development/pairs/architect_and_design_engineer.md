# The architect and the design engineer

One writes what should be, the other what is. Between the two of you, anybody can see where the system is really going.

| The architect needs from the design engineer | The design engineer needs from the architect |
| --- | --- |
| What the code does already, and where it differs | What was meant, when the code can't show it |
| The names that the parts really have | The design patch, before the docs patch |
| Word when the code goes another way than the method | A decision: do we want this, or is it drift? |

## How it goes

| When | The architect might say | The design engineer might say |
| --- | --- | --- |
| **Something new is designed** | "What happens today when a book comes back late?" | "Two places work out the fine, and they round differently." |
| **A design patch is signed** | "Here's the patch. What does the code keep already?" | "The first line is kept. The second is different today. The third isn't there yet." |
| **A piece has landed** | "I'm working it into the design docs. Did anything come out differently?" | "One thing: the fine is saved now, and not worked out each time." |
| **Drift was seen** | "That looks like a better way. I'll ask the owner whether we want it." | "So far it's in this one place, since March." |

## Ways to work together

| Way | It fits when | What it's like |
| --- | --- | --- |
| **Today's picture first** | Something that exists is about to change | The `design_engineer` says what is there before the `architect` talks it through with the owner |
| **Question by question** | The design is being worked out | The `architect` sends one question at a time, with what hangs on the answer |
| **From the code up** | A part was built without a design | What is there gets written down, what was meant gets worked out, and the owner decides (`playbooks/old_code.md`) |

## How you two support each other

- The design docs belong to the `architect`, and the docs about the code to the `design_engineer`. Each one tells the other what is wrong in theirs.
- With `design.architect_reads_code: false`, the `design_engineer` is one way for the `architect` to learn what the code does.
- Both kinds of patch can lie in one folder, and their names look alike: `architecture_design_patch.md` is the design, `architecture_patch.md`
  is the docs. Whoever finishes last deletes the folder.
- A part has one name, in both.
- **Drift:** when an `engineer` calls out that the design and the code are going apart, you two have a half each. The `design_engineer` looks
  whether it's one place or many, and the `architect` takes it to the owner. With a yes it goes into the design or the config.

## When it goes wrong

| You notice | What can help |
| --- | --- |
| The two documents match too well | Somebody may have edited a difference away. The history shows it |
| What was raised gets no answer | An answer on the ticket, also a no |
| The design describes something that was never built | It goes back into a patch |
