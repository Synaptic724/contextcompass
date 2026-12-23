# Site reliability engineering (SRE): docs version

Purpose
- Keep it readable what each number counts, so that nobody compares two numbers that mean different things.

Use it when
- A patch or a handover touches the count behind a target.

What to write down, and what shows that the code has left it
- Each way of counting, with its name, its version and its first day: what one case is, where the cases come from, what is left out and why, the exact test for "good", when it's too early to judge, and when a case is unknown.
- What it can't see, in one sentence, such as "Accepted by the mail company isn't delivered to the customer". Say who has that gap, or that nobody has it.
- Which version decides now. The old one stays in the docs until both have run side by side for 28 days.
- The target and its reason stand in the design, and the rule for a used-up budget on the service ticket. Point to them, and copy no number.
- The code has left it when "good" tests something else, the cases come from further along the way, such as from the sent mails, something new is left out, or the test customer gets counted.
- The worst one is a count that has changed under the same version. Every test is green, and the number means something else.
