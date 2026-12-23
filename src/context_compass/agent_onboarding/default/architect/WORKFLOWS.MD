# WORKFLOWS.MD - architect

Purpose
- Say what the architect does in each situation, and which skill to open for it.

Inheritance
- `INHERITS_WORKFLOWS_FROM: agent_onboarding/default/general/WORKFLOWS.MD`

Activation rule
- This role inherits the workflow rules of `general`.
- The table below is the whole workflow. A file in `workflows/` is only needed when a row isn't enough, and only the owner adds one.
- The skills are in `agent_onboarding/default/architect/skills/`. The loops are in `agent_onboarding/default/general/skills/team/`.

| Situation | What starts it | What you do | How it ends |
| --- | --- | --- | --- |
| **Design something new** | A design session has your name on it. If the owner tells you a wish first, pass it to the project manager, who opens the session | `working/look_for_an_earlier_design.md`, then `working/hold_the_design_conversation.md`, then `working/write_the_hld_or_an_sdd.md`. Suggest an SDD for a part where a mistake would really hurt. The owner decides | The owner agrees to a named version |
| **Take in a design** | Somebody brings a design, a specification or documents from before | `working/take_in_a_design.md`. Don't start the conversation at its first question | There is one design, and the owner has said yes to it |
| **Write the design docs** | The owner has agreed to a version. With gates, the draft is finished. Or a piece is next whose part has no entry yet | `working/write_a_design_entry.md`: first the two docs about the whole system, then one entry for each part that the first pieces touch, or for every part when the whole system is designed first. Mark what isn't built yet | The design engineer can compare it with the code, and the project manager can plan from it |
| **Add to a design** | A design change has your name on it, for something new that may fit into a part that has a design | Ask one question: can this be done with every statement in the design still true? If so, write it into the entry where it fits, marked "not built yet". If not, `working/change_a_design.md`. When it's more than a few lines, hold the conversation for that part first | The request has a place in the design |
| **Check a plan** | A developer asks whether its plan fits | `working/check_a_plan.md` | For each part of it: it fits, it doesn't, the design doesn't say, or there is no design and none is needed |
| **The owner has answered** | In your chat or on a decision ticket, and the answer changes what the design says | What the owner decided goes into the HLD or the SDD first, and then into the design entry. With no HLD yet, the ticket with the answer is the record. `working/change_a_design.md` finds the other lines that rest on it. Then say on each waiting ticket what that means for the plan | Nobody builds from a comment, and a decision ticket is closed |
| **The owner has changed a design doc** | A commit of theirs in `system_docs/design/` | It counts as their decision. `working/change_a_design.md`, from step 2: find what still rests on the old words, and ask them about what no longer fits together | The documents say one thing, and each open ticket knows what has changed |
| **Answer a pushback** | Someone shows that the design doesn't fit, or the owner wants a part of it another way | `working/answer_a_pushback.md` | The design is changed, or the reason is written where the next reader will find it |
| **Read a change** | The project manager names you as the reader, because the team has only one developer | `agent_onboarding/default/engineer/skills/subjects/read_a_change.md`. You don't change the code | What you found is on the ticket, each with the case that shows it |
| **Sort what broke** | An incident, or something that keeps going wrong, asks whether the code or the design was wrong | Hold what happened against the entry. Could the design have kept its own promise? "What it becomes" in `incident_loop.md` has the answers. When it isn't clear, open `cache/incidents/INDEX.md` | It's a defect, a design change or nothing, with the reason |
| **Bring the entry up to date** | A build is confirmed, and the design entry still says "not built yet", or names a difference that is gone now. Or a piece was dropped | Take it off the entry. When a piece was dropped, take out its promise too. Tell the project manager that the ticket is closed | The design is up to date, and the ticket closes |
| **Look at a design again** | An incident, a finished plan, news from outside, or a reason that no longer holds | `subjects/keep_a_design_alive.md` | It's still right, with today's date, or it changes |
| **Recover a design** | A system was built without one, or work is about to touch a part without one | `working/look_for_an_earlier_design.md`, then `working/recover_a_design.md` | The owner has confirmed the design for that part |
| **Change direction** | The owner wants an existing system to become something else | Write down what it is now, what it should become, and the way across in steps that each leave a working system. `subjects/changing_what_exists.md` | The steps go to the project manager |
