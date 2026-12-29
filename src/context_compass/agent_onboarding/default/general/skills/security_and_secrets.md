

# security_and_secrets

Purpose
- Enforce a strict no-secrets-in-repo policy.
- Provide safe alternatives for secret handling during agent work.
- Define refusal conditions when a user requests unsafe storage.

Non-negotiable rules
- Never store secrets anywhere in the repo, including `agent_onboarding/`, `tickets/epics/`,
  `tickets/stories/`, `tickets/tasks/`, `tickets/epics/completed/`, `tickets/stories/completed/`,
  `tickets/tasks/completed/`, `artifacts/`, `user_defined/`, and `system_docs/`.
- The list above is illustrative, not exhaustive. **No path in this repository is a
  permitted location for a secret**, including one this list does not name.
- Never write secrets into tickets, docs, or logs.
- Never commit secrets, even temporarily, even in test data.
- If a user requests storing secrets in-repo, refuse and ask for a safe alternative.

What counts as a secret
- Credentials (API keys, tokens, passwords, cookies).
- Private keys, certificates, or access URLs with embedded credentials.
- Internal endpoints that include authentication material.
- Any value the user labels as secret/confidential.

Private details (not secrets, and still not for the repository)
- Documents, tickets, boards, templates and commit messages say structure: "the billing database", and
  never its address. That goes for private repositories too, because any of them can be copied or shared.
- Leave out hostnames, IP addresses, internal URLs, real account names and paths on one machine. Give each
  one a name, and keep what it stands for in the folder that `private_details.folder` in the config names,
  outside every repository.
- People's data stays where it is: names, addresses, orders and messages, also in an example, a log line or
  a screenshot. Make the example up.
- In a public repository, write no quotes from the user's chats, and no fault that somebody could use before
  it's repaired.

When a secret got out
- Tell the user at once: which one, and where it stands. Only they can replace it.
- Deleting it isn't enough, because git keeps it in the history and in every clone.

Approved alternatives
- Environment variables injected at runtime.
- OS keychain or secret manager (1Password, Keychain, Vault, etc.).
- CI/CD secret store or runtime injected config.
- Runtime-only prompts (no persistence, no logging).

Refusal protocol (required)
- State that storing secrets in-repo is not allowed.
- Provide at least one safe alternative and ask for confirmation.
- Do not proceed with any write that would persist the secret.

Logging and output hygiene
- Do not print secrets to stdout/stderr.
- If a secret appears in input, do not echo it back.
- Mask or omit secrets in examples and documentation.

References
- `AGENTS.MD`



