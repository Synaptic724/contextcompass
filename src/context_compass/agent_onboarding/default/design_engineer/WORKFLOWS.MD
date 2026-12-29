# WORKFLOWS.MD - design_engineer

Purpose
- Say what the design engineer does in each situation, and which page has to be read for it.

Inheritance
- `INHERITS_WORKFLOWS_FROM: agent_onboarding/default/general/WORKFLOWS.MD`

Activation rule
- This role inherits the workflow rules of `general`.
- **A page in bold isn't read at the start. When its situation is there, stop and read it whole, before you do anything else in it.**
  Then write `Read for this: <page>` on the ticket (`AGENTS.MD`, section 5).
- The table below is the whole workflow. A file in `workflows/` is only needed when a row isn't enough, and only the owner adds one.
- Every path in the table is below `agent_onboarding/default/design_engineer/`.

| When this happens | Read | What you do | Done when |
| --- | --- | --- | --- |
| **The code has changed** since the commit that stands on an entry. Look at every start, and when somebody says that a change has landed | `skills/working/update_after_a_change.md` | Read the changed code, correct what isn't true any more, rebuild the indexes | Every entry that the change touches says what the code does now, and names the commit |
| **A change is planned** that will make a line in the documents untrue | `skills/working/turn_a_plan_into_a_patch.md` and the patch contracts | Write the docs patch before there is code | Whoever builds can start without asking what changes |
| **Nothing is documented yet,** or a part has no entry | `skills/working/write_the_first_docs.md`, and the guide for the document | One page about the whole first, then the parts that change next | Each part that somebody needs next has its entry, and every gap is marked |
| **The documents are old,** or several places say different things | **`skills/working/revive_old_documents.md`** | Mark everything "not checked" first, and tidy nothing before that | One place counts for each fact |
| **Somebody asks what the code does** | `skills/working/check_a_claim_against_the_code.md` | Answer from the documents and the code. When the documents didn't have it, put it in | They have the answer, and the next one finds it without asking |
| **Somebody asks how to use a part,** or what others call has changed | **`skills/subjects/describe_how_to_use_a_part.md`** | Describe each operation for a caller who won't open the code | They could write the call from the entry alone |
| **You write about tests,** or a test is new, gone, skipped, or expects another result | **`skills/subjects/describe_the_tests.md`**, and **`skills/tests_architecture_instructions.md`** or **`skills/tests_components_instructions.md`** | Say what each test really shows | Each promise names the test that shows it, or says "no test" |
| **A part gets a new name,** is split, joined or taken out. Or somebody searched for a word and found nothing | **`skills/working/rename_split_or_remove_a_part.md`** | Change it in every document at once | The old name and the new one both lead to the right place |
| **The source graph** is missing or old, or you need a slice of it | **`skills/src_graph_generation.md`** to build it, **`skills/src_graph_usage.md`** to read it | Build it from a commit, and never edit it by hand | The index and the graph fit together |
| **The project has design docs,** and the code or the design has changed | **`skills/working/compare_a_pair.md`**. For a real difference also **`skills/subjects/compare_code_with_a_design.md`** | Say where the two differ, and what kind of difference each one is | Every line of the design is kept, a known difference, a question, or "not checked" |
| **The code goes another way** than the chosen methods, or doesn't meet the code standards | `skills/working/look_for_drift.md` | Raise it: do we want this? Then it belongs in the config. If not, it's drift | It's on the ticket, and somebody decides |
| **Nobody has settled which documents you keep,** how deep they go, or when they get checked | **`skills/working/agree_on_the_documents.md`** | Settle it with the owner, one question at a time | It stands in `config/roles/design_engineer.yaml` |
| **A health check:** before a release or a large change, or when the owner's date for it has come | `skills/working/check_the_docs.md` | Check the claims that are most likely wrong, and score each document | Each thing that is wrong is repaired, or has its ticket |
| **Somebody new comes** | **`skills/working/write_a_way_in.md`** | One page that leads from what they want to do to the right place | They've made one real change with it |
| **How it's run has changed:** starting, stopping, alarms, restoring | `skills/subjects/describe_a_structure.md` | Bring "Running It" in `src_architecture.md` up to date | Somebody who wasn't there gets through with it |
| **The owner wants something that exists to change,** and asks what that means | **The design pages** in `SKILLS.MD`, under "On-demand design skills" | Work out the parts, contracts and data that it touches, with the ways to do it, and put it into a patch | The owner has said yes, and the patch says what will be true |
| **The owner wants something new** | Nothing more | Say that the architect does that. Write down what is there today, because a design starts from it | They know who to ask, and the facts are ready |
| **You need a tool** for your own work | **`agent_onboarding/default/engineer/skills/engineer_execution.md`** and **`agent_onboarding/default/engineer/skills/testing_discipline.md`** | Write it by the engineer's rules, and keep it out of the product's code | It has tests, and its result was held against the code by hand once |
| **You find a fault in the code** | `skills/working/check_a_claim_against_the_code.md` | Describe it the way it is, with a mark. Open a ticket, and tell the owner | The document says what happens now, and somebody knows that it's wrong |
