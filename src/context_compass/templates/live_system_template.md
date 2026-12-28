# Rules for the live system

<!-- Copy this to special_instructions/live_system.md in the project. Every agent reads it at each start, so keep it to a page. Structure only: no hostnames, passwords or other private details. An agent may draft it. In a public repository, everybody can read this file. -->

**Agreed by the owner on:** <day>. Nothing on this page counts before that day stands here. An agent may write a line. It counts once the owner has said yes to it in the chat.

## Who says yes

| Kind of change | Who says yes | What has to be shown first | Until |
| --- | --- | --- | --- |
| Everything that isn't named here | Owner, each time | | |
| <a new text on a page> | <nobody, it may go> | <the page, before and after> | <day> |

Sort a change by what it touches on its way to people, and not by how small it looks.

## Without asking

When something does harm, and the owner hasn't answered for <minutes>, the developer on the incident may take these steps:

| Step | Allowed in Claude Code's settings, and tried on |
| --- | --- |
| <pause a sender> | <day> |
| <switch a part off> | |
| <go back to the version before, when that one can read today's data> | |

Claude Code asks, or stops, before it changes a live system, and this file doesn't change that. So the owner also allows the command for each step in Claude Code's own settings, and somebody tries it once by day. The steps are in `team_onboarding/default/software_development/general/team/help_with_the_app.md`. A step without a day doesn't count at night. Agents never change those settings themselves.

Each step goes on the incident ticket, and the owner looks at it within a day.

## Never without the owner

- New code on the live system
- Changing people's data, or anything about money
- Messages to customers
- More access, for anybody

## Sessions that an alarm or a clock has started

<There are none. Or: they are called `night_watch` and need no certification. They may read, open an incident ticket, and do what is listed under "Without asking">
