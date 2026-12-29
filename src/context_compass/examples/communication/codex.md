# How our agents message each other: Codex threads

Copy this page to `special_instructions/`, and set `agent_communication.backend: custom`.

1. **Sending and reading:** the message tools of the namespace that is really exposed here: `codex_app`, or an already configured `codex_bridge`.
   `list_threads` finds a thread, `send_message_to_thread` sends to it, `read_thread` reads it, and `wait_threads` waits for an answer. Read
   their schemas before use. That a tool was there in a prior session, or for another agent, doesn't mean that you have it.
2. **Names:** resolve the exact thread through `list_threads` before sending, with its `threadId`, and the `hostId` when the listing provides one.
3. **How you notice a message:** <does the thread get woken up, or do you look, and when?> When you expect a reply, use `wait_threads` with
   bounded waits and its cursor. New user input ends the wait. Don't poll aggressively.
4. **Who may write to whom:** only explicit human-authorized contacts: <every agent on this project's roster, or a list>
5. **When it doesn't answer:** look with `read_thread` whether the message has arrived before you send it again.
