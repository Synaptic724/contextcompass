# Attribute-driven design: docs version

Purpose
- Keep every mechanism in the docs tied to the goal it serves, and flag the ones that serve none.

Use it when
- The design ticket or the design entry says attribute-driven design (ADD), or the design names goals with measures and ranks.
- A patch adds, moves or removes a mechanism, such as a cache, a queue, a retry, a standby or an access check.

What to write down, and what shows that the code has left it
- Write each mechanism with its place and its goal, in the design's own words: "The placement table refuses a second parcel. Goal: one parcel per compartment."
- Write what must stay true: who the only writer is, what the only way in to protected data is, and which paths call no outside system.
- Write the numbers: how many processes, time limits, retries, and what checks their health.
- Write the check for each goal, and whether it ran on the real system or only on a stand-in. "Met" in the design isn't "proven".
- In a patch, name the goals that the change touches, and the old scenarios that have to run again.

Flag it when you see this:
- **A mechanism that serves no goal.** Either it can go, or the design is missing a goal. The architect finds out which. Don't make up a goal for it.
- **A top goal, ranked (H, H), (H, M) or (M, H), with no mechanism or no check.** That is a risk.
- A rule that is checked in one caller, while another writer skips it.
- A read of protected data that goes around the one way in, or leaves no record.
- An import that reaches into the inside of another part.
- A new state that an old rule doesn't count.
- An outside system back on a path that the design keeps clear.
- Numbers that differ from the design.
- A measure or a build check that got weaker, with no agreed change to the design.
