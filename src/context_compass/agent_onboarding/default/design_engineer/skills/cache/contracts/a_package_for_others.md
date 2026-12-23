# A package for others: docs version

Purpose
- Keep it in writing what people outside may rely on, because you never see their code.

Use it when
- A design entry says who outside calls or extends a part, or a change touches a public name.

What to write down, and what shows that the code has left it
- Each public name, and which group it's for. Left when the docs, `__all__`, the underscore and the types don't agree, or a name is in use that the design doesn't list.
- What isn't promised, such as an order or the text of an error. Left when our own examples rely on it.
- Each rule for an extension, and who notices a break: the library on each call, the library when it's plugged in, the suite, or nobody. Left when the check or the test is gone, or when the suite asks for more than the docs.
- The sample extension: outside the package, with the version that it was written for. Left when it imports from the inside, or was changed so that it passes.
- Each old form: since when, what replaces it, the earliest version without it. Left when it's gone and a supported version has only the old form.
- What gets installed: main package, extras, own packages, the lowest versions. Left when the main package needs something that only an extra brings.
- What it runs on: language versions, and for each object one thread or several. Left when no test runs there.
- "Internal cleanup" is a reason to look. Ask whether somebody outside could see it.
- The promises go into `src_components`, the packages into `src_architecture`, and the suite into `tests_components`.
