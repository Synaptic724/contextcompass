# Logins and sessions: coding version

Purpose
- Build a login that stays shut for everybody else, also after a reset, a lost phone or a stolen database.

Use it when
- You build or change a login, a page for a forgotten password, a session cookie, or "Sign in with ...".
- People come back from Google or from their company's sign-in, and aren't signed in.
- Everybody is signed out after each release.
- Customers move over from an old system, and somebody asks whether their passwords come along.
- A review says "session fixation", "CSRF" or "user enumeration".

## Don't use it when
- The login is there, and your change only has to know who is asking. Take the person from the session.
- It's about what somebody may do. That's `cache/access/roles_and_rights.md`.
- A program signs in, and not a person. That's `cache/access/keys_and_secrets.md`.

## Take it from the framework first
Most frameworks have sessions, password hashes, reset links and a protection against requests from other sites. Libraries check passkeys and the answers of a provider. Write none of these alone. Your part is choosing the settings, joining the steps and testing them. Go through the settings first: Django 6.1 and Flask 3.1, for example, send the session cookie without `Secure` until you turn it on.

## The numbers, as of December 2026

| What | Number |
| --- | --- |
| A password that is the only proof | At least 15 characters |
| A password with a second proof | At least 8 |
| Has to be allowed | 64 characters or more, every sign, spaces, pasting, password managers |
| Wrong today | Rules about capitals and digits, a new password every 90 days, hints, security questions |
| Every new password | Compared with leaked and common ones, and with the name of your service. The person hears why it was refused |
| Stored | Argon2id with 19 MiB, 2 passes, 1 lane. Without a package for it: scrypt with 2^17, 8, 1. bcrypt reads only 72 bytes, so it's for old systems. PBKDF2 only where FIPS 140 is demanded: SHA-256, 600,000 rounds |
| Failed tries in a row | 100 at most, and growing waits long before that |
| Session value | At least 128 random bits |
| A way back in | Works once. By mail 24 hours at most, by text 10 minutes. A code on paper has 64 random bits |
| Length of a session | It stands in the design. If it doesn't, ask |

- For leaked passwords, use a service such as Pwned Passwords, or a list of your own. The service gets the first five characters of a SHA-1 hash, and never the password.
- Before you build, look the numbers up again: NIST SP 800-63B, and the OWASP cheat sheet on password storage.

## What it looks like in code

**The password,** with nothing but the standard library:

```python
import hashlib
import hmac
import secrets
import unicodedata
from typing import NamedTuple, Optional


class Stored(NamedTuple):
    """The numbers stand beside each hash, so that they can grow later."""
    salt: bytes
    digest: bytes
    n: int = 2**17
    r: int = 8
    p: int = 1


def digest_of(password: str, like: Stored) -> bytes:
    text = unicodedata.normalize("NFC", password).encode("utf-8")
    memory = 128 * like.n * like.r * like.p + 2**20  # without it, scrypt stops at 32 MiB and raises ValueError
    return hashlib.scrypt(text, salt=like.salt, n=like.n, r=like.r, p=like.p, maxmem=memory, dklen=32)


def store(password: str) -> Stored:
    new = Stored(secrets.token_bytes(16), b"")
    return new._replace(digest=digest_of(password, new))


NOBODY = Stored(secrets.token_bytes(16), secrets.token_bytes(32))


def fits(stored: Optional[Stored], password: str) -> bool:
    """Do the same work for an unknown account, so that the time gives nothing away."""
    known = stored or NOBODY
    same = hmac.compare_digest(digest_of(password, known), known.digest)
    return same and stored is not None
```

- Each call takes 128 MiB, and between 0.4 and 1.8 seconds on one ordinary computer. Measure it where it will run, and stay below a second. Limit how many run at once (`cache/failure/bulkheads.md`), or twenty sign-ins in one moment take 2.5 GB.
- When the numbers grow, hash again at the next sign-in. That's the only moment in which you have the password.

**The session.** The cookie carries the value, and the database only its hash. Whoever reads the database or a backup can't use it.

```python
import hashlib
import secrets
from datetime import datetime, timedelta


def new_session_value() -> tuple[str, str]:
    """Return the value for the cookie, and the hash that is stored instead of it."""
    value = secrets.token_urlsafe(32)
    return value, hashlib.sha256(value.encode("utf-8")).hexdigest()


def still_open(signed_in: datetime, last_seen: datetime, now: datetime, pause: timedelta, longest: timedelta) -> bool:
    return now - last_seen < pause and now - signed_in < longest
```

`Set-Cookie: __Host-session=<value>; Path=/; Secure; HttpOnly; SameSite=Lax`

**A request from another site.** When the framework has no protection, this is enough:

