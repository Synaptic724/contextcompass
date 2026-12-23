# API design: design version

Purpose
- Helps you decide what programs that you don't control may ask for, what they get back, and how that can change without breaking them.

Use it when
- A program that isn't released together with the system will call it over a network: web pages, phone apps, partners, another service.
- An existing API gets a new operation, field or value, or has to lose one.
- You have to choose between HTTP resources, gRPC and GraphQL.
- Replies can get lost, lists can grow, or private data crosses the interface.

## Don't use it when
- The parts call each other inside one program. That is an ordinary interface. When others install one of them and build on it, open `cache/contracts/a_package_for_others.md`.
- Somebody else decides the shape, such as a supplier that sends you its own messages. Read their contract, and write down what you rely on.
- One team writes the only caller, both go out together, and the data isn't sensitive. Then use the light version.

The light version keeps what you can't add later without breaking someone: methods keep their meaning (rule 1), the status tells the truth (rule 2), and lists are paged (rule 6). It skips the review with the callers, the check for breaking changes in the build, and the timetable for old versions. Add those when a second caller appears.

The full version pays when other teams or companies call, when apps update late, when the API will live for years, when it changes often while old callers still run, when every caller has to meet the same rule, or when personal data is involved. "We don't know HTTP that well" is no reason to skip it. The mistakes cost the same.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| Who will call this, and who writes those programs? Could another company use it one day? | How much design it needs, and whether you can ever move all callers. A web page that stays open for days is an old caller too |
| What does each of them have to get done, in the words that your people use? | What the API offers |
| How many different screens and apps will use it, and does each one need other data? | The style. See the table below |
| Who may see what, and what of it is private? | Which fields go to whom, and which refusals have to hide that a thing exists |
| When the answer is no, what can the person do then? | The kinds of errors, and what each one has to carry |
| After a lost connection, how long might someone still try again? | How long request keys are kept |
| How long can these lists get? | The page size, and whether you can show a total |
| If something has to change, how much notice do the others need? | How an old version ends |

## What it costs

Choose the style for each API, not for the whole system.

| | HTTP resources with JSON (often called REST) | gRPC | GraphQL |
| --- | --- | --- | --- |
| Fits best | Browsers, outside parties, every ordinary HTTP tool | Both sides belong to one organization and share the generated code. Deadlines or streaming in both directions pay off | Many screens or apps need different slices of connected data, and would wait for the server team |
| Fits badly | A screen that needs many small things sends many requests | An outside party would have to adopt the toolchain | One team writes the server and a few stable screens |
| You pay with | Rules that the team has to keep by itself | A toolchain on both sides. Nobody can read the messages by hand, and caches and gateways see less | Loading in batches, access checks for each field, and limits on what a query may cost. HTTP caching and status codes help less |
| Contract | An OpenAPI file, if you insist on one | The `.proto` file, always | The schema, always |
| How it changes | By adding. A break needs a new major version | Field numbers make adding safe, and never change | By adding and deprecating, usually without versions |
| Access checks | For each operation. A 404 can hide that a thing exists | For each method. When some users are refused and others not, the code has to be "permission denied", so it can't hide much | For each field, in one business layer |

Write down what would change the choice later. Many apps from teams that wait for yours speak for GraphQL. A part that becomes a service of its own speaks for gRPC. The first partner from outside means the full version, without exceptions.

The design itself costs a contract file to maintain, two checks to run, and a slower start. Without it, the first release is the fastest, and every caller makes the next change more expensive.

## How it shapes the parts
- **Start from the words of the business.** First the things (resources), then how they relate, then their fields, and only then the methods. An API that copies the tables ties every caller to your storage.
- **A thing is not a record.** One order can hide records in several tables. "Free delivery times" is computed, and has no table at all.
- **The rule stays with the part that writes.** No contract format can say "never sell the last item twice". The part that owns the stock guards it in one transaction, and the API only reports the refusal.
- **Nest only for real ownership.** A cancellation belongs to one order: `/orders/{orderId}/cancellation`. An order involves a customer and a store, so filter one flat list instead of nesting it under either.
- **What isn't in the contract isn't promised.** Say so for operations that only your own admin screens use.

