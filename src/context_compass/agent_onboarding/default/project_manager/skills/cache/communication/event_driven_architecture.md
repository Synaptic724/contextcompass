# Event-driven architecture: planning version

Purpose
- Order the work so that no reader meets an event that it can't read

Use it when
- A ticket adds or changes an event that goes from one program to another, or adds a reader. Inside one program, `cache/contracts/event_driven.md` is enough

What it changes in cutting, ordering and starting the work
- Take the readers from the design's list of events, and name them on the ticket. The code doesn't show them
- When an event changes, plan its readers before its writer. The writer can go first only when it keeps publishing the old form beside the new one. The new behavior opens after both. Removing the old form comes last, when no kept event needs it
- A new reaction is its own piece. The part that publishes doesn't change
- The first flow takes longest: safe publishing and catching up come with it
- Close a piece on what people see, not on "published"
