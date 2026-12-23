# Contract-first design: docs version

Purpose
- Helps you keep the list of who really relies on each interface, and notice when the code has left the agreed contract.

Use it when
- A design entry says that the part uses contract-first design, and you write a patch or compare that part with the code.

What to write down, and what shows that the code has left it
- **Every caller that you find in the code.** Write down which operations it calls, which reply fields it reads, what it does with the answer, and which versions are in use.
- **The version of the contract that the code answers to,** and which callers' expectations are tested against it.
- **In a patch:** the promise that changes, the callers that it touches, and what each version of them will get.
- Sign: a caller that isn't on the design's list. Green tests say nothing about it.
- Sign: a field, status or state whose meaning changed under its old name. Shapes and tests still match, so compare it with what each caller decides.
- Sign: one word for both "accepted" and "done".
- Sign: an outcome, field or operation that only the code knows, or only the contract.
- Sign: a caller's expectation that changed in the same commit as the provider.
- Sign: an `assert` on data from outside, or a retry that makes a new key.
- A contract file that is younger than the code only describes the code. Don't count it as an agreement.
- When code and contract disagree, report it. Never change the design quietly to match the code.