```python
from typing import Mapping

READS = frozenset({"GET", "HEAD", "OPTIONS"})


def from_our_own_page(method: str, headers: Mapping[str, str], our_origin: str) -> bool:
    """Check each request that comes with the session cookie, and the sign-in form. Header names are in lower case."""
    if method in READS:
        return True
    sent_from = headers.get("sec-fetch-site")
    if sent_from is not None:
        return sent_from in ("same-origin", "none")
    return headers.get("origin") == our_origin
```

- It holds only when no GET changes anything.
- Without it on the sign-in form, somebody can sign a visitor in to an account of their own, and read later what was entered there.
- `SameSite` alone isn't enough. Every subdomain counts as the same site.
- `our_origin` comes from the settings, and never from the request.

**Guesses.** The wait belongs to the account, and not to the address that they come from:

```python
from typing import Optional


def wait_before_next_try(failures_in_a_row: int) -> Optional[int]:
    """Return the seconds to wait. None means that the password is off until somebody sets a new one."""
    if failures_in_a_row >= 100:
        return None
    if failures_in_a_row < 3:
        return 0
    return min(30 * 2 ** (failures_in_a_row - 3), 3600)
```

- Count failures over all accounts too. One common password, tried once on a thousand accounts, never makes any of them wait.

## Rules
1. **A person is a number of your own, and never a mail address.** A provider's person is `iss` and `sub` together. Why: addresses change hands. Breaks: the new owner of an old address opens the account.
2. **Every sign-in gets a new session value, also a repeated one, and the old one ends.** Why: somebody may have planted the old one. Breaks: they are signed in along with the person.
3. **A session ends on the server,** at both limits and at the sign-out. Why: a deleted cookie doesn't end a copy. Breaks: a signed token (JWT) as a session works until it runs out, unless the server keeps a list.
4. **When an account ends, its sessions and its keys end with it.** Why: closing it only stops the next sign-in. Breaks: whoever left on Friday reads on until Monday.
5. **An address counts only once it's proven.** Why: a stranger can open an account with somebody else's address. Breaks: the right person sets a new password, and the stranger's session goes on.
6. **Every way back in is a way in.** A reset ends all other sessions, cancels a change of address that is waiting, leaves the second proof on, and tells the person. Why: whoever wants in tries the reset first. Breaks: one read mail opens an account that has two proofs.
7. **Two accounts are joined only by somebody who can open both.** Why: not every provider has checked the address. Breaks: an account over there opens yours.
8. **A change to a way in needs a fresh sign-in, and the old address hears of it.** The new address counts once it's confirmed. Where there's only a password, the old one confirms too. Why: a session can be stolen. Breaks: five minutes at an open computer are enough to take the account for good.
9. **Nobody learns from an answer who has an account.** The same words, the same status and about the same time, at the sign-in, the sign-up and the reset. After a sign-up, the page says "Look in your mail" either way. For a known address, that mail says "You have an account already." Why: whoever has a list of your customers knows where to guess. Breaks: somebody tries a million addresses, and keeps those that got the other answer.
10. **Guesses get slower, and another way in stays open meanwhile,** such as a passkey or the reset. Why: with a hard lock, a stranger can shut a customer out. Breaks: five wrong tries from outside, every morning.
11. **A link in a mail opens a page, and a button there does it.** Why: mail scanners open every link. Breaks: "This link has been used", at the first click.
12. **No session value and no token where a script can read it,** such as `localStorage`. Why: any script on the page can read that. Breaks: one bad package takes the sessions of everybody who visits.

## Connect a provider
1. Use the authorization code flow with PKCE (S256), also on a server. The implicit flow is out.
2. Register each return address exactly, one for the test place and one for the live one. No wildcards, and no page of yours that forwards to any address in its query.
3. Make `state`, `nonce` and the PKCE value new for each try, and tie them to this browser.
4. Let the library check the answer, and tell it what to expect: the signature, the issuer, your client ID in `aud`, the end, and the nonce. With several providers, it also has to know which one has answered.
5. Look the person up by `iss` and `sub`. When there's nobody, and the address belongs to an account, don't join them. Send that address a mail: "You have an account. Sign in, and add this way there."
6. For staff only, check the provider's own value for the company, such as `hd` at Google or `tid` at Microsoft. At Microsoft, the company's guests and programs have it too, so also ask for a group or a role. The end of an address proves nothing, and neither does `email_verified`.
7. Start a session of your own. Signing out with you doesn't sign anybody out there. When the design wants a fresh proof, ask with `max_age` and check `auth_time`.

