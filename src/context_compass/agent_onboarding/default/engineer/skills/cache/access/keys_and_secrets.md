# Keys and secrets: coding version

Purpose
- Get a program the key that it needs without anybody seeing it, change it without a stop, and do the right thing first when one has leaked.

Use it when
- "The payment provider's live key came by chat. Where do I put it?"
- "The password has been in the repository since March." Or a scanner reports a key, or a push is refused because of one.
- A live key has to change, and nothing may stop.
- You have printed, pasted or logged a key yourself.
- Other people's programs need keys for your interface.

Don't use it when
- A person signs in, and not a program. That's `cache/access/logins_and_sessions.md`.
- A key or a certificate only comes to its last day. That's `cache/running/what_runs_out.md`.
- It's about which rights an account gets inside your system. That's `cache/access/roles_and_rights.md`.

"Key" stands here for everything that lets a program in: a password for the database, an API key, a token, a private key.

Where a key may be

| Place | When |
| --- | --- |
| Nowhere, because the platform vouches for the program | It runs at a cloud provider, or in a pipeline that can prove which repository and branch it is. Ask for this first. Access lasts minutes or hours, and renews itself |
| The platform's secret store | Every other key on the live system. The program gets it at the start, best as a file that the platform mounts in memory |
| An environment variable | The platform offers nothing better. Child programs, crash reports and diagnostic pages can show it |
| A password manager | People, and the keys for the test place on your own computer |

Nowhere else: not in the code, also when the repository is private. Not in a `.env` file in the shared folder, because every agent and every program there can read it. Not in an image, where build arguments stay for good. Not in an app or a page that others get, because everybody can read their own copy. Not in a ticket, a log, a chat or a prompt.

What it looks like in code

```python
from dataclasses import dataclass, field
from pathlib import Path

@dataclass(frozen=True)
class Secret:
    name: str
    value: str = field(repr=False)

def read_secret(folder: Path, name: str) -> Secret:
    """Call it at the start. A missing file stops the program, and the error shows only the path."""
    value = (folder / name).read_text(encoding="utf-8").strip()
    if not value:
        raise ValueError(f"the secret {name} is empty")
    return Secret(name, value)
```

Rules
- **An agent works with the name of a key, and never with its value.** Why: what a tool reads or prints is kept in the record of the session, as plain text. Breaks: `cat .env`, and the key stands in a file that nobody thinks of. To see whether it's there, ask the store for the name and the date.
- **One key for each program and each place.** Why: then you know what leaked, and only that has to change. Breaks: the test shop and the live shop share one, and the repair stops both.
- **It gets the smallest rights, and works only from where it's needed.** What moves money or gives out other keys has a key of its own. Why: a leak is as bad as the rights behind it. Breaks: the key for the monthly report can also pay money back.
- **An end date is for a trial, a tool or a person.** Not for a stored key in a live program. Why: on that day the program stops. Breaks: one Sunday in March, nobody can pay. There, use access that renews itself, or change the key while two are valid.
- **Hiding keys in logs is a help, and no guarantee.** Why: a filter looks for the exact value. Breaks: the key inside a web address, in Base64 or in a piece of JSON gets through.
- **Whoever may change the pipeline can read its keys.** Why: at GitHub, for example, that's everybody who may write to the repository, agents too. Breaks: one changed line sends the live key away. So the live program fetches its own keys where it runs, and the pipeline never sees them. When it has to have one, a person approves each use. For a private repository, not every plan at GitHub has that.

Change a live key without a stop

The owner makes the new key and puts it straight into the store. You never see it. You prepare the rest.
1. List every place that uses the old one: the store, the pipeline, other services, people's computers. The provider's log shows who really calls.
2. The owner makes the second key beside the first one, with the same rights or fewer.
3. Let every program read the new one. A program that read its key at the start needs a restart.
4. Look at the provider's log until the old key has been quiet for longer than your rarest job takes to come around. A report that runs on the first of the month needs a month.
5. The owner switches the old one off, and doesn't delete it yet. When something breaks, it goes on again, and you've found the place that was missing.
6. Then it's deleted. Write down the day and the places.

| When | Then |
| --- | --- |
| The other side knows only one password for each account | Two accounts with the same rights take turns |
| There's only one, and no second account | A short stop in a quiet hour, with the owner's yes |
| The key signs something, such as sessions or links | Accept both, sign with the new one, and drop the old one when its last signature has run out |
| The key has encrypted stored data | Keep the old one for reading until everything is encrypted again. Without it, the data is gone |

