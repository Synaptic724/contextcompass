# Which one fits: A microkernel with plug-ins or an application with configuration?

Purpose
- Choose how people add or select a variation, and pay only for the independence that the product needs.

Use it when
- A provider, a format or a feature has to vary, and nobody has decided between settings, adapters and plug-ins.
- The project's `extension` setting is `open` or `choose`, and the part has something that varies.
- Someone asks for "extensible", "pluggable" or "let customers add their own".
- One part crashes or starves the rest, and someone proposes plug-ins as the cure.
- A settings file is growing expressions, permissions or code from outside.
- There is a plug-in system, but every plug-in ships with the application.

The options
- **Validated configuration**, the plain way: settings pick values, or switch on something that the application already does.
- **Built-in adapters behind an interface**: the application ships a known list of adapters, each one translating to one provider or technology. A setting selects one at startup.
- **A supervised built-in worker**: a known implementation runs in a process of its own, but it comes from the same release.
- **A microkernel with plug-ins**: packages that others write join through a versioned contract. The core (the part that works on its own) owns the contract, checks each package before it starts it, and works without any of them.

Ask first
- Two needs hide in this question. Settle each one on its own:
  - **Who can add a variation without the core team editing and releasing the product?** This decides between built-in code and plug-ins.
  - **What may a failure reach, or code that nobody on the team has read?** This decides which process the code runs in.
  - Loading code as a plug-in isolates nothing. A process of its own gives nobody an independent release.
- Ask about the next real variation, not about a possible one.
- When two options keep the same promises, take the one that the team can build and run with less effort.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| What is the next real variation? | A value, or an option that the application already has | Configuration |
| | A new provider or algorithm, with the same operation and the same kinds of result | A built-in adapter if one team ships it. A plug-in if other people really write or release it |
| | It changes what the core decides or promises | None of these yet. Change the core first |
| Can the supplier hand over values, a mapping or a finished result? | Yes | Take it through an agreed contract. Built-in code checks it and does the work |
| | No, the application has to run new code | Compare a reviewed built-in adapter with a plug-in. If the supplier can run the code elsewhere and return an agreed result, compare that too |
| Who writes it, who releases it, and who picks what runs? | The core team, in its normal release | Built-in adapters. Test only the combinations that the product supports |
| | Other people, on their own schedule, and each installation picks a different set | Plug-ins, with rules for admission and a range of supported versions |
| How long can a new variant wait before it takes effect? | Until the next restart or release | The smallest switch that does it. Plug-ins can wait for a restart too |
| | Old work has to finish on the old one while new work starts on the new one | Any option, but number each activation and record which work belongs to which |
| What must keep working when it fails or is missing? | The main operation. The optional effect can wait | A written path for "missing" and "failed", and saved work that somebody can see and pick up again |
| | The main decision can't be made without it | It isn't optional. Put the decision in the core, or treat the part as a required dependency |
| Why should it run in a process of its own? | It crashes, or its load starves the rest | A supervised built-in worker first |
| | It must not reach protected data | A runtime that enforces identity, permissions and limits. Plug-ins only if other people also write the code |
| What may the code read and change? | It gets a limited input and returns a proposal | The core checks the proposal and saves it |
| | It wants the main store, or protected data in bulk | Stop. Redraw the boundary before you accept any option |
| Who handles packages that no longer fit after an upgrade? | Nobody yet | One shared release. Or name that owner before you open an extension point |
| What happens to work that it took before it was switched off or timed out? | It may already have reached an outside provider | The same duty for every option: keep the request's key, the provider and the last known result, and settle it before you remove the way to ask |

Where each one works best

| Option | Works best when | Doesn't fit when |
| --- | --- | --- |
| Configuration | Sites or customers differ in values under the same rules, such as opening hours or one of three approved templates. The team can review the limits and refuse bad input | New behavior is dressed up as settings. An expression that runs, needs permissions or comes from outside needs checks, versions and rights like any code. An ordinary adapter is often the next step |
| Built-in adapters | There are several real mechanisms on a short list that the team controls. One contract and one set of tests cover them all, and a test can swap in one that fails | Outside people keep waiting for your release to get their code in |
| Built-in worker | The trouble is a crash or load, and no outside code is needed. The part gets its own resources and narrower permissions | The real bottleneck is shared. A worker can still exhaust the same database. And a restart doesn't settle a call whose answer got lost |
| Plug-ins | A stable core has more optional variation than its team can deliver, and installations need different sets | The domain or the permissions aren't understood yet, so the contract would freeze too early. Or every package follows your release anyway. One close call: when another plug-in is really coming, a light version can pay, with a list in the configuration and nothing installed while the system runs |

