---
name: "Architect · Design session"
about: "Work a design out with the owner."
title: "Design: "
labels: ["cc-design-session"]
---

<!-- Structure only: no hostnames, passwords or other private details. Use the name of a private detail, never its value. Delete what doesn't apply. In a public repository, write the owner's answers plainly, without quotes from the chat. -->

**Whose turn:** Architect, <agent>, or Owner: whoever has to act now
**Next:** <the one question that is open, or one action>
**On hold:** nothing
**Status:** open

## What the owner wants

<Everything that they have said about it so far, in their own words, with the day: the wish, the reason, dates, money, who else it touches, and a link to any document. Then what it's for, who uses it, what goes wrong today, what must never happen, what is left out>

**Looked for an earlier design in:** <the design docs, open and finished patches, closed tickets, old documents, and what was there>
**The design patch:** <its folder in `system_docs/patches/active/`, once there is one>

## Agreed

Only what the owner has said yes to, in their own words. "You decide" stands here too, with what was decided and "left to the architect". So does each sign-off, with every document and entry by its name. A line that they take back stays, and says what replaced it.

| What | When | Replaced by |
| --- | --- | --- |
| | | |

## Ideas, not agreed

-

## Next questions

1. <The next one to ask, with a recommendation>

## Goals that can be checked

| Goal | How we'd see it fail |
| --- | --- |
| | |

## Options

| Option | Gives | Costs | Rules out |
| --- | --- | --- | --- |
| Leave it as it is | | | |
| <A finished product, if there is one> | | | |
| | | | |

**Recommended:** <which, why, and what would reverse it>

## Architecture and methods

What fits this kind of work, by name. The owner can pick several that go well together.

| Question | Two or three that fit, and the plain way | Gives, costs, rules out | Goes well with | Chosen |
| --- | --- | --- | --- | --- |
| | | | | |

**Recommended:** <which, why, and what would change it>

## Running it

<What it's built with and where it runs. What that costs each month, and who looks after it. What has to be in it on the first day, and when the old way stops>

## Done when

- [ ] The owner has signed off a named version of the HLD, and each SDD. With no HLD yet, they agree to the lines under "Agreed": <version, date>
- [ ] The design names its architecture and its methods, each with the owner's yes and the reason
- [ ] The owner has decided which parts get an SDD
- [ ] The design patch is written: the whole, and a file for each part that the first pieces touch
- [ ] The owner has signed off each file in it, and their tops say so: <names, date>
- [ ] The design engineer has said which lines the code keeps already, or there is no code yet
- [ ] Those lines are worked into the design docs. The rest waits in the patch for its pieces
- [ ] The project manager has the folder, and the ideas that weren't agreed

## Notes

<What you find while you work, each with its evidence, your name and the day. A comment does it, too>

## Summary

<When it closes: what came of it, on which commit, and what is left over>
