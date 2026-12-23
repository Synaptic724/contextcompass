# Mail that arrives: coding version

Purpose
- Send mail that lands where people look, and find out when it doesn't.

Use it when
- "They should get a mail when it's shipped."
- "The mails end up in the spam folder."
- "Our log says sent, and the customer says that nothing came."
- "Customers answer our mails, and nobody ever reads it."
- Mails come back, or an address turns out to be wrong
- Somebody wants to write to all customers at once, or to put an offer into an order mail

## Don't use it when
- The call to the mail service is slow or silent (`subjects/what_happens_when_it_fails.md`).
- It's about what a link or a code for signing in may do (`cache/access/logins_and_sessions.md`).

What a law asks of mail and advertising isn't covered here. Ask the owner.

## Who may send for the domain
Three entries in the domain's DNS prove who sends:

| Entry | What it proves | What goes wrong |
| --- | --- | --- |
| **SPF** (RFC 7208) | This server may use the hidden return address | There are two SPF entries, or the one needs more than 10 lookups. Both count as an error |
| **DKIM** (RFC 6376) | This domain has signed the mail. That holds after forwarding too, as long as nobody changes it on the way | Your domain's key isn't in the DNS yet. Take one with 2,048 bits |
| **DMARC** (RFC 9989, since May 2026) | The domain in From, which people see, matches one of the other two | "SPF: pass" was only for the mail service's own domain |

- **Set all three, also for ten mails a day.** Gmail and Yahoo want SPF or DKIM from the first mail on. From large senders, Gmail, Yahoo and Outlook.com want all three, and can refuse what lacks them. At Gmail and Outlook.com, that begins at about 5,000 a day to private mailboxes. Yahoo names no number. Gmail counts all subdomains together. As of December 2026, so look at their pages for senders.
- **Begin DMARC with `p=none` and an address for the reports (`rua`).** The reports show who else sends for this domain: the newsletter, the invoice program, the office. Go on to `quarantine` when all of them pass, and after a month at least. Too early, it hits your own mail. When people in the company write from this domain, the standard advises against `reject`.
- **The entries belong to the whole company.** Each change takes the owner's yes. Look first at what is there. It can take days until an entry counts, and the project manager plans for that.

## What sends it
The company's own mailbox is enough for a few mails a day. Sign in there with OAuth. Google Workspace takes the normal password from no program any more. An app password still works, needs 2-step verification, and isn't recommended. Microsoft 365 ends sign-in by password step by step from late January 2027 on. In Python, `starttls()` checks the certificate only with `context=ssl.create_default_context()`.

For more, a mail service:

| It does | It doesn't |
| --- | --- |
| Sign for your domain, once its entries are in your DNS | Set DMARC |
| Try again after "not now", such as 14 hours at Amazon SES and 72 at SendGrid | Know that a code is worthless after ten minutes. Set a shorter time where you can |
| Keep a list of dead addresses | Tell the person. It may even take your next mail, and not send it |
| Report "delivered", when their server has taken the mail | See in which folder it lies |

## What it looks like in code
Sort what comes back. A report has an `Action` and a `Status`, and mail services pass them on. Keep the text too, because one code can mean two things:

```python
DEAD = {"5.1.1", "5.1.2", "5.1.3", "5.1.6", "5.1.10"}  # no such mailbox, no such domain, and the like
OURS = {"5.2.3", "5.3.4", "5.4.5"}  # our mail is too big, or we've sent too many today


def next_step(action: str, status: str) -> str:
    """What a report asks for. Both words come from it, such as "failed" and "5.1.1"."""
    if action.lower() != "failed":  # "Failed" is allowed too
        return "nothing"  # "delayed", for example: somebody is still trying
    if status in DEAD:
        return "stop"  # no mail of any kind goes to this address any more
    if status not in OURS and status.split(".")[1:2] in (["2"], ["3"], ["4"]):
        return "count"  # their side, such as a full mailbox. After a few in a row, stop
    return "look"  # our side, or unclear. The address may be fine
```

