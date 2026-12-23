# Which one fits: Should history or current state govern the next change?

Purpose
- Helps you choose, part by part, which record decides the next change: the current rows, or the history of accepted changes.

Use it when
- A balance, a schedule or an entitlement can disagree with the record of its changes, and nobody has said which one wins.
- The owner asks for a full history, an audit trail or event sourcing.
- History tables, "as of" reports or a job that reconciles a balance keep growing around one part.
- A design or a plan stores events, and it isn't clear whether they decide anything.

The options
- **Current-state tables with an audit log** (the plain way). The committed rows decide. Each change writes an audit row in the same transaction.
- **Event sourcing.** The ordered record of accepted events decides. Current state is rebuilt from it.
- **A mix.** Most parts keep current state. One bounded part, such as a ledger, is event-sourced. The two hand work over to each other in an agreed way.

To see what a system has now, ask which record can recreate the others. That one decides, and the others are replaceable. Published events, a message broker and an outbox (outside work that is stored with a change and sent later) prove nothing. They go with every option.

Ask first

Settle the hard limits before the preferences. Three things can rule event sourcing out for a part: a duty to delete, a rule that spans many records, and a team that can't restore it.

| Ask | When the answer is | It points to |
| --- | --- | --- |
| The balance and its list of changes disagree. Which one decides what happens next? | The balance. The list explains it | Current state with an audit log. Agree how a difference gets repaired |
| | The complete list. The balance can be thrown away and rebuilt | Event sourcing for that part, or a table of movements that the balance is built from |
| Which question about the past did you really have to answer? How often does it come back? | Who changed it, when, through which channel, from what to what | An audit log in the same transaction. Check every writer, imports included |
| | What we owed on a past date, what a report said then, what later evidence changed | Both can answer it when they keep the same dated facts. Event sourcing earns its upkeep when people ask often and rely on the rebuilt answer |
| What does "as of March" mean: what we knew then, what we now know about March, or the exact statement we sent? | Any of these | No choice yet. Under every option, store when a fact took effect and when it was recorded. Keep the statement itself, or everything it takes to reproduce it |
| Which rules have to hold at the instant of a write, and which records do they need? | They span many records, such as two trips that want the same van | One guard in the write transaction. Current state does that directly. Event sourcing needs one stream (the ordered events of one thing) that holds everything the rule needs, or a claim that is saved in the same transaction as the events |
| | Each one needs the history of one thing, such as one account | One stream for each account can work. A transfer between two accounts still needs one transaction |
| What may be kept, what may have to be removed, and what can be linked to a person? | Only neutral references and harmless facts, inside an approved retention plan | A history that is never edited can qualify, if its copies and its access are controlled |
| | Something has to disappear from every copy, and no deletion design is proven | Current state with a narrow audit log. Or promise less history before you choose |
| Which old reports and old records still have to work after a release or a restore? | Old facts are still needed | No choice yet. Release code that reads old and new forms first, and prove a recovery on old data. Event sourcing carries this duty for as long as it keeps the events |
| Who will rebuild views, check the history and settle outside work that was cut off halfway? | Someone with a name, who has practiced it in the real environment | A bounded event-sourced part can be run, if the other answers favor it |
| | A small team that has no room for it | Current state with a targeted audit log, unless a binding requirement pays for the extra work |

When you still aren't sure, take the plain way with a complete audit log from the first release. History that nobody recorded can't be recovered later, and a well-kept log can still become events.

Some needs are the same under every option, so they don't count for any of them:
- "Refund due" isn't "refund paid". Only the provider can confirm the second one.
- After a lost reply, nobody knows what happened. Repeat the request only under its original key, and only while the provider still recognizes that key. After that, try again only when the provider confirms that the first one didn't go through, and no longer can.
- A restored backup has forgotten what was decided and paid after it was made. Hold outside work back until it has been checked against the provider's records.

Where each one works best

**Current-state tables with an audit log**
- Best when the rules are about today's facts, and the questions about the past are specific: who canceled this, through which channel, what changed.
- It needs one restricted write path. Every change records who, when, why, and the values before and after. Imports and authorized corrections use the same path.
- A good log keeps the reason, the earlier belief and the corrected date. It then answers most questions about the past.
- For money, add a table of movements that only grows, and check the balance against it. That is a small step toward event sourcing, for one part.
- It fails quietly when an admin job, an import or an emergency repair goes around the log. The rows are right, and the past is incomplete.
- It stops fitting when the log gets richer and richer, and report after report has to rebuild the past from it.

**Event sourcing**
- Best when the history itself is the business record. Someone has to establish again and again what was accepted in which order, or what was known at a cutoff. Or a correction must leave the earlier answer standing. Or new views need the same old facts.
- Signs: a balance that is reconciled against its movements over and over, disputes that are settled by rebuilding old positions by hand, several views that need the same history.
- Every movement needs a meaning that can be kept for years.
- It doesn't fit when people need only the current balance, and an explanation now and then. An audit log gives them the same with less machinery.
- It doesn't bring back what the system never saw or accepted. No way of storing does.
- Size and traffic are no reason for it by themselves.

