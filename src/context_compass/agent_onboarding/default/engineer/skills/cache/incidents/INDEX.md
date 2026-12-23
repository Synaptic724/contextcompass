# incidents: what is hurting people now, and what keeps it from coming back

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/incidents/which_one_fits_how_far_a_change_should_reach.md` (2,637 tokens)
  - Put the change where the failure begins, and make it no wider than the promise needs.
  - Open it when: Something has failed, the cause is shown, and you plan what to change; or "That's the third time. Do we fix it again, or is the design wrong?"; or the same repair is needed in one place after the other; or somebody wants to split a part off, or design it again, because something failed.

## Then: how it's done

- `repair_wrong_data.md` (3,821 tokens): Repair wrong data: coding version
  - Put right what wrong data did, case by case, without undoing what people have changed since and without doing anything twice.
  - Open it when: Wrong values were stored, charged, sent or exported for a while, and people still have them; or somebody asks for one `UPDATE` on the live database; or requests got lost or ran twice while something was broken; or a backup was put back, and work from after the backup is missing or could run again.
- `security_incident.md` (2,183 tokens): Security incident: coding version
  - Close the way in, keep what shows what happened, and open again only when the right people get in and the wrong ones don't.
  - Open it when: Somebody has seen, changed or taken something that they shouldn't have, or somebody says so; or an account is in use that should be closed, such as the one of somebody who has left; or a protection was off for a while, and nobody knows who came through; or a supplier reports a weakness in something that is live, and somebody may have used it.
