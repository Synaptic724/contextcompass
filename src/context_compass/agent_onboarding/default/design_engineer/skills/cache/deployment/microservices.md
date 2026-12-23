# Microservices: docs version

Purpose
- Record what each service promises, owns and supports, and compare it with what really runs.

Use it when
- A service gets a new contract, version, event, store, caller or operator.
- Someone says that a service can ship alone, and nobody has shown it.
- A capability moves from one program to another.

What to write down, and what shows that the code has left it
- For each service: why it is separate, the facts that only it changes, the accounts that can write them, and which person or outside team can recover it.
- For each operation: who may call it, every result, what a repeat gets and for how long, and how a caller asks about an unknown result.
- For each event: who sends it, what has happened when it is sent, its version, whether it carries the full state or only the change, and who consumes it.
- The supported versions: the oldest caller, the oldest event that can still wait in a queue, and what ends each one.
- During a move: which group of records belongs to which side, and since when. Work that was accepted under old terms keeps them.
- Keep the promise and the observation apart. "Notices owns the messages" is a promise. "Version 14 of Notices runs, and a support script writes the messages too" is an observation, with its date.
- Check four things. Deployment: which versions run, and when this service last shipped alone. Data: which accounts can write which tables, with jobs and support tools. Behavior: one request, its repeat and a lost reply. History: which decision was in force when a record was made.
- The code has left the design when:
  - two services always ship together, or share a migration
  - a report, a script or an account reaches another service's tables
  - a reader requires a field that older events lack
  - an event keeps its name and changes its meaning
  - a timeout is shown as a failure, or a repeat gets a new key
  - a gateway or a broker makes a business decision
  - nobody answers for a stuck queue
- Two images or two boxes on a drawing prove packaging. A green health check proves that a process answers. Neither one shows independence.
