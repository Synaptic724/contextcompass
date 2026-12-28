# What runs out: coding version

Purpose
- Let everything that has a last day renew itself, and hear in time when it didn't.

Use it when
- "Since this morning, the browser says that our site isn't safe." The certificate ran out last night.
- The renewal says that it worked, and visitors still get the old certificate.
- Since midnight another service refuses us, and nobody changed anything.
- You set up a certificate, a domain, a timed job or a token that has an end.
- Somebody asks whether your version of Python, PostgreSQL or Linux still gets repairs.

Don't use it when
- A key has leaked, or has to be changed while the program runs: `cache/access/keys_and_secrets.md`.
- A library has a new version: `cache/practices/update_a_library.md`. The maker ends a language model: `cache/language_models/change_the_model.md`.
- Nobody depends on it yet. Then the last day on the ticket is enough.

When it has run out already
1. It's an incident (`team_onboarding/default/software_development/general/team/incident_loop.md`). Renewing and loading change the live system, so they take the owner's yes, or a line in `live_system.md`.
2. Look from outside at what the server sends. If the file on the disk is newer, the renewal worked, and the program only has to load it.
3. If the file is old too, find out why the renewal fails before you try again. Let's Encrypt, for example, allows five failed proofs for a name in an hour, and nobody there lifts that limit. Try in its staging environment.
4. Then look at every other address and program that uses the same certificate.

What it looks like in code
- Ask the server itself. This fits a web server. A mail server or a database needs the same check in its own protocol.

```python
import socket
import ssl
import time

def life_left(name: str, address: str, port: int = 443) -> float:
    """The share of its life that the certificate at this address still has."""
    context = ssl.create_default_context()
    with socket.create_connection((address, port), timeout=10) as raw:
        with context.wrap_socket(raw, server_hostname=name) as secure:
            sent = secure.getpeercert()
    start, end = (ssl.cert_time_to_seconds(sent[key]) for key in ("notBefore", "notAfter"))
    return (end - time.time()) / (end - start)
```

- Run it from outside, for every address behind the name. It raises an error for a wrong name, for a certificate that has run out, and for an authority that this computer doesn't know. It doesn't know what browsers forbid on top of that, such as an authority with a P-256 key (see below).
- Let it ring below 0.25, and when it raises. The renewal is due when a third is left, so by then several tries have failed.

Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| 1. **Check what the server sends, and not the file or the renewal's log.** | Many programs read a certificate only at the start, or when they're told to load it again. When the new one is faulty, nginx and PostgreSQL go on with the old one, and only their log says so | The renewal is green for weeks. On the old one's last day, the site is gone |
| 2. **Renewing, loading and checking are one job.** Tie the loading to a renewal that really happened | "No error" can also mean that nothing was due. And when the loading fails, the renewal can still count as fine. Both are true for Certbot | The new file lies there, and nobody has loaded it |
| 3. **Count in shares of the life, and not in days.** Renew when a third is left, or when the authority says so (ACME Renewal Information, RFC 9773) | Lives get shorter. A public certificate may last 200 days now, 100 from March 15, 2027, and 47 from March 15, 2029. Let's Encrypt goes from 90 days to 64 on February 10, 2027, and to 45 a year later | "Every 60 days" comes too late. With a life of 45 days, an alarm at 30 rings half of the time |
| 4. **Keep the certificate and its key where a restart doesn't lose them.** | Let's Encrypt gives five a week for the same names | Every new container asks for one, and then nobody gets any for days |
| 5. **What watches the renewal doesn't live where the renewal runs.** | Timed jobs end too. In a public repository, GitHub switches them off after 60 quiet days | The job stops, and so does the one that would tell you |
| 6. **What runs by itself has an identity of its own,** such as an app or a service account | Tokens, and the mails about failed jobs, hang on a person's account | Somebody leaves, and the nightly job stops. The message goes to their mailbox |
| 7. **Find out who repairs the copy that you run.** The makers, the Linux distribution, the image and the host each have a last day of their own | After it, holes stay open, and by then they're public. Everything goes on working | The build is green, with an image that nobody has built again for a year |

What is different for each

| What | Its last day | What gets forgotten |
| --- | --- | --- |
| Public certificate | In what the server sends | It can end before that day. From March 15, 2027, Chrome, Edge, Firefox and Apple refuse every public chain in which an authority has a P-256 key. Windows drops roots with such a key on February 23 already. Your own key isn't part of it yet. Look at the certificates above yours, and get one from another chain in time. The days may still come earlier, so look them up (December 2026) |
| Between your own programs | At both ends, and in the authority that signed them | Let's Encrypt stopped giving certificates for clients in 2026, so take an authority of your own. When that one changes, everybody has to know the new one before the first certificate comes from it |
| Somebody else's | In their announcements | Your list of trusted authorities may lack their new one. Never write an intermediate one into the code |
| Domain | In its registration data (RDAP) | On the last day, the public date can jump a year ahead without anybody having paid. The state "auto renew period" gives that away. The site can go on for weeks, so "it works" proves nothing |
| Token, app secret | At whoever gave it | Some end early when nobody uses them: after six months at Google, after a year at GitHub. While a Google project is still marked "Testing", they end after seven days |
| Language, database, system | On the maker's page, and on the host's | Python 3.10 and PostgreSQL 14 ended in fall 2026. A host has its own day. After it, the old version costs extra, is moved up without asking you, or can't be changed any more, not even to repair it. On Ubuntu, packages from "Universe" get repairs only with a subscription |

Steps
1. **Plan.** Write a line for each thing that you set up: its last day, what renews it, what loads it, what checks it from outside, who can do it by hand, and what stops without it. The project manager puts it on the service ticket.
2. When a version ends, count back from that day: the release, the tests, the rebuild. A new main version of PostgreSQL has to convert the data, so rehearse that.
3. **Build.** Let it renew once now, in the staging environment, and load it the way it will happen at night.
4. **Hand over** the way by hand for "Running It". Somebody else follows it once.

Tests that prove it, in the test place
- Put in a certificate with a tenth of its life left. The alarm rings.
- Renew it. From outside, every address sends the new date, and nobody has restarted anything.
- Take away the access that the renewal needs. The alarm comes before the last day does.

What a break looks like
- The log says "renewed", and outside it's still the old date.
- Every second try fails. Two servers answer, and one of them has the old certificate.

When to push back
- **Somebody is meant to put in a new certificate by hand each year.** Show the 200, 100 and 47 days. From 2029, even the proof that the domain is yours holds for only ten.
- **The design names a version that ends before the software does.** Show both days, and the next version.
- **Real users are to come while it runs on a free plan.** Show its end. Some free databases get deleted six weeks after they were made.

Done when
- You've seen one renewal reach a visitor, and the alarm ring for one that didn't.
- Every line has somebody, and the day on which it was last seen from outside.

Then open
- `cache/running/monitoring.md`: who gets the alarm, and who is next.
- `cache/practices/release.md`: to get a new version to people.
- `cache/running/a_bill_that_grows.md`: an old version costs more now.
