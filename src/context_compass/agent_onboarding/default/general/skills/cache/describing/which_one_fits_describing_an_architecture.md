# Which one fits: how should a team describe its architecture, and how much should it write?

Purpose
- Helps you pick the lightest description that still lets the next reader decide correctly

Use it when
- A design is about to be written down, and nobody has chosen the shape of the description
- Readers give different answers about where a change belongs, what runs separately or what fails together
- A handoff, an audit, a second team or a second environment is coming
- A description exists, but nobody opens it, or it keeps falling behind
- The owner names C4, arc42 or ISO/IEC/IEEE 42010, and you have to say what that brings and what it leaves out

The options
- **A maintained brief, the plain way.** It states the scope and the few responsibilities and promises that matter, and links each one to its decision and its check. It has a sketch or a short trace only where that answers a question
- **C4.** A system context diagram and a container diagram give the orientation. A component, dynamic, deployment or landscape diagram follows where a question needs one
- **Views and viewpoints, as in ISO/IEC/IEEE 42010.** You start from the stakeholders and their concerns. A viewpoint says what one kind of view shows and how to read it. You also record how named elements in different views relate
- **arc42.** One tailored set of sections gives context, strategy, structure, runtime, deployment, decisions, quality and risks each a known place. Views are drawn or linked where a reader needs them

The description goes into the HLD and the SDDs, whichever you choose. It doesn't replace them.

Ask first

| Ask | The answer | It points to |
| --- | --- | --- |
| Who opens the description, and which decision can't they make today? | A developer needs the owner of one operation, or the reason for one rule | A brief with ownership, reasons and links to the checks |
| | People disagree about the scope, the running programs or where they run | C4. Draw the context and container diagrams first, then only the zoom or the deployment diagram that the question needs |
| What goes wrong when a reader follows a plausible but wrong reading? | Protected data gets out, or a wrong action commits | Start from the concern of the person it would hurt. Add the access view, the guarded sequence or the link between views that would show the mistake |
| | A short conversation fixes it, and it stays inside one module | A brief or one small diagram. Code and tests hold the rest |
| Do different readers need different answers about the same thing? | Yes. Developers ask about dependencies, operators about failover, a privacy reviewer about readers and logs | Separate viewpoints, with the shared parts linked by name |
| | No. They only can't find the answers that exist | arc42 or a short index. Don't make another copy of the diagrams |
| How often do separately owned parts or environments change? | Often, and a dependency may be true for one site or one release only | A version and a scope on every view, and a check at each point where two views join |
| | One team changes and releases everything together | One small shared description. Add a deployment description if recovery differs between environments |
| Is conformance to 42010 required? Which edition, and for what? | Yes, it is binding | Get the text of the standard, and check the agreed scope against it. Any shape that carries the required information will do |
| | No. The reader wants a few concerns covered, without contradictions | Borrow the ideas as far as they help, together with C4 or arc42 |
| Who updates it when a promise changes? | Every area has an owner, and changes are checked against the design | Keep the views close to that check, with one current statement of each rule |
| | Nobody | Cut it down to facts that somebody can keep true. If a binding rule needs more, find the owner first |

When two options answer the same questions, take the one that costs less to keep true.

Where each one works best

| Option | Works best when | Falls short when |
| --- | --- | --- |
| **Brief** | The team is small and stable, the boundary is narrow, and there are few decisions to remember. A likely change can be judged without working out the order of events from the code | A short sentence allows several readings. "All refunds go through Orders" can say who owns refunds, what a module imports, or what runs when the payment provider calls back. It also falls short when the reader can't ask the writer. Agents that lose their memory never can, so a brief for them has to explain itself |
| **C4** | New readers keep disagreeing about what is inside the system, what runs separately and where code goes | The question is who may read something, in which order things fail, or why it is like this. A line to a database doesn't say who may read a field in it. A diagram of one flow needs its error paths and rules beside it |
| **42010 views** | Several stakeholders follow different concerns through the same parts, or separate teams each keep a part of one system. A broken promise is costly or regulated, and readers can't ask the writers | One small team would gain more from a handful of concrete rules with tests |
| **arc42** | After a handoff, people keep asking where the reasons, constraints, quality goals or risks are | Headings get filled because they are there, and the same explanation turns up at several levels. A heading doesn't say which concern a view answers, or whether two views have the same scope |

When operators ask what fails together, and developers ask what may depend on what, keep dependencies, running interactions and placement in separate views. C4 can carry them while the recurring questions are few.

What each one costs

