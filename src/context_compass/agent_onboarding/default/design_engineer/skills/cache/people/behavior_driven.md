# Behavior-driven development (BDD): docs version

Purpose
- Keep every rule together with its agreed cases and with the checks that really ran (living documentation).

Use it when
- A design entry or a ticket brings agreed cases, or says `behavior_driven`.
- Somebody asks why the software answered as it did.

What to write down, and what shows that the code has left it
- Write each rule as one general sentence. Under it, list its pairs of cases, the fact that makes each pair differ, the test for each case, and where that test goes in and what it reads.
- Group the rules by what people look up, such as "sending things back", not by ticket or sprint.
- Give each case one state, with the build and the setup that it ran on:
  - Passed: for this build, entrance and setup only.
  - Checked by hand: by whom, and with what.
  - Not run: skipped, or a step without code. That is no evidence.
  - Failed: not explained yet.
  - Open: a question. The agreed rule still applies.
  - Replaced: kept with the version that it belonged to.
- Say what each status word means. Is "refunded" recorded, sent or arrived?
- Name every fact that a test made up and that the live system hasn't shown yet.
- The code has left the rule, or nobody can tell, when:
  - An expected result changed together with the code, and the owner decided nothing.
  - Two cases that should end differently now end the same.
  - A check reads only the reply, takes its expected value from the code, or starts with the result already in place.
  - The code has a branch that no case explains.
  - The case, the code and the message to the user use one word differently.
- Never reword a case to fit the code. Flag it. The owner decides about the case, and the developer repairs the code.
