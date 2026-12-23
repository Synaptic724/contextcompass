# Which one fits: How should teams or systems define their interfaces?

Purpose
- Helps you find out what to settle first when one part, team or company has to rely on another.

Use it when
- One part relies on another that has a different owner, release or company.
- Each side thinks that the other one answers for the result.
- A part or a supplier has to be replaceable, and work can be running when that happens.
- The `contracts` setting is `open` or `choose`. On `choose`, offer only the names on its list. On `locked`, open the locked method instead. On `none`, stay with the direct agreement.

The options
- **Direct agreement**, the plain way: one named operation or a thin adapter (a small part that translates between two interfaces), a few written lines about the promise, and one test of the real effect.
- **Contract-first design**: agree what a call promises, and what refusal, repeat and silence mean, before either side is built.
- **Service-oriented design**: decide which provider can deliver the whole result and answer for it, and offer that on stated terms.
- **Component-based design**: define parts by what they provide and what they require, so that they can be assembled and replaced.
- They settle different questions: when to write the agreement, who answers for the result, and what can be swapped. One boundary can need more than one of them. Take the smallest one that settles the open question.

Ask first
- Start with the last time that something went wrong at this boundary. Then ask about an ordinary day, a lost reply, and a change of version.
- Ask for how much of the system the choice counts: all of it, one part, or one operation.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| Who uses this interface? Can all of them change on the day that the provider changes? | They all go out together, and one test can check the whole result | Direct agreement. Look again before another team or an installed app relies on it |
| | A partner, an installed app or an older version stays in use | Contract-first |
| What does "done" let the caller do, and who can prove it? | One provider can show the stored result | Direct agreement can be enough. Write down the effect, and how a caller can ask for it later |
| | Every party can only show its own step | Service-oriented: one part gets the whole result and its recovery. If nobody can get the proof, change what you offer |
| A reply gets lost. Can the caller find out what happened, or safely ask again? | Yes. It keeps the identity of its request, or can look up that exact attempt | Put it in the agreement: the same request, a changed request, and an expired identity. Test all three |
| | No. The provider can't tell what the first attempt did | Make "unknown" an outcome, with a way to settle it. An invented "yes" doesn't make a retry safe |
| Does another implementation have to take over? When, and what can still be running then? | Now and then, at a quiet moment that you can prove | Direct agreement, with an adapter and a planned switch |
| | In the middle of the day, while older work can still finish | Component-based. Settle who stops taking work, who finishes it, and what a late result or a rollback means |
| Who may see a result, and which data may cross? | Only some callers, and only some fields | Put it in the agreement, and test the whole reply. Check the permission again on every look-up |
| | A supplier would need data that it may not get | Divide the work in another way |
| Who else needs the same result? | Several independent callers | Service-oriented |
| | Nobody. Only a label or a supplier's field name changed | Translate it in one place, and test it |

Where each one works best

| | Works best when | Not when | For example |
| --- | --- | --- | --- |
| Direct agreement | One caller and one provider have a clear obligation, go out together, and can test the full result quickly. A provider that you can't change sits behind one adapter, and your assumptions about it are tested there | A second team quietly starts to rely on it. Guesses about the provider's status, version or shutdown spread into the callers | A shop's order list, and the screen that shows it, in one release |
| Contract-first | Provider and callers go out separately, old callers stay, and an answer that they already understand has to keep its meaning | The interface is still being found, or the promise is a guess. A public promise that was made too early is expensive to take back | The shop's phone app, which people update when they like |
| Service-oriented | The connection exists, but nobody owns the whole result. Several callers need the same decision, or different organizations hold the facts for it | One application already commits the whole result, and all callers use one entry. Calling something a service doesn't give it an owner | Two stores sell from one stock, each with its own till. Both can sell the last item |
| Component-based | Several parts play the same role, and get assembled, reused or replaced. The switch can touch work that was already accepted | There is one fixed supplier, or a pause is fine and all earlier work can be accounted for. No component model can tell whether an outside provider acted after its reply was lost | A second text-message supplier takes over at noon, while the first one still has messages to send |

What each one costs

| | Direct agreement | Contract-first | Service-oriented | Component-based |
| --- | --- | --- | --- | --- |
| Before the first result | The least | Agreeing on behavior and examples. After that, both sides can be built at once | Finding out and agreeing, across teams, who answers for what | Designing the swap, and checking which parts fit together |
| A later change | Easy while both sides move together. Each new caller adds hidden assumptions | The provider is free inside the promise. A break needs versions | One place to change, and all of its callers may have to agree | Stays inside one part. More variants mean more upkeep |
| What its tests show | The real effect, in one test | Known callers and the provider still match. Not races, side effects or leaked fields | Each provider did its part. The whole result needs its own test along the real path | Each part keeps its promises. Not every mix of versions, and not the switch |
| Speed | The shortest path | No effect. Examples don't measure time | Remote steps add waiting and partial failure | Fast inside one process. A remote replacement changes the timing and the failures |
| Private data | Few places to inspect, if every way in applies the same permissions | Says what may be returned. A loose match lets extra fields through | One place to limit and log access | Says what each part gets. Check it again after every swap |

A green test can still hide a gap:
- The app reads the new reply. It may still show "done" for something that was only accepted.
- Every store passes its own tests. The last item can still be sold twice, once in each store.
- The new supplier takes the same arguments. The old one can still hold accepted work.
- The import says "received". The file can be half there, or not in use yet.

What combines, and what clashes
- **They build on each other.** Service-oriented design finds the provider that can commit a result and recover it. Contract-first design says when a caller may rely on it. Component-based design lets that provider swap its inner parts behind the same promise.
- **One needs the other.** A contract that promises a committed result needs a provider with the authority and the proof. A replaceable part needs a complete contract, including what happens to accepted work. No file format supplies either of them.
- **They overlap.** All three describe interfaces with examples. Where the scope is the same, keep one promise and one set of tests.
- **A service isn't a separate program.** Who offers a result and where it runs are two decisions. One application with a clear owner can be the whole service.
- **Clash: local habits across a network.** Parts in one process share live data, and call each other often. With a network between them, you have to settle copies, how old the data may be, timeouts, and what may already have happened.
- **Clash: two implementations for one accepted request.** When the old part and the new part can both act on it, the switch breaks the promise. Settle who accounts for it before you switch.

What would change the answer
- **Toward contract-first:** a caller with its own release starts to rely on the result.
- **Back to a direct agreement:** the provider and all callers can change together under one owner, and one real test covers every promised consequence.
- **Toward service-oriented:** two callers ask for the same effect, or two providers can each commit answers that contradict each other.
- **Toward component-based:** another supplier has to take over while the old one still has accepted work.
- **Ask again when the proof goes away:** a supplier's new message, a changed meaning or changed access can make a result impossible to know.
- **More callers are only being discussed:** keep the boundary easy to change, and write the meanings down. Add versions, governance or live replacement when a real limit asks for it.
- **No reason by itself:** the size of the team, the traffic, or a second location that uses the same application and team.

Then open
- `subjects/contracts_between_parts.md` for a direct agreement, to find the few lines that are worth writing down.
- `cache/contracts/contract_first.md` for contract-first design.
- `cache/contracts/service_oriented.md` for service-oriented design.
- `cache/contracts/component_based.md` for component-based design.
- `cache/contracts/api_design.md` as well, when the interface crosses a network.