| | Brief | C4 | 42010 views | arc42 |
| --- | --- | --- | --- | --- |
| **To start** | The least. It can support the first change | Little. Two diagrams settle the first questions about scope | The most. Concerns, viewpoints and links come first. This can show gaps before there is code | Little when the material exists. A full text for many readers takes longer than a few views |
| **To keep true** | One quick edit, while the scope is small | Names copied by hand drift apart between diagrams | The links between views need upkeep, and each needs an owner | Stale sections have to go. A decision that stands in two sections starts to compete with itself |
| **When it grows** | It gets dense as unrelated questions pile up | A deployment diagram can show a new site or more copies without redrawing the rest. Draw one only for a real difference | The coordination grows with every owner and every variant | Copies grow with every site and every variant |
| **For testing** | It links each promise to its check. Paths across several modules are easy to miss | It suggests flows and environments to test. The structure alone leaves out what goes wrong | A concern can be followed to a named check. Views that agree with each other still prove nothing about the running system | Scenarios get a home. That adds little when no scenario points to evidence |
| **For speed and load** | The critical path and its measure can stand in it. A busy path hides in prose | A dynamic diagram shows repeated remote calls, but not which of them take the time | It ties a slow interaction to its environment and test conditions | A scenario stands with its measure, linked to its runtime and deployment |
| **For protected data** | One access rule and its tests can be enough. A path through several parts may go unmentioned | It shows outside systems and stores. Who may read what needs a view of its own | It follows the data, its readers and its logs through the views. The description itself may need restricted access | The rule stands in one place, and other sections refer to it |
| **At a handoff** | It works while the reader knows the field and can ask | It orients well. Reasons and promises have to be added | It leads each reviewer from a concern to its evidence | It is a shared index for mixed readers, as long as the links are current |

None of them changes how the system behaves, and none of them measures anything.

How much is enough, whichever you choose:
- Start with the next costly decision, and write what it needs
- Keep the context and the responsibilities when somebody has to know where an operation belongs
- Add a trace of a failure or a race where the order matters, such as a refund that arrives while the parcel is being packed
- Add a deployment view for an environment when a rollout, a second copy or a provider connection there changes an answer
- Add an access view when people have to check the data, the permitted readers, the purpose and the logs together
- Stop when leaving a detail out can't hide a costly mistake, and can't keep a reader from the evidence
- When two views repeat a fact, keep it in one place, or say how the copies are kept the same
- For a small team, one page can hold several views. Several teams do better with one shared description and a limited one for each team than with every fact in every document

What combines, and what clashes
- **C4 inside arc42.** The context diagram goes into Context and Scope, container and component diagrams into the Building Block View, dynamic diagrams into the Runtime View, and deployment diagrams into the Deployment View
- **C4 inside 42010 views.** Each type of diagram serves as a viewpoint. Add the concern it answers, its scope and its conventions, and name the links between the views
- **arc42 with 42010.** arc42's headings don't show the viewpoints, which view answers which concern, or how the views relate. Add a short section for the viewpoints and a list of the links
- **C4 with a few structural and behavioral views.** The views add what C4 lacks: what each connection guarantees, which uses are allowed, and who leads each module
- **Any of them with decision records, quality scenarios and checks against the code.** None of them replaces those
- **Clash: two official copies of one current fact.** One statement, a short index and a checked link between views cost less than two copies
- **Clash: a claim of conformance without the check.** 42010's words, or arc42's filled sections, don't show conformance. Every requirement that applies has to be met and shown
- **Clash: 42010 views with a team that keeps no documents outside the code**
- **Clash: every view written before anything is built, in a project that releases often.** 42010 doesn't ask for that. Write the views that the next decisions need
- **Not a clash: two views that disagree because they describe different times or places,** such as production now and a second site that is planned. Give each a scope and a status. Two current views that name different owners for the same data do need repair. Look at the agreed design, the release and the configuration before you decide which one is wrong. A trace shows how the system ran. Only a recorded decision shows that somebody wanted it so

What would change the answer
- **From a brief to C4.** Readers keep taking modules for running programs, or a review can't tell which systems are outside. Draw the context and container diagrams, and see whether they settle the actual disagreement before you draw more levels
- **From C4 to views for each concern.** Reviews keep missing access rules, the order of errors, or who is responsible at an interface, although the diagrams are right. Follow the missing concern through the views, and test them with a contradiction that you know about
- **From a lean description to arc42.** After a handoff, or with several environments, constraints, risks and reasons are hard to find. Let a new reader find and use them for one real change. Reuse the views and records that exist
- **From informal to formal 42010.** A binding requirement names an edition and a scope, and you have its text. Several views and a list of stakeholders aren't enough
- **To less.** Readers decide likely changes correctly with fewer views, or sections keep falling behind because they copy facts. Remove the copies or link to the one statement. Keep the link where another view still needs it

Then open
- `cache/describing/c4.md` for C4 (architect, design engineer)
- `cache/describing/architecture_description.md` for 42010 views and for arc42 (architect, design engineer)
- `cache/describing/structural_and_behavioral_views.md` when a promise depends on what runs, what waits and what can arrive twice, or when the owner names 4+1 or Views and Beyond (architect, design engineer)
- For a brief, no big skill is needed. `subjects/draw_the_views_that_matter.md` helps the architect to choose the one or two views in it, and `subjects/describe_a_structure.md` helps the design engineer to word it
- `cache/describing/which_one_fits_recording_a_decision.md` for where the reasons go
- `cache/describing/design_models_and_patches.md` to keep the description true when the design changes (architect, design engineer)
- `cache/judging/which_one_fits_checking_design_conformance.md` to check the code against it