## Rules
1. **Save what became of each mail, with the time:** taken by the service, taken by their server, came back, reported as spam. Why: "sent" only says that somebody took your call. Breaks: the log says "sent", and the mail came back a week ago.
2. **A 7 in the middle of the code is about you, and not about the address.** When many come back with it, the sending pauses until it's repaired. That takes the owner's yes, or a line in `special_instructions/live_system.md`. Then look whether good addresses got onto the service's list of dead ones. Why: your proof, your reputation or the content was refused. Breaks: one mistake in the DNS, and every customer at Gmail counts as gone.
3. **Nothing more goes to a dead address, and the person sees that in their account.** Keep a list of your own, because a second service doesn't know the first one's. Why: refusals cost all your mail its reputation. Amazon SES wants them below 2%.
4. **After a report as spam, that person gets no more advertising.** Mails about their orders may go on. Look whether the service lets them through: Amazon SES puts that person on its list by default, takes the next mail, and doesn't send it. Why: each report counts against all your mail.
5. **Order mails and advertising have two senders,** best with a subdomain each. No offer in an order mail. Why: each earns a reputation of its own. Breaks: a bad newsletter takes the shipping notes along into the spam folder.
6. **Advertising can be stopped with one click.** It carries `List-Unsubscribe` with an https address, and `List-Unsubscribe-Post: List-Unsubscribe=One-Click`, both signed. The mail program sends a POST there, without a cookie. So the address holds a token that nobody can guess, and the route asks for no login, no CSRF token and no confirmation, and never redirects. A GET changes nothing, because spam filters open the address. It's done within two days. The text needs a link that people can see as well, and that one may open a page. Why: whoever finds no way out presses "spam".
7. **Every mail has one From that somebody reads, a `Date`, a `Message-ID` of its own, and `Auto-Submitted: auto-generated`.** The last one keeps vacation answers away. No "no-reply", and no shortened links. Why: Gmail refuses a mail without a valid `Message-ID`, and people do answer.
8. **Grow slowly.** Why: a sudden jump looks like spam. A letter to all customers goes out in parts, and the reports get read in between.
9. **A call that ended in an error may have sent the mail.** Some services recognize a repeat by a key, and others send a second one. Without a key, the design says whether two are better than none.

## When it lands in the spam folder
1. Open one there, and show its source. In `Authentication-Results`, the line of their own server says "pass" or "fail" for `spf`, `dkim` and `dmarc`.
2. `dmarc=fail`: compare the domain in From with the one that has signed.
3. All three pass: then it's what people did with your mail, or what's in it. Look at the reports as spam (below 0.1%, and never 0.3%), at what came back, and at a jump in the number.
4. When it's only one company, its own filter does it, and its administrator has to let you in.

A pass proves who you are. It's no ticket to the inbox.

## Steps
1. Plan: list each mail, its kind, and until when it helps. Say who looks at the numbers, in Google's Postmaster Tools for example.
2. Build: save the owed mail with the change (`cache/failure/transactional_outbox.md`), and take in the reports (`cache/failure/endpoints.md`).
3. Hand over: the DNS entries, who can change them, and what "look" means for whoever gets it.

## Tests that prove it
```python
def test_a_mistake_of_ours_drops_no_address() -> None:
    assert next_step("failed", "5.1.1") == "stop"
    assert next_step("failed", "5.7.26") == "look"  # nothing proved who sent it
    assert next_step("Failed", "5.3.4") == "look"  # our mail was too big
    assert next_step("failed", "4.2.2") == "count"
```

- Mail services have addresses for trying out: one refuses, one is out of the office, one reports spam. An absence note may come in as a refusal, though the mail has arrived.
- Send one mail to a private mailbox at each of three providers. The owner names them. Its source says `dmarc=pass`, with your domain.
- Send the one-click POST without a cookie. It's done. Open the same address with a GET. Nothing changes.

## What a break looks like
- `status = "sent"` right after the call, and nothing that ever changes it
- Every code that begins with 5 removes the address
- `p=reject` on the first day
- An unsubscribe page that asks for a login

## When to push back
- **The design promises that the mail arrives.** Nobody can. Show the news in the person's account as well.
- **An offer is meant to go into the shipping note, or a letter to everybody tomorrow.** Show rules 5 and 8.

## Done when
- A real mail passes all three checks at three providers.
- What came back is sorted, and somebody gets what needs a look.

## Then open
- `cache/running/monitoring.md`: to compare what was due with what arrived
- `cache/practices/a_place_to_try_it.md`: so that no trial reaches a customer
- `cache/data/invoices_as_pdf.md`: when an invoice goes out with the mail