For an action that isn't create, read, change or delete, choose one way and use it everywhere:

| Way | Good | Price |
| --- | --- | --- |
| Delete the thing: `DELETE /orders/{orderId}` | A standard method | Wrong when you keep canceled orders |
| Change a status field with `PATCH` | One thing, one method | Any caller can try any status. Which changes are allowed stays hidden in the server |
| A custom method: `POST /orders/{orderId}:cancel` | Says what it does | A repeat isn't safe until you make it safe |
| A sub-resource, a part with its own address: `PUT /orders/{orderId}/cancellation` | Safe to repeat, can hold who and when, and can be read afterward | One more address for each kind of change |

For an operation that a caller may have to repeat:

| Way | Use it when | Price |
| --- | --- | --- |
| Set a state with `PUT` | The request sets something: canceled, checked in | Side effects have to follow the change of state, not the request. Otherwise a repeat refunds twice |
| The caller picks the identifier: `PUT /orders/{new id}` | Callers can make good unique identifiers | Their identifier is the permanent name |
| A request key with `POST` | The server names the new thing | You store the key, a fingerprint (a hash of the request) and the answer, for a time that you have to choose |

When you are the caller, a key that the other side ignores protects nothing. Read in its contract whether it honors keys, and for how long. When a supplier sends you messages, ask for the identifier that lets you recognize a repeat.

## Rules
The coding version has the same rules, with the same numbers and the same words.

| # | Rule | Why, and when it applies |
| --- | --- | --- |
| 1 | A read never changes anything. | Mail scanners, crawlers and caches follow links on their own. A link in a message opens a page, and a button on that page sends the change. An entry in the access log doesn't count as a change |
| 2 | A failure never travels as a success. | Retries, monitoring and caches read only the status. In GraphQL, they have to read the list of errors too |
| 3 | Name things with nouns, and let the method say what happens to them. | For HTTP. With a verb in the address, every new verb needs a new address. The one exception is a custom method such as `:cancel`, if you chose that way for actions. Keep identifiers opaque (nothing to read in them), because callers rely on any structure that they can see |
| 4 | A thing has one shape, in every reply that returns it. | Callers can use one model for it. Leave a field out only for callers who may not see it |
| 5 | Every error has a stable type. Programs act on the type, and people read the text. | Wording changes, and gets translated (`cache/screens/several_languages.md`) |
| 6 | Page every list from the first release. | Also when it is short today. An old caller reads one reply, and never learns that there is more |
| 7 | A page token says where to continue. It never gives access. | Tokens get copied. Check the permission on every page |
| 8 | Everything that a caller may have to repeat is safe to repeat, by its method or by a key. | After a lost reply, the caller can't know whether it worked |
| 9 | Refuse a change that was made on an old copy. | Where two people can have the same thing open. It prevents a lost update. "Is my copy old?" and "is the item still free?" are two questions, and they get two answers |
| 10 | Keep private data out of addresses, errors, page tokens and logs. | Addresses end up in logs, in bookmarks and on screens. A search by name sends the name in the content of a `POST` |
| 11 | Where it is private that a thing exists, "not yours" looks the same as "not found". | Where a refusal tells nothing new, say "not allowed" |
| 12 | Check access on every path that reaches the data. | Put the check into the business layer that all entries use. In GraphQL, many queries can reach the same private field |
| 13 | Nothing breaks within a major version without a recorded decision. | When you own every caller, an exception is possible. Write down why, and what ends it: the first caller from outside |
| 14 | Say in the first version which lists of values can grow. | For values in replies. Callers then build a default from the start |
| 15 | One description is the reference, and the build checks the code against it. | With a generated one beside a hand-written one, nobody knows which one holds |

