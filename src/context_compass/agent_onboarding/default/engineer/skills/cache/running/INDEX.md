# running: who looks after it once people use it, and what keeps it that way

For the developer. Open one of these, not all of them.

## How it's done

- `hand_it_over.md` (327 tokens): Handing it over: coding version
  - Show that others can run it without you, while you can still be asked.
  - Open it when: Your ticket says that somebody else takes over the running; or they have it already, and still come to you every day.
- `monitoring.md` (3,722 tokens): Monitoring: coding version
  - Build checks and alarms that tell a person about a failure before customers do, and that stay quiet the rest of the time.
  - Open it when: People wait for what your piece does, and nothing would tell anybody that it has stopped; or "Everything was green the whole time", and nothing had arrived since yesterday; or you add a nightly job, an outside service or a new path for users. Its check goes out together with it; or an alarm goes off every night, and people click it away; or the alarms are due for their look, once a quarter.
- `open_for_the_first_time.md` (2,393 tokens): Open it for the first time: coding version
  - Bring the old records over without losing or doubling one, and know at any moment whether you can still go back.
  - Open it when: A new system takes over from an old one, and its customers, orders or files have to come along; or orders keep coming in while the records move; or somebody says "the totals match", and wants to open; or a plan says "if it goes wrong, we go back", and doesn't say until when.
- `recovery.md` (2,656 tokens): Backup and recovery: coding version
  - Put a backup back so that people can work again, without sending, paying or selling anything twice.
  - Open it when: "The backup runs every night", and nobody has ever put one back; or the data is gone or damaged, and only the backup still has it; or "Last night's backup is back. Can we switch the jobs on again?"; or the first go-live is near, the last rehearsal was a year ago, or the way of storing has changed.
- `requests.md` (462 tokens): Requests: coding version
  - Build or carry out a request so that it happens once, for the right person, and changes nothing else.
  - Open it when: You build a button, a form or a script for something that people keep asking for; or the project manager hands you a request on the live system.
- `switch_off.md` (1,646 tokens): Switching something off: coding version
  - Take something out so that old cases still get an answer, and show that nothing uses it any more.
  - Open it when: Your ticket says that something ends, and nothing takes its place; or an old version, a switch or a trial has reached the day on which it goes; or you found code that seems to do nothing, and want to delete it.
