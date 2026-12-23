# Risk-driven design: docs version

Purpose
- Write down what each judgment about a risk depends on, and flag the change that breaks it.

Use it when
- A part has a "holds while" in its design (what a judgment about a risk depends on), and a change is about to touch that part.
- One part has a deep design, its neighbor has one sentence, and you wonder what is missing.
- The design calls a risk "reduced" or "accepted".

What to write down, and what shows that the code has left it
- **Uneven detail is meant.** Depth follows the risk, so a short entry for a routine part is finished. Don't fill it up, and don't report it as missing. When nothing says why a part has no design, ask the architect.
- **Write each "holds while" in words that the code can be compared with.** "Only sales writes tickets", not "sales are safe".
- **List in the context docs** what writes the guarded data today, what writes the data that the rule depends on, and which test keeps that list complete.
- **Name in the patch** every "holds while" that the change touches, and say whether it is still true afterward. When it isn't, the architect reopens that risk before the code changes.
- **Keep a model as long as its risk matters.** The judgment rests on it.
- **These show that the code has left the design:**
  - Another module writes the guarded rows or reads the protected ones.
  - A second database or a copy decides the same rule.
  - Something changes what the rule depends on, and nobody checked what is already sold or booked.
  - The test that keeps the list is switched off, or its list has grown.
  - A job only logs an error that a person should hear about.
  - A safeguard that the judgment counted on is gone, such as a printed list.
- **Say which kind of problem it is.** When the design has the rule and the code goes around it, that is a defect, and the developer repairs it. When the change breaks what a judgment depends on, it is a question for the architect.