These may vary. Decide each one once, and write it down: the style, how far you follow REST, how fields are named, where the major version appears, the error format (as long as its types are stable), what is inside a page token, the format of the contract, and whether code gets generated from it.

## Steps
1. **List the callers and their jobs.** For each one: who writes it, and how old can the version be that still runs?
2. **Choose the full or the light version, and the style.**
3. **Find the things.** Take the nouns that the owner's people use. For each one, ask whether a caller has to read it, create it or change it. Leave out what no caller needs.
4. **Fix what each operation means:** its method, who may call it, every answer, and what a repeat does. After a change, the caller has to be able to read the result.
5. **Write the list of errors.** For each type: its status, when it happens, and what the caller does next. Let the owner check the text that people will see.
6. **Decide on lists, repeats and versions.**
7. **Show the contract to the callers before there is code** (design-first). An outside caller takes part, because only it knows what its code depends on.
8. **Hand it over with two checks for the build:** every reply against the contract, and every new contract against the last released one.

When the API exists and nobody designed it, read in this order: the contract if there is one, the checks that hold the code to it, then one handler from start to end. Write down what callers really use. What only happens to work that way isn't a promise yet. Ask the owner what was meant.

## What to write in the design
- **HLD:** each API with its callers and its style, the reason, and what would change that choice.
- **SDD, or the HLD when there is none:** the things, the operations and what they mean, the errors, and the decisions with what was rejected. Also what no schema can say: who may see a field, what a repeat does, how long keys are kept.
- **Design entry:** the promises that must stay true, and that the part uses API design. Its line "Details" says where the operations and the errors are, because the developer builds from them.
- **The contract file** holds the exact fields, types and statuses, next to the code. The developer writes it, and you agree on it before the handlers get written. Don't keep a second list of fields in the SDD.

Choose each answer by what the caller should do next:

| The caller should | Answer |
| --- | --- |
| Fix the request, because it can't be read | 400 |
| Fix the request, because it can never work as sent | 422 |
| Log in | 401 |
| Stop, because it may never do this | 403. Where it is private that the thing exists: 404, the same as for something that doesn't exist |
| Choose something else, or wait until the state changes | 409 |
| Reload, and decide again, because its copy is old | 412 |
| Say which copy it changed | 428 |

**Errors.** Write the list before anyone builds. For HTTP, problem details (`application/problem+json`) is the standard format. For a shop:

| Type | Status | When it happens | What the caller does next |
| --- | --- | --- | --- |
| `out-of-stock` | 409 | Someone else bought the last one | Offers the alternatives that come with the error |
| `already-shipped` | 409 | The order left the building, so it can't be canceled | Loads the order again, and stops offering "cancel" |
| `order-changed` | 412 | The caller's copy is old | Loads the order again, and asks the person again |
| `key-reused` | 422 | The same request key came with another order | Nothing. It is a bug in the caller |
| `still-processing` | 409 | The first request with this key isn't finished | Waits, then sends it again with the same key |
| `not-found` | 404 | No such order, or not theirs | Shows "not found", and never says which of the two |

**Lists of values.** Put the sentence into the contract from the first version: "New values may be added. Show an unknown one as 'Other'."

**Lists of things.** Write down a default page size, a maximum, the sort order, and one sign for the end, such as a missing token. A size above the maximum gets the maximum. Continue from the last item (a cursor), and don't count how many to skip (an offset). With an offset, an item that is added or removed between two pages makes the caller see something twice or never. Show a total only where it is cheap, and say that it can be out of date.

**Versions.** Show callers only the major version: in the address, in a header, or in the media type. The address is the easiest to see and to route, and puts the version into every link.

| Fine within a major version | A break |
| --- | --- |
| A new operation, a new thing, a new optional field | Anything removed or renamed. A rename is a removal and an addition |
| One more accepted value in a request | A new required field in a request |
| One more value in a reply, if the contract said that the list can grow | A field in a reply that may now be missing |
| | A new type or format for a field, even if it still parses |
| | A new default, or a new option whose default changes what happened before |
| | Paging on a list that had none |

