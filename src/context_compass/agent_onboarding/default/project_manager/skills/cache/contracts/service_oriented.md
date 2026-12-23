# Service-oriented design: planning version

Purpose
- Plan work on a shared contract so that a change never surprises a consumer.

Use it when
- Several parts call the same service, and its contract is new or changes.

What it changes in cutting, ordering and starting the work
- Once the contract is agreed, the service and each consumer can be pieces of their own, built against fakes.
- A change reaches all consumers at once. Take their list from the design, and ship those that must change together with the service.
- An outside consumer can't move with your release. Plan the new contract beside the old one, then the move, then removing the old one.
- A process across services needs a piece for what happens when it stops halfway.
