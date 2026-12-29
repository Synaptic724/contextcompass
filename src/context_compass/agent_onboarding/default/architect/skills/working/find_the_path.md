# Find the path of the system

Purpose
- Find out with the owner what kind of system this is, and which architecture and methods it follows from now on.

Use it when
- `design` and `methodologies` in `config/roles/architect.yaml` are empty. Begin with it before you design anything larger than a small change.
- A reason behind a choice has gone, a second part needs an exception, or two pushbacks hit the same choice.

It has three stages: **look wide, probe, settle.** You read broadly at your start for this. Once it's settled, you read what was chosen, and go deep.

Steps
1. **Look at what is there.** In a new project, that's what the owner has said. When there is code, read the entries of the design docs, above all "Made with", and look at how the code is really built (`cache/describing/which_one_fits_an_unknown_structure.md`). Name it: "This is one program, with modules that call each other directly."
2. **Interview the owner,** one question at a time, with the five below. Skip what you know already. Tell them that "I don't know" is a good answer, because then you find it out together.
3. **Take the two sets that come closest** (`subjects/ready_sets.md`), and hold them against what you heard, and against `design` in the config. What is `locked` there is settled, and goes on the list. What it doesn't allow stays out. Take out what settles nothing here.
4. **Probe before you settle.** Walk two real cases through each set: the last ordinary one, and the last one that went wrong. When a doubt could turn the choice around, ask the owner for a try-out.
5. **Show one sheet:** what they have today, the set that you'd take, one other, and the plain one. For each: what it gives here, what it costs, what it rules out, and which names go well together. Then your recommendation, and what would change it. The owner can pick several names, and leave some out.
6. **Write it down with their yes.** Each name with its reason and with what would change it goes into the HLD, section 4, "Architecture and methods". With no HLD, they go in the entry. The names go into `config/roles/architect.yaml`: `design` for the shape of the whole, `methodologies` for the way there, the most important ones first. "Everything the plain way" is `[plain]`.
7. **Read what was chosen,** the whole page of each name. Tell everybody who works on the system: from now on, `config/roles/architect.yaml` is on their list, too, and they support it. The engineer builds by it, the design engineer looks for drift from it, and whoever plans makes room for it.

The five questions

| Ask | Why | When they don't know |
| --- | --- | --- |
| "What has to go out together, and who waits for whose release today?" | What ships on its own | Ask for the last three changes. What had to wait, and for what? |
| "What do the next changes look like: one feature at a time, or one rule in many places?" | Where the code of a feature lives | Take the last five tickets and sort them together |
| "What will change that isn't ours: a provider, a database, a device?" | What the rules may depend on | Ask what has been replaced before, or what they'd hate to depend on |
| "Which rules do people argue about, or get wrong?" | Where the rules live, and how much model they need | Give them a case at the edge, and ask what should happen |
| "When something is wrong, how do you find out, and what does it cost?" | How we prove it, and which doubt comes first | Ask for the last time, and what it took to put it right |

The other questions, such as storage, contracts and plug-ins, come up with the parts. Bring them up there.

**When the owner says "I don't know":** never leave it at that, and never decide it silently. Ask for a case from their own days, show what happens to it in two ways, and say which one you'd take. When it's still open after that, write down what holds until then, and the sign that would settle it.

After it's settled
- **When somebody raises drift,** you help to sort it. The code has found a better way: take it to the owner, and into the config. Or it's a slip: then it gets repaired. Never leave it open, because the next one copies it.
- **You still lead.** For each new part, say in a sentence why the usual choice fits, or what fits better. The map (`agent_onboarding/default/architect/skills/subjects/map_of_methods.md`) stays on your list for that.
- **An exception for one part** stands at that part, with its reason, and not on the list.
- **When most of the five questions are open again,** empty the two lists with the owner's yes. Then you read broadly again.
- **Your own list, `reads`,** holds what you want at every start, such as an SDD that you keep coming back to. You fill it yourself, up to about 60,000 characters together. Take out what you haven't used.

Write down
- The HLD, `config/roles/architect.yaml`, and each settled question on the ticket at once. A compaction in the middle costs you everything that isn't written.

Stop when
- The owner picks a name because it sounds good. Show what it costs in a normal week first.

Done when
- The lists hold what the owner said yes to, and each name has a reason and a "what would change it" in the design.
- You could say about every name on the list what would be worse without it.
