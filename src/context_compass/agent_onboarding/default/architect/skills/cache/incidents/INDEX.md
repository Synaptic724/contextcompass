# incidents: what is hurting people now, and what keeps it from coming back

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/incidents/which_one_fits_how_far_a_change_should_reach.md` (4,795 tokens)
  - Put the change where the failure begins, and make it no wider than the promise needs.
  - Open it when: Something has failed, the cause is shown, and you plan what to change; or "That's the third time. Do we fix it again, or is the design wrong?"; or the same repair is needed in one place after the other; or somebody wants to split a part off, or design it again, because something failed.

## What only the developer has

`repair_wrong_data`, `security_incident`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