- **The answer comes, and your `state` is gone.** Some providers answer with a POST, such as Apple when you ask for a name. A `Lax` cookie stays at home then. Give this one try a cookie of its own, with `SameSite=None; Secure` and a few minutes to live. Leave the return address out of the check for other sites, because `state` does that job there.
- **Signed in, and the first page doesn't show it.** The session cookie is `Strict`. Take `Lax`.
- **An app on a phone or a computer** opens the system's browser, and not a window of its own. A secret inside the app isn't one.

## When accounts move over
- In a sound system, nobody can read the old passwords. When somebody offers readable ones, don't take them, and tell the owner.
- With the hashes, their method and their numbers: check with the old method at the first sign-in, and store a new hash. Put old fast hashes (MD5, SHA-1) inside a new slow one before the first day.
- Without hashes, everybody sets a new password through a link. Tell people before, or the mail looks like fraud.
- Passkeys belong to the old domain. After a move, they go on working only while that domain stays yours and lists the new one (related origins), and not in every browser yet.

## Steps
1. **Plan:** list every way in that your change touches, also the reset, the app, the import and the page for support. For each one, say what it proves, what ends with it, and which rule covers it.
2. Name what comes from the framework or a library, and which settings you change.
3. **Build:** first the test for what must not work, then the way in.
4. Record sign-ins, refusals and every change to a way in. Never a password, a code or a session value, also not in a report that keeps whole requests.
5. **Hand over:** the settings that are in effect, read from the running program. What a stand-in for the provider couldn't show. Who can end everybody's sessions, and how.

## Tests that prove it

| To prove | Try | You should see |
| --- | --- | --- |
| A new value | Note the session value, sign in, send the old one | Another value in the cookie. The old one is refused |
| Signing out | Copy the value, sign out, send the copy | Refused |
| Both limits | A clock in the test: five hours of use, an hour without, a day in all | Open, closed, closed |
| A closed account | Close it while a session is open | The next request is refused |
| A reset | Two browsers are signed in, and a change of address waits. Reset in one | The other one is out, the change is gone, and the second proof is still asked for |
| A link | Open it like a scanner, then press the button, then press it again | Nothing, done, refused |
| Nobody learns | A known and an unknown address at the sign-in, the sign-up and the reset | The same words and status, and about the same time |
| Guesses | Ten wrong tries, then the right password, then another way in | It has to wait. The other way works |
| Another site | A form from another address, from a subdomain, and without both headers | Refused |
| A provider's answer | One for another app, from another issuer, run out, with a wrong nonce, and one with a known address and an unknown `sub` | None of them opens an account |

## What a break looks like

| You see | It means |
| --- | --- |
| The same cookie value before and after the sign-in | Rule 2 is broken |
| `WHERE email =` in the code that runs after "Sign in with ..." | Rule 1. Whoever gets the address gets the account |
| "This address isn't registered", or one answer in 5 ms and the other in 400 | Anybody can find out who your customers are |
| Everybody is out after each release | The key that signs the sessions is made at the start. It belongs in the secret store |
| "Link already used" from people with a company address | Their mail scanner clicked first |

## When to push back
- The design wants sessions that can't be taken back, and also "sign out everywhere". Show the copied value that still works.
- It has no answer for somebody who has lost the phone and the mail account.
- It asks for a new password every 90 days. Show the table above. When a contract demands it, the owner decides.
- It relies on something that the provider doesn't send. Show the answer from the test account.

## Watch for
- **Methods for signatures are changing.** As of December 2026, OWASP treats ES256 (the curve P-256) as broken, and prefers ES384 for now. That's its own rule, and nobody has shown an attack in public. NIST asks everybody to move faster to methods that hold against quantum computers. For passkeys, offer something else first, and don't take ES256 off the list before people have another passkey that works. Some devices know nothing else, and whoever has only that one is locked out. Keep the list of accepted methods in the settings, and store with each passkey which one it uses. Look at NIST's page on post-quantum cryptography before you choose.
- **A passkey counts as two proofs only when the server checks the flag for user verification.** When one fails, don't change over to a weaker way without a word.
- **A test account with a simple password** that also exists on the live system.

## Done when
- The tests for what must not work pass, and each one fails when you take its protection out.
- Every way in follows the same rules, also the reset and the page for support.
- The cookie, both limits and the accepted methods were read from the running program.

## Then open
- `cache/access/roles_and_rights.md` for what the person may do now
- `cache/access/keys_and_secrets.md` for the client secret, and the key that signs sessions
- `subjects/security.md` for every other protection
- `cache/running/requests.md` when somebody asks the staff to let them back in
- `cache/incidents/security_incident.md` when somebody got in who shouldn't have
- `cache/failure/rate_limiting.md` for limits on everything that isn't a guess
