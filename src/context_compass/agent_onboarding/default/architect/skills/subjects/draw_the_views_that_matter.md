# Draw only the views that matter: design version

Purpose
- Pick the few pictures and tables that would show a costly mistake, and leave out the rest.

Use it when
- A sentence or a table can't answer a reader's question, or a picture raises more questions than it answers.
- Readers disagree about what's inside the system, what runs on its own, or where a change belongs.
- A promise depends on the order of events, or on what fails together.
- Somebody has to check who may see which data.

Don't use it when
- A sentence or a table of responsibilities answers it. A small system with few decisions, kept by one stable team, may need no more.
- A misreading is cheap to fix and stays inside one part. The code and its tests hold that detail.
- Nobody will keep the view true. Cut down to what somebody can maintain.

Ask first
- Who opens this, and what can't they decide today?
- What does it cost when they read it in a way that's plausible and wrong? If that's cheap, don't draw it.
- Do readers need different answers? A maintainer asks what may depend on what. Support asks what fails together. A privacy reviewer asks who reads what. Those are separate views.
- Does the answer differ by place or by release? Then each view says which one it shows.
- Who changes the view when the promise changes?

What it costs
- Each view is one more thing to keep true. A fact that's copied into two views drifts. Keep it in one, or write down how the two get compared.
- Stop when one more view wouldn't change a decision.

How it shapes the parts

Sort every element before you draw it:
- **Container** (C4's word, nothing to do with Docker): a program that has to run, or a store that has to hold data, for the system to work. Ask: "If this stopped, what would stop working?" Two programs from the same code and the same release are two containers.
- **Component:** related behavior behind an interface, inside one container. A folder such as `utils` isn't one. If the same code works in two containers, draw it in both, with the job it does there.
- **Library:** code inside a container. It gets no box of its own.
- **Outside system:** somebody else builds and runs it, and you only call it. A hosted database is still your container when the tables in it are yours.
- **Copies, machines and load balancers:** only in a deployment view.

Rules
- **One kind of fact in one view.** Parts of the code, programs that run and machines are three different things. One part can work in two programs, and one program can run in three copies. In a mixed picture, nobody can tell whether a line is an import, a call or a network connection.
- **Where a flow carries a promise, draw what goes wrong.** Show the refusal, the answer that doesn't come, the event that comes twice and the stop between two steps. The good path alone says nothing about any of them.
- **Each line goes one way and says why.** "Looks up the delivery address" tells a reader what the system wants. "Uses" hides it. When each side starts something, draw two lines. Between containers, add the protocol.
- **One name for one thing.** List each element once with its kind, and use that name in every view.
- **Each view has a title with its scope, a version and a key.** A deployment view also names its environment.
- **A view shows what's meant, not what runs.** When a wrong answer would be costly, name the test, log or setting that would prove it.

Steps
1. Write down each reader's question, and the costly misreading. Cross out what a sentence answers.
2. List the elements. Look at what gets started and what stores data, and don't forget apps on people's own devices. For each line, ask which program really starts it. Lines drawn from memory are the most common mistake.
3. Draw the context, and read it with the owner. Their questions find the missing lines.
4. Draw the containers, and then only the views that are left on your list.
5. Hold the views against each other:
   - Each step in a runtime view uses an element and a line from a structure view. If it doesn't, the line is missing or the scenario is wrong.
   - Each line in the context that touches your system ends at a container. No container talks to an outside system that the context doesn't show.
   - Each box in a deployment view is a copy of a container, or something that supports one.
   - When a program runs in two copies, a check in the memory of one protects nothing. The runtime view has to put the guard in something that both share.
   - Each row in a data table names a part from the pictures. If a step reads protected data around that part, one of the two is wrong.
6. Write down who keeps each view, and which change makes them open it.

What to write in the design

Start with the first two. They answer most questions, and seldom change. Add a deployment view for each environment that matters. The others need a question that keeps coming back, or a promise. Views of the whole system go in the HLD, and views of one part in its SDD.

| The question | The view | A mistake it shows | What it can't show |
| --- | --- | --- | --- |
| Who uses it, what does it need from outside, and where does our responsibility end? | **System context:** people, the system, outside systems, no technology. Add a table of what crosses the border when privacy matters | An outside party that nobody planned for | What happens inside |
| What runs, and where is the data? | **Containers.** Add a table: what each one does, what starts it, and what stops when it stops | Two programs taken for one | Order, copies, failures |
| Which part owns this, and who may call whom? | **Components** of one container, with a table of what each owns and may use | A second writer of the same data | Which allowed calls really happen, and when |
| What happens in which order, and what if a step fails? | **Runtime view** (C4: dynamic diagram) of one scenario, with numbered steps | Work that gets lost, or done twice | What really happened |
| Where does it run, and what fails together? | **Deployment view:** copies, machines, load balancers | A guard in the memory of one copy | Which release each copy runs, unless the key says so |
| Who may see which data, and is it logged? | **A table:** the data, who reads it and why, which part owns it, what logs it | A read that goes around the log | Whether the code keeps to it |

Don't force the rest into a view. States belong in a state machine, goals in scenarios, and reasons in decision records.

What to look for in a plan
- It uses a line that no view has. Either the view lacks it, or the plan breaks the design.
- It adds a program, a data store or an outside system, and no view changes with it.
- It keeps a guard in memory, and the deployment view shows more than one copy.

Watch for
- Two views that disagree. They may show two releases or two places, and both be right. If both are current and name different owners for the same data, look at the agreed design and at what was released before you decide which one to fix.
- One box for each site, when the sites share their stock. Readers take it for two separate stocks. Show the one owner that both use.
- Two systems with no line between them, where readers expect one. Say that they don't talk to each other, and what that means for people.
- Class diagrams drawn by hand. Generate them when somebody asks.
- A view whose question is gone. Delete it.

Example

```text
Runtime view: a customer cancels an order
Scope: the shop's containers. Version: first release
Key: numbers give the order. An x says what happens when that step goes wrong.

1   Customer -> Web app: cancels the order (HTTPS)
2   Web app -> Database: saves the cancellation and its event together (SQL)
2x    Already packed: nothing is saved, and the customer sees how to return it
3   Worker -> Database: reads the event (SQL)
3x    The worker is down: the refund waits, and an alert goes out in 15 minutes
4   Worker -> Payment provider: asks for the refund (HTTPS)
4x    No answer: it may have worked, so ask the provider before trying again
```

Without the three x lines it looks finished, although nobody has decided what happens to a packed order, a stopped worker or a lost answer.

Done when
- Somebody who didn't draw it answers the question from the view alone.
- Each flow that carries a promise shows its refusal, and a late or repeated step.
- Step 5 finds nothing.
- Each view has a keeper, and a decision that would go wrong without it.

Then open
- `cache/describing/c4.md` to draw the context, containers, components and deployment properly.
- `cache/describing/structural_and_behavioral_views.md` when you have to keep what depends on what apart from what happens when.
- `cache/describing/state_machines.md` when the question is about states.
- `cache/describing/architecture_description.md` when several teams or many kinds of readers need views that fit together.
- `cache/describing/which_one_fits_describing_an_architecture.md` when it's about the whole description, not one picture.
- `subjects/what_happens_when_it_fails.md` when an x has no answer yet.
