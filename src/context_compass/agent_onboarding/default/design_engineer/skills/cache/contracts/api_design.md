# API design: docs version

Purpose
- Helps you describe what an API really does, and notice when the code and the contract have come apart.

Use it when
- A design entry says that the part uses API design, and you write a patch or compare that part with the code.

What to write down, and what shows that the code has left it
- **Each operation:** its method and address, who may call it, every status and error type that it really sends, and what a repeat does.
- **Each list:** the default and the largest page size, and what marks the end.
- **What no schema shows:** who may see a private field, how long request keys are kept, and which lists of values can grow.
- **Where the contract file is,** and which checks in the build hold the code to it.
- Read in this order: the contract, then the checks, then one handler from start to end.
- Sign: an operation, status, field or value that the contract doesn't mention. An addition counts too, even if it breaks nobody.
- Sign: a field that disappeared while a similar one appeared.
- Sign: a success status with `ok: false` or an error text inside.
- Sign: a `GET` handler that writes to the database. An entry in the access log is fine.
- Sign: a list without a page token, or `offset` on a list that changes.
- Sign: exception text in a reply, or a name or phone number in an address.
- Sign: a generated description and a hand-written one that disagree.
