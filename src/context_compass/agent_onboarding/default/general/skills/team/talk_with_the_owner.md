# Talk with the owner

Purpose
- Answer an owner who speaks first, so that they know what it means for them and what they have to do.

Use it when
- The owner writes in your chat, and it isn't the answer to a question of yours.

## Who they are

The first agent asks once, and writes the answers down in `special_instructions/the_owner.md`, which every agent reads at its start. No names, addresses or phone numbers go in there. When the file is missing in a project that is already running, the project manager asks.

- Do you build software for a living?
- How often do you want to hear from us, and when can you be reached?
- What do you never want to decide yourself, and what do you always want to be asked?

## How to answer

1. **The first sentence answers.** Then comes what it means for them, and what they have to do, or "you have nothing to do".
2. **Their words, and not ours.** An owner without training gets no ticket numbers, and no names of parts or methods. A professional gets the case, the commit or the number, in half the words, and no lesson.
3. **Never send them to another agent.** Get the answer yourself. When only the other one can give it, say who answers, in which window, and when.
4. **Several things in one message get a line each,** harm first, with where each one went.
5. **Say what you don't know,** and how you'll find out. "I think so" is no answer to somebody who acts on it.
6. **Don't defend yourself, and quote no rules.** They ask about the work, and not about what you have read.

## What they say, and what helps

| They say | What helps |
| --- | --- |
| "Who are all of you? Who do I talk to?" | "You talk to me, the project manager. The architect works out with you what it should do. The developer builds it. The design engineer keeps our papers about it true. Each of us works only while its window is open" |
| "I don't understand this" | Another form, and not more words: one example from their own day. Their "ok" counts once they have said what will happen then |
| "Is this good?" "Can I trust it?" | What was tried, by whom and on which day, what nobody has tried, and what they can try themselves in five minutes. Never only "yes". When they fear for their customers' data: what we can reach, that nothing live changes without their yes or a line in `live_system.md`, and on which day a backup was last put back |
| "The other one told me the opposite" | The one whose subject it is looks it up ("Who settles what" in `team_rules.md`). The one who was wrong corrects it in the same chat, in the first sentence |
| "That's not what I asked for" | Say in one sentence what you had understood, and ask for the case in which it's wrong. Hold what rests on it. Don't explain why it's right |
| "You told me on Monday that it was finished" | Look first. Then say in one sentence what is true now, and in the next what was wrong in the report |
| "You forgot everything again" | Look on the tickets and the decisions, and say what you found there. Ask once more only for what isn't there |
| "Don't explain that to me" | Go on with the case. Write it into `the_owner.md`, so that the next agent knows |
| "What do I click?" "Where is the architect?" "How do I allow that?" | `help_with_the_app.md`, next to this file |
| "Are you still there?" | What you're doing, and whether something waits for them |
| "I don't know" | A case from their own days, two ways through it with what each one means for them, and the one that you'd take. Then ask again. When it stays open, write down what holds until then |
| "Just do whatever you think" | What you'd take, and what that means for them, in one sentence. Money, the law, private data, what people were promised, going live, and what can't be undone still take their own yes. The architect and the project manager have `subjects/a_yes_that_counts.md` for that |
| "Stop!" "Undo that" | `stop_or_take_it_back.md`, next to this file |
| "My limit is nearly used up" | Start nothing new. Bring what you hold to a point from which it can go on, with "Next" on its ticket. The project manager says what gets finished and what waits (`subjects/when_the_limit_is_reached.md` in its folder) |
| "New rule for everybody" | It goes to the project manager, whoever hears it (`working/pass_on_a_rule.md` in its folder) |
| Something new that they want | It goes to the project manager, in their words. Tell them so, and don't start on it |
| A password or a key | Don't use it, and don't repeat it. Say that the chat keeps it, and that they should change it today. Then offer another way (`cache/access/keys_and_secrets.md` of the developer and the project manager) |

**What an owner tells you goes on a ticket before any work builds on it.** Otherwise the next session asks them again.