**A mix**
- Best when one bounded part has those needs, and the rest decides on today's facts.
- The team still owns old event formats, rebuilds and reconciliation for that one part.
- The handover has to survive repeats, late answers and messages in the wrong order. Work that is stuck between the two sides needs one owner.
- It doesn't fit when the business never needs the movements rebuilt. The border between the two styles then costs more than it gives.
- A payment provider that joins later isn't a reason by itself. The provider's records and a plain ledger table may already answer every question.

What each one costs

Judge them at the same strength: the same guarded write, the same period of history, the same care with outside work. A careless audit log always loses, and that proves nothing.

| | Current state with an audit log | Event sourcing | A mix |
| --- | --- | --- | --- |
| Upkeep | Familiar tables. More questions about the past mean a richer log and more code that rebuilds from it | Old event formats, the code that interprets them and the views each live on | Two styles to know, and a contract between them |
| Tests | The row and its audit row after a success, a refusal and a crash, at every entry point | What a command accepts after given events, and what a replay gives. Also conflicts, old formats, corrections, and a rebuild that sends nothing | Both, plus the handover: repeats, late answers, a ledger that can't be reached |
| How complete the past is | As complete as the log's coverage | Complete for what was accepted. Who read something, what was refused and what happened outside need their own log | Decide which side answers which question |
| Reading and writing | Direct reads. One more write for each change | A command loads its stream. Lists need a projection (a view built to answer one question), and a rebuild reads everything that was kept | Direct for most parts. Measure the ledger by itself |
| Many writers | Waiting follows the shared row. A narrow claim protects a shared thing | Separate streams don't disturb each other. A busy one conflicts often | Work that crosses the border waits when messages pile up |
| Personal data | Rows can be changed and removed. The log, exports and backups are copies too | Needs a deletion design first. A rebuild can bring data back from an old copy | Keep personal details out of the ledger. Check what its references can be linked to |
| After a restore | Check the rows, the log and the open work | The same, plus gaps in every stream, the snapshots and every view | Both sides and the provider can stand at three different moments |
| Team and time | The least that is new | A lasting duty to stay readable and recoverable. It pays back when the history is used again and again | The same duty for a smaller part, plus the border |

What combines, and what clashes

Goes with every option:
- A projection, and with it CQRS (separate models for reading and writing). What people read from is a choice of its own.
- An outbox for outside work. Rebuilding a view must never send anything.
- A version check, which refuses a change that was decided on old data, and an idempotency key, one identifier for a request and all its retries. Look for the key first. Only then treat an old version as a conflict.

Goes with event sourcing only:
- A snapshot, a saved state that makes loading faster. It has to name its stream, its position and the version of the code that made it. The full history stays the fallback.

Clashes:
- **A history that is never edited, and a duty to delete.** Settle it before the first event or audit column is stored. An event that says "stop showing this" erases nothing.
- **Today's rules, and a replay.** Check rules when a request arrives. Store the terms that were accepted, such as the price or the cutoff, so that new defaults don't change the past.
- **A report across several streams, and version numbers.** A version orders the events of one stream only. A transfer belongs in the report with both sides or with neither. An audit log over many rows has the same problem. When no shared cutoff can be proven, say what each part covers.
- **Two records that both decide.** Keep one effective writer, also in the middle of a switch.
- **A payment, and a thing that is gone.** In a mix, the ledger can't give someone a seat that was sold to someone else. The part that owns the seat decides, in its own transaction. A payment that comes too late becomes one amount to settle, however often it is reported.

What would change the answer

| You have | Change it when | Show this first |
| --- | --- | --- |
| Current state with an audit log | People routinely need many records together as they were at a past moment. Or the log can't rebuild corrections that new decisions rely on | Try a better log on the exact questions. If you still switch, convert only facts with proven coverage, start from a verified opening state, and name the gaps before it |
| A ledger table beside a balance | The two keep drifting apart, several views of the past rely on the same facts, and the team can run a recovery | The same corrections, cutoffs and provider answers, tried against a complete audit log |
| Event sourcing | Nobody questions the past any more. Or an audited table answers the real questions. Or keeping old events readable costs more than the history gives | One new deciding record from an agreed moment, checked against the full history. One owner for every write and every open obligation. The old record stays readable for as long as that was promised |
| Events that guard a shared rule | The rule can't be enforced across the streams. Or a privacy promise conflicts with what the store has to keep | The conflicting facts in one protected transaction, a narrower scope, or current state with a fitting log |
| No snapshot and no extra view | Loading is measurably slow, or one question replays everything again and again | The full replay and the shortcut give the same answer, and accept the same next request |

Write the choice for each part into its design entry. The project manager copies it to the design ticket. The reasons, and what would reverse it, belong in the HLD.

Then open
- `cache/storage/event_sourcing.md` - when a part becomes event-sourced, also in a mix
- `cache/storage/enterprise.md` (architect) - when a part keeps current state, and you choose where its rules live
- `cache/storage/audit_log.md` (developer) - to save a change and its audit row in one transaction
- `cache/storage/unit_of_work.md` (developer) - the same, when one operation changes many objects
- `cache/storage/which_one_fits_separate_reads_and_writes.md` - when readers may need their own model
- `cache/failure/transactional_outbox.md` and `cache/failure/idempotency_keys.md` (developer) - for outside work and repeats, under every option
- `cache/data/schema_evolution.md` - to change ordinary tables while the system runs, also on a move back to current state. It doesn't cover changed events
- `subjects/record_a_decision.md` (architect) - to write down the choice and what would reverse it