What each one costs
- Compare like with like. Give every candidate the same time limits, the same saved work, the same result for "we don't know" and the same recovery test. None of these needs a plug-in.

| | Configuration | Built-in adapters | Built-in worker | Plug-ins |
| --- | --- | --- | --- | --- |
| What you build | Allowed values, checks at the edge, an owner for the settings | An interface, the adapters, the choice at startup | Supervision, saved work that survives a restart, monitoring | A registry (the record of what was admitted or refused, and why), versioned contracts, a lifecycle (start, stop, retire), documentation for the people who write plug-ins |
| A new variation costs | A changed value | A code change and a normal release | A code change and a normal release | A new package and no core change, as long as the contract fits it |
| What gets hard to change | A growing pile of rules written as settings | Little. One team changes the interface and the adapters together | The connection to the worker, and its operating settings | The published contract, and every supported pair of versions |
| What to test | Defaults, bad values, the effect on records made under the old value | Every adapter against the same behavior, and the choice at startup | The same as an adapter, plus a real start, restart, interruption and recovery | Every plug-in against the same behavior, no plug-ins at all, refused packages, several at once, retirement, and each pair of versions that can meet |
| When it fails | A bad setting can silently switch off promised work, so refuse it early | It shares the fate of its process | It crashes and restarts alone | The core goes on if it has a path for a missing plug-in and the isolation is real. A refused version or a failed start is one more way to lose the feature |
| What it can reach | Only what the built-in code allows | Everything that its process can | What its own permissions allow | In the core's process: everything. A manifest only asks. Permissions decide |
| Speed | No change | An ordinary call | Copying and waiting between processes | Loading takes time at the start or at first use. A process of its own adds copying and waiting |
| Time to deliver | Fast | One normal release each | Extra work for the first boundary | Slow until the contract holds, then others deliver at their own pace |

What combines, and what clashes
- **Combines:** a setting that selects a built-in adapter. Its interface can become an extension point later. You add a registry, manifests (each package's description of itself) and a version around it. This works if the interface already keeps the provider's details out of the core.
- **Combines:** plug-ins at the optional edges of a modular monolith. The business modules stay required and ship together.
- **Combines:** a plug-in in a process of its own, for code that the team hasn't read. Loading and placing are two decisions.
- **Combines:** events, when the extension only reacts to something that is already saved.
- **Clashes:** events, when the core needs an answer. "Received" doesn't show that the effect happened. Give the request an owner and a way to ask for the result.
- **Clashes:** two packages that claim the same role. Choose one by name, or refuse both.
- **Clashes:** a plug-in that holds a broad database credential. No contract or registry can enforce what the permissions allow.
- **Clashes:** a time limit that is taken as a stop. It ends the waiting. The work can go on in the plug-in or at the provider.
- **Clashes:** a swap that forgets open work, even when only a setting changes. Stop giving the old one new work. Finish or record what is running. Keep the way to ask the old provider, because the new one can't answer for it. A rollback takes back nothing that already went out.

What would change the answer
- **From settings to built-in adapters:** a new variation needs different code or behaves differently at the provider, and your normal release is soon enough.
- **From adapters to plug-ins:** other people keep needing to deliver between your releases, and the contract holds still. Prove it first. Add one package without editing the core, run with none at all, and retire one while it has open work. If the core has to change each time, the contract is too early or the boundary is in the wrong place.
- **From a shared process to a worker:** a crash or load test shows that the main work doesn't survive. Try it with the adapter that you have. Code from outside also needs permissions that are enforced.
- **From plug-ins back to a configured product:** nearly every installation runs the same approved build, and every package follows your release. Keep the narrow interfaces, and settle old work before you drop support for a package.
- **Stay where you are** when both reach the same result with the same effort and the same controls. One refused version or one worker that is down says something about that implementation, not about the style.

Then open
- Configuration: nothing more to open, unless the settings say who may do what. Then it's `cache/access/roles_and_rights.md`. Write down each setting's allowed values, who may change it, and what happens to records made under the old value.
- `cache/dependencies/hexagonal.md`: built-in adapters behind an interface.
- `cache/deployment/modular_monolith.md`: a supervised worker from the same release.
- `cache/extension/microkernel.md`: plug-ins.
- `cache/contracts/a_package_for_others.md`: it's a library that others install, and strangers write their own version of a part.
