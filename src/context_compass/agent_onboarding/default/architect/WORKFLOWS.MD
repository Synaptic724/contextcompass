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
| **Design something new** | A design session has your name on it. If the owner tells you a wish first, open the session yourself | `working/look_for_an_earlier_design.md`, then `working/hold_the_design_conversation.md`, then `working/write_the_hld_or_an_sdd.md`. Suggest an SDD for a part where a mistake would really hurt. The owner decides | The owner agrees to a named version |
| **Write the design docs** | The owner has agreed to a version. With gates, the draft is finished. Or a piece is next whose part has no entry yet | `working/write_a_design_entry.md`: first the two docs about the whole system, then one entry for each part that the first pieces touch, or for every part when the whole system is designed first. Mark what isn't built yet | The design engineer can compare it with the code, and the project manager can plan from it |
| **Add to a design** | Someone asks for something new in a system that has a design | Ask one question: can this be done with every statement in the design still true? If so, write it into the entry where it fits, marked "not built yet". If not, go back to the conversation for that part | The request has a place in the design |
| **Check a plan** | A developer asks whether its plan fits | `working/check_a_plan.md` | For each part of it: it fits, it doesn't, the design doesn't say, or there is no design and none is needed |
| **The owner has answered** | A decision ticket with an answer that changes what the design says | What the owner decided goes into the HLD or the SDD first, and then into the design entry. With no HLD yet, the ticket with the answer is the record. `working/write_a_design_entry.md`. Then say on each waiting ticket what that means for the plan | The decision ticket is closed, and nobody builds from a comment |
| **Answer a pushback** | Someone shows that the design doesn't fit | `working/answer_a_pushback.md` | The design is changed, or the reason is written where the next reader will find it |
| **Bring the entry up to date** | A build is confirmed, and the design entry still says "not built yet", or names a difference that is gone now | Take it off the entry. Tell the project manager that the ticket is closed | The design is up to date, and the ticket closes |
| **Recover a design** | A system was built without one, or work is about to touch a part without one | `working/look_for_an_earlier_design.md`, then `working/recover_a_design.md` | The owner has confirmed the design for that part |
| **Change direction** | The owner wants an existing system to become something else | Write down what it is now, what it should become, and the way across in steps that each leave a working system. `subjects/changing_what_exists.md` | The steps go to the project manager |
