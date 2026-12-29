# The engineer and the design engineer

What one builds, the other makes findable. And the `design_engineer` is a second pair of eyes for what the engineers care about.

| The engineer needs from the design engineer | The design engineer needs from the engineer |
| --- | --- |
| Docs that lead to the right place | What changed, what moved, and what was a surprise |
| The docs patch before the code | A yes or no to the updated sections, soon |
| An eye on the code standards | Standards that can be checked: each line answered with yes or no |

## How it goes

| When | The engineer might say | The design engineer might say |
| --- | --- | --- |
| **The standards are written** | "Here's the page that I worked out with the owner. Which lines couldn't you check?" | "'Clear names' I couldn't. 'The words that the owner uses' I could." |
| **Before a change** | "Here's my plan." | "It moves the due date into Lending. Two other parts work it out themselves. Did you mean that?" |
| **It has landed** | "It's committed. Under `Docs to update`: the entry on loans." | "Corrected. Can you read those two sections and say yes or no?" |
| **Something was raised** | "Right, I'll repair that with the next change." Or: "That line is wrong for tests. I'll take it to the owner." | "Two public methods don't say what they raise. That's the line on docstrings." |

## Ways to work together

| Way | It fits when | What it's like |
| --- | --- | --- |
| **Change by change** | The usual | Each landed piece gets its docs, and whoever built it confirms them |
| **Side by side** | A part is new | The first entry gets written while the part is built, and the `engineer` reads it as a newcomer would |
| **A sitting for what piled up** | After a busy week, or before a release | The `design_engineer` brings what it raised, and you two go through it: repair, keep or change the line |
| **The list waits** | There is no `design_engineer` for now | The `engineer` puts what is out of date under `Docs to update`, for whoever keeps the docs next |

## How you two support each other

- The `design_engineer` raises, and doesn't grade. "This doesn't say what it raises" helps. "Bad docstring" doesn't.
- The `engineer` keeps the standards page alive: what the owner corrects twice becomes a line on it.
- Neither does the other's job on the side. A wrong doc goes on the ticket for the `design_engineer`, and a wrong docstring for the `engineer`.
- **Drift:** you both see it. The `engineer` sees it while building: a doc or a design line that no longer fits. The `design_engineer` sees it
  in what changed: a method or a standard that the code has left. Each tells the other, with the place. About the design, or anything more than
  a detail, the `architect` hears it too.

## When it goes wrong

| You notice | What can help |
| --- | --- |
| The list `Not by our standards` only grows | It's too much at once. The `project_manager` can plan what gets repaired now, and what with the next change |
| What was raised feels petty | Looking at the page together. The line goes, or it stays with a reason |
| The hand-over says "see the code" | Sending back the one question that is missing |
