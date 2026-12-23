# Microservices: planning version

Purpose
- Plan each service's work so that it can ship without waiting for another service.

Use it when
- The design says that a part runs as its own service.

What it changes in cutting, ordering and starting the work
- Give each piece one service and one release. A feature that crosses services becomes one piece for each, built against the agreed contract, and one that joins them on the real path, as early as it can. The last one switches it on.
- A changed contract takes three pieces: both forms work, the callers move, the old form goes when no caller or waiting message needs it.
- The ticket names the versions to work with, and the person or outside team that runs the service.
- If two services always ship together, show the architect the releases.