```python
import hmac
from typing import Sequence


def signed_by_us(message: bytes, signature: bytes, keys: Sequence[bytes]) -> bool:
    """Accept what any key on the list has signed. New messages are signed with the first one only."""
    return any(hmac.compare_digest(hmac.digest(key, message, "sha256"), signature) for key in keys)
```

When a key has leaked

It has leaked as soon as it stood where it doesn't belong, also when nobody seems to have seen it. That goes for a commit, a log, a mail, a chat and a prompt, and for your own mistakes. **The repair is a dead key, and not a clean history.**
1. **Tell the owner and the project manager at once:** the name of the key, what it opens, where it stood, and since when. Never the value. On a public ticket, only that there's an incident.
2. **The key goes off.** That takes the owner, or a line in `special_instructions/live_system.md`. Get everything ready for them.
   - It stood in a public place, or somebody has used it: off now, even when something stops. Programs find a public key within minutes.
   - It stood in a private place, and nothing shows that it was used: the new one first, and the old one off as soon as that works. When it moves money, that's today.
3. **What it has handed out lives on.** Sessions and tokens that were made with it can work for hours, up to a day and a half. The account behind it stays blocked until the last one has run out. That stops your own program too, unless the new key belongs to a new account. The provider may have limited that account by itself. Leave the limit on until its support says otherwise.
4. **Look at what was done with it,** in the provider's log. Begin with the minute in which it could first be seen, and not with the one in which you found it. Look for what keeps a door open: new keys, new users, new rights, machines that nobody knows. When somebody has used it, open `cache/incidents/security_incident.md`.
5. **Look where else it stands,** by its first few characters, and never by the whole value: `git log --all --oneline -S"<first characters>"`. For a short password, search for the name of the setting instead. Then look in tickets, logs and pipelines.
6. **Clean up last.** Take it out of today's code, the comment and the log. Leave the history alone. The dead key opens nothing, and rewriting breaks everybody's copy, while the old commit stays in clones, forks and pull requests. It's only worth it for what can't be made worthless, such as personal data. The owner decides that.

- **Don't try out whether it still works.** That's one more use in the log, and nobody can tell it from a stranger's.
- **When it came from somebody's computer,** clean the computer first. Otherwise the new key is stolen as well.
- **The owner sends you a password or a key in the chat:** don't use it, and don't repeat it. Say that it stands in this conversation now, so it has to be changed, and where the new one goes. For a bank or a mail account, the owner looks there themselves.

When you give out keys yourself
- Show each one once, and store only its hash. A fast hash is enough, because the key is random.
- Give it a name, few rights, and a beginning of its own, such as `parcel_live_`. Then scanners find it, and everybody sees whose it is.
- Show the customer when each key was last used. Let them have two at once, or they can't change one without a stop.

Tests that prove it

| To prove | Try | You should see |
| --- | --- | --- |
| It doesn't start without its key | Take the secret away | It stops, and names the secret |
| The key never shows | A striking made-up key, and an error on purpose | It's in no log, no page and no report |
| The change works | Change it once in the test place, while requests run | No request fails, and the old key is refused afterward |
| The rights are small | Something with this key that it doesn't need | The provider refuses |
| Nothing is in the repository | A scanner over the whole history | Nothing that still works |

When to push back
- The design gives one key to several programs. Show which of them stop when it changes.
- The provider only has keys with all rights. Show what a leak would reach. The architect can put one small part of your own in front of it.

Watch for
- **A scanner knows patterns.** It finds the keys of known providers, before the push too. It doesn't find "summer2026" as a database password.
- **`git add .` takes along what lies there.** Add files by name.
- **A rule that forbids a file isn't a wall.** In Claude Code, as of December 2026, a `Read` rule stops the file tools and simple commands such as `cat`, and not a script that opens the file. The sure way is that a live key is never on that computer. Only the owner changes those settings.
- **The key that opens the store.** It needs a place of its own, and somebody has to be able to get at it when the store is down.

Done when
- Every key has a name, a place, one program that uses it, and somebody who can change it.
- A change was tried once in the test place, and nothing stopped.
- After a leak: the old key is refused, what it handed out has run out, and somebody has read the log for the whole time.

Then open
- `cache/incidents/security_incident.md` when somebody has used the key
- `cache/running/what_runs_out.md` for keys and certificates with a last day
- `cache/practices/a_place_to_try_it.md` for keys that can't do harm
- `cache/failure/endpoints.md` for a call that another service has signed
- `subjects/security.md` for the rights of each running part