The safe order for a break is always the same: add the new form beside the old one, move every caller, watch until nobody uses the old form, and only then remove it (expand and contract). Announce it with dates that fit the callers' releases, not yours. Your tests show that the server keeps the contract. They can't show that an outside caller copes with the new form. So publish an example reply, and let that caller run its own test on it before the server sends the first one.

## What to look for in a plan

| In the plan | Ask for |
| --- | --- |
| A verb in the address, such as `/createOrder` | A noun, and the right method |
| One address for each table, with fields named after columns | Names from the business |
| A `GET` that cancels, accepts or confirms, often behind a link in a message | A page that opens with `GET`, and a button that sends the change |
| Only success answers listed, or a success with `ok: false` | Every known refusal, with its status and type |
| An error with only a text | A stable type |
| A list without a page token, "because it is short" | Paging now |
| `offset` on a list that changes | A cursor on a sort order without ties |
| A `POST` that changes something and has no key, or a retry with a new key | One request key for each thing the user means to do, and the same key on every repeat |
| A renamed field in a reply | Both names, until every caller has moved |
| A name, a phone number or a reason in the address | The content of the request |
| A check of permissions in one entry, or only on the first page | One place that every path uses |
| A new operation that isn't in the design | A line in the design first, even if nothing breaks |

A checklist finds these. It doesn't find the two that matter most. Does the operation go through the part that guards the business rule? And who may call it?

## Watch for
- **A change that every check calls fine.** A second store opens, and a search without a store now returns both. An old page shows a free time, and doesn't say where. A new filter has to behave as before when nobody sends it.
- **A valid contract file for a bad API.** The file can't show that a read changes something, or that an error leaks.
- **A breaking change that is numbered as a small one,** without a recorded exception.
- **A framework's habits,** such as errors under status 200, or a description that gets generated and never reviewed.
- **The word REST.** Most people mean things and HTTP methods. In full REST, callers follow links that the server sends, so they don't have to know rules like "can still be canceled". It pays only if the callers are written that way, and it doesn't go together with generated client code.
- **A login scheme that is named in the contract.** Naming it doesn't make it strong enough for the data. What a login has to hold is in `cache/access/logins_and_sessions.md`.

## Example
A shop adds pickup in the store. Such an order has no `address`, and `delivery` gets the new value `pickup`.
- **The check says:** a break, because `address` may now be missing, and a warning, because `delivery` has a new value.
- **Option 1:** a new major version. It is clean, but every caller moves, and two versions run side by side.
- **Option 2:** stay in the version, release callers that can read such an order, and only then create the first one.
- **Option 3:** hide pickup orders from the old lists. Rejected, because the store has to see every order.
- **The owner chose option 2,** because the shop writes every caller itself. The design records it as an exception, and it ends with the first caller from outside.
- **The proof, agreed before the code:** every caller shows an order without an address and with an unknown delivery type, and no page from before that release is still open.

## Done when
- Every operation has its method, who may call it, every known answer, and what a repeat does.
- Every error type says when it happens and what the caller does next.
- Every list has a default size, a maximum, a sort order without ties, and one sign for the end.
- Every list of values in a reply says whether it can grow.
- It is written down who may see each private field.
- Style, version, actions and errors are decided once, each with its reason and what would change it.
- The callers, or whoever answers for them, have seen the contract.

## Then open
- `cache/contracts/contract_first.md` when callers can't change together with you, for the list of callers and what they expect.
- `cache/failure/resilience.md` for timeouts and retries.
- `cache/access/roles_and_rights.md` to decide who may see and do what, and `cache/risk/threat_modelling.md` for who could misuse it.
- `cache/contracts/event_driven.md` when nobody has to wait for an answer.
- `cache/data/schema_evolution.md` when stored records change along with the contract.
- `subjects/record_a_decision.md` for the style, and for every exception.
