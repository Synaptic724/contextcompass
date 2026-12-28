# Turn a design into tickets: in a team

Purpose
- Plan the pieces of a signed-off design patch.

Use it when
- The owner has signed off a design, and with it the design patch for the first pieces. Or the design engineer lists what no longer matches a design.

Open first
- The design patch, in its folder in `system_docs/patches/active/`. "For the owner" and section 2 of the HLD for dates, limits and money. And from the design engineer, which lines of the patch the code keeps already.

Steps
2. List every line of the design patch that the code doesn't keep yet, also in `architecture_design_patch.md`. That's what has to be built. Add each part and each goal in the HLD that has no file in the patch yet, because its piece begins with the architect. Add the checks that say "no test yet", the known differences that the owner wants fixed, the open questions at the end of `src_architecture_design.md`, and the risks in the HLD that the owner wants closed, each with the date or the gate that it has to be closed for.
4. Write with each piece which lines of the patch it builds.
7. Section 1 of the HLD says what the number is today, or when somebody counts.
9. Put every piece on the plan ticket and in your comment on the Plan Board.
10. Ideas from the design session that the owner didn't agree to go on the plan ticket, under "Not in this plan". That ticket stays open, and the design session closes.

Write down
- The plan ticket, and your comment on the Plan Board.

Stop when
- Something isn't covered by the design. That goes to the architect.

Done when
- The architect marks as dropped what the owner doesn't want any more.
