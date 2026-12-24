# Take over a project

Purpose
- Get from "it's all there, just fix the export" to a first piece that reaches people, without mapping and designing everything before it.

Use it when
- The team starts in a project that has code already, or tickets from before.
- A project was running well, and only gets a team. Its section is below the steps.

Steps
1. Take harm first. Then ask who uses it. When people do, the service ticket and the rules for the live system come before any change (`team/running_loop.md`).
2. Open the plan ticket, and put three questions for the owner on it. They get them one after the other (`working/put_a_decision_to_the_owner.md`). What do you want from us first? Who else works on the code, and is something half done? What was promised, to whom, and for which day?
3. Let a developer check the ground, and change nothing. Can it be built? Do the tests run on a clean copy, and what do they show? Is this the code that people use? Which branches and uncommitted changes lie around, and whose are they? Nobody deletes or commits any of them. What nobody claims, the developer saves as a copy outside the folder, and the owner says whether it still counts. When the people who built it are gone, "When nobody knows the system" in `team/recovery_loop.md` has more.
4. Open a map ticket for the design engineer (`design-engineer-map-system.md`): the whole system on one page, and more only for the parts that the first two or three pieces touch. Old documents about the code go to it as well. When complete context docs are there already, open a health check in its place (`design-engineer-health-check.md`), only for the parts that the first pieces touch. An old design or a specification goes on a design session as it is, and the architect takes it in. Before you write that there's no design, look outside of `system_docs/` too: follow the links in the README, and look at the folders at the top of the repository.
5. From now on, every promise has its place on the plan ticket, also when only one piece is known yet. Choose the first piece with the owner: small, wanted, and going all the way to people. It shows whether building, testing, the docs and a release work here at all. When a repair is under way before there is a plan, let it go on. The questions for the owner that other skills want answered before the first piece then go on the same list, and wait until it's done.
6. Get the design back for the part that it touches, then for the parts of the next two pieces, and no more (`team/recovery_loop.md`). `design.required_before_code` says how much has to have one.
7. Sort the old tickets first, and read them later (below).
8. After this first look, tell the owner what is there, what nobody could check, what comes first, what has to happen before the first change, and which setting would change that.

When it was running well, and only gets a team
- Step 1 counts here too, and so does the look for a design in step 4. The rest is there already, so begin with the order that the project has.
- Ask whoever worked there before, for three things in writing: what comes next and why, what is half done, and what waits for the owner.
- That order goes on the plan ticket as it is, in groups: under way, next, waiting for something, and someday. The owner sees it once, and changes what they want.
- What is under way goes on the way it began. It gets the team's form with its next piece.
- From then on, only the order on the plan ticket counts. The old list says at the top where it went, and nobody keeps one beside it.

The old tickets
- Sort them by title and last comment: somebody can't do what they were promised, somebody waits for it, it's done already (a developer looks), it's the same as another one, nobody understands it, or it's a wish. The owner gets these groups with a recommendation for each, and not sixty tickets.
- A ticket isn't true because it's there, and it isn't dead because it's old. When nobody understands one, ask whoever wrote it, once. Otherwise a developer tries it once. Then close it with "couldn't be seen any more", and with what would open it again.
- Each one that you close says how it ended: done, the same as another one, not wanted, or not seen any more. When two become one, both people stay on it. Closing one tells everybody who wrote on it or watches the project, in the name of the account that does it, so get the owner's yes for the whole list first. Then close them one after the other, at least a second apart, with GitHub's own reason (completed, not planned or duplicate), and never delete one: a closed ticket can be opened again, a deleted one can't.
- The others keep their form. When one is next, it gets a design ticket that links to it.

Write down
- The first piece, the map and what the owner answered: on the plan ticket. The groups of old tickets stay there until each one has its place.

Stop when
- Somebody wants to tidy up or redesign all of it first. Say what that would hold up and what it costs. The owner decides.

Done when
- The owner's first piece is with a developer.
- Every old ticket is closed, or has its place in the order.
