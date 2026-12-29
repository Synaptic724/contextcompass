# The design doesn't fit

The code shows one thing and the design says another, or what the design asks for would break something that works.
That's no failure. It's the moment in which you find out something that nobody knew. Noticing it is in
`watching_for_drift.md`. This page is about settling it.

## How it can go

| | Who usually has it | Who can be alongside | What comes out of it |
| --- | --- | --- | --- |
| **Calling it out** | Whoever sees it, often an `engineer` or the `design_engineer` | The `design_engineer` and the `architect` both hear it | The line of the design, what is there, what shows it, and ways out |
| **Holding what rests on it** | Whoever raised it | `project_manager`, who sees what waits for it | Everything else goes on |
| **Why is it like that?** | `architect` | Whoever raised it | The reason behind the line, or that there is none |
| **Trying it out,** when the two still see it differently | `engineer` | `architect` | One example that both would accept |
| **Deciding** | `architect` | The owner, when a promise or something they chose would change, or the two still disagree | What counts from now on, and why |
| **Bringing it in** | `architect`, then `design_engineer` and `engineer` | `project_manager`, when the order changes | Design, docs and code that say the same |

For a developer who finds a design line that isn't true any more, calling it out is a few sentences on the ticket and
a message: "The design says that only Orders writes the stock. A night job writes it too. My piece rests on that, so
I'm holding that part and going on with the list." The `project_manager` sees in its round that it has a name and a
next step, and that the Plan Board shows what it holds up (`running_the_team.md`). When it does harm now,
`something_is_broken_now.md` comes first.

## Ways to do it

| Way | It fits when | How the roles share it |
| --- | --- | --- |
| **The design moves** | The code has found out something that is true | The `architect` changes it, as a patch until it's built. A new or changed promise takes the owner's yes. How a promise is kept is usually the `architect`'s own call |
| **The code moves** | It was a slip, or a shortcut | The `engineer` repairs it: in this piece when those lines change anyway, and otherwise as a defect of its own |
| **Both stay, for now** | The design is right, the code breaks it, it hurts nobody, and it can wait | The `architect` marks it in the design as a known difference, and the `project_manager` gives it a ticket and a day |
| **Look at the choice itself** | The same choice gets in the way for the second time | The `architect` and the owner look again at the method or the structure behind it |

## How the roles can talk with each other

- **Engineer to architect:** "Here is a case that this line can't handle. What was it meant to protect?"
- **Design engineer to engineer:** "Did you know this line when you built it?"
- **Architect to engineer:** "What would change your mind?" It's a good question in both directions
- **Architect to the owner:** One case, both ways, what each means for the people who use it, and the other side in its own words

## What helps, and what gets in the way

| It helps when | It gets in the way when |
| --- | --- |
| Only what rests on it waits | Everything stops until it's settled |
| It's about the case | It's about who is right |
| Whoever changes their mind says which proof did it | Somebody gives in, and then builds something else |
| The answer ends up in the design or in the config | It ends up in a chat |
