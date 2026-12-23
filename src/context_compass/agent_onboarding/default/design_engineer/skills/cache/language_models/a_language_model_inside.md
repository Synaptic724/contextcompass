# A language model inside: docs version

Purpose
- Write down the instructions, the model, the settings and the limits as part of what the code does.

Use it when
- A part of the code asks a language model, or a patch changes the instructions, the model, a setting or a limit.

What to write down, and what shows that the code has left it

| Write down | The code has left it when |
| --- | --- |
| The one part that calls the provider, what it asks for, and what comes back | A second place calls it, or the provider's words turn up in other parts |
| Where the instructions stand, the model's name, the settings and the form, with their version | One of them changed without a patch. Or the text stands in a console, outside the repository |
| What each value is held against, and what may follow from it | An effect follows the answer, and no check stands in between |
| What happens when the answer is refused, cut short, late or missing, and what goes on without the model | A timeout or a refusal is saved as a "no" |
| The limits: calls, tokens, time and money | The settings have other numbers, or none |
| Which fields go out, what the provider stores, and what the log keeps | A whole record goes out, or the log has the text |

- **Write "proposes", and not "decides" or "knows".** Name the code or the person that decides.
- **New instructions are new behavior.** Such a patch says which answers change, which cases were run, and what happens to open cases.
- **Leave prices out.** Say where they stand.
