# Test a model's answers: planning version

Purpose
- Line up the cases, the people who judge them and the comparison, so that no change to a model's answers goes out on a feeling.

Use it when
- Somebody wants to change a model's instructions "just a bit", and release that today.
- Real cases are needed, and nobody knows who collects them, or who can say which answer is right.
- A customer has sent in a bad answer of the model, and asks whether that's fixed.

Don't use it when
- The model is telling people something wrong right now, and they act on it, such as a price or a rule. `team_onboarding/default/software_development/general/team/incident_loop.md` comes first. What becomes of everybody who relied on it is in `cache/incidents/repair_wrong_data.md`.
- Somebody only tries out an idea, and nobody decides anything by it yet. Trying it by hand is enough for now.
- The plan for the whole thing is still missing: the bar, the rounds, the end. Open `cache/language_models/a_language_model_inside.md` first.

The rules that make it what it is
- **Nothing goes out without a comparison** with the version that is live, on the same cases. A model's answers differ each time, so one good try in the chat shows nothing. A sentence that repairs one answer can spoil three others.
- **The verdict comes from a person who knows the subject,** and not from whoever wrote the instructions. When two such people disagree, the rule is still open, and that's a question for the architect.
- **Every bad answer that comes in becomes a case,** or somebody writes down why not.
- **The set belongs to one person.** Otherwise cases disappear when they fail, and nobody adds new ones.

How to run it with this team

| Who | What |
| --- | --- |
| Whoever talks to customers | Brings real inputs and bad answers, as they came in |
| The owner, or a person they name | Gives the verdicts. Accepts what got worse |
| Developer | Builds the checks, and runs both versions |
| Another agent | Reads the answers that changed, also those that count as better |
| You | See that the set has its person, and that the release ticket shows old and new, what got worse, and who accepted that |

- **The verdicts are the narrow place.** Ask early, and bring the answers in small portions.
- **After the release,** put a line in the calendar on the service ticket: somebody reads a sample every week. An agent does that only while its session is open, so name a person for the weeks without one.

Watch for
- "It looks better to me."
- Personal details in real inputs. Take out what isn't needed. What a law asks for isn't covered here, so ask the owner before anybody collects them.
- The model and the instructions were both changed before anybody compared. Then nobody knows which of them it was.

Done when
- Each verdict has the name of whoever gave it.
- The release ticket shows old against new.
- The weekly sample has a day, and somebody who reads it.

Then open
- `cache/language_models/change_the_model.md` when the model itself changes.
- `working/put_a_decision_to_the_owner.md` when something got worse, and somebody has to accept that.
- `cache/running/did_it_help.md` to see whether it has helped anybody.
