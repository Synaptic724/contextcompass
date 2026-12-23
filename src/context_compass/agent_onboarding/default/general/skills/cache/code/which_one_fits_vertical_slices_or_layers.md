# Which one fits: Vertical slices or layers?

Purpose
- Choose how the code inside one application is grouped: by request, by kind of work, or hardly at all.

Use it when
- A part or a whole system needs a code structure, and the `code` setting is `open` or `choose`
- Feature changes keep crossing the same shared packages
- The same fix has to be repeated in one feature after another
- Somebody asks for slices or for layers, and nobody has named the changes that are coming

The options
- **A few named operations** (the plain way): one function for each request, also called a Transaction Script, plus the shared operations that the requests already need
- **Vertical slices:** everything that one request needs sits together: input, checks, decision, data access, result and tests. Only what has one common reason to change is shared
- **Layers:** the code is grouped by kind of work, across all requests: presentation, application (runs the use case), domain (the business rules) and data access

Ask first
- Ask for real changes, real requests and real failures, not for taste. Start with the first three questions, and skip what you already know.
- Give every option the same guarded write (a save that refuses a conflicting change), the same permission check, the same log and the same query before you compare them. No grouping provides these by itself. An option that drops one of them always looks cheaper.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| Take two changes that are likely to come. Which code changes together, and can one team make the whole change? | The form, the rules, the query and the tests of one request | Slices. Try one request before you move the rest |
| | One rule, one storage format or one way of showing things, for many requests at once | One shared home for it. If most changes look like this, layers |
| Which rules would be wrong if they changed separately? | One person decides the rule, and every request has to follow it from the same moment | One shared rule with one owner, in every option |
| | They look alike today, but they change for different reasons | Keep each one with its own request |
| If the second half of an action fails, what should the person still have? | What they had before | One guarded operation in one transaction. Two operations that each commit leave a gap, in slices and in layers |
| | The first half. The rest may follow later, and somebody can see that it is still open | Save the open work in the same commit, and do it later. This doesn't decide the grouping |
| Could each request simply be one function? | Yes. Each one can be understood and tested alone, with the shared checks that exist | A few named operations |
| | No. Functions that have nothing to do with each other repeat the same decisions | A grouping. Choose it from the changes and the sharing that you really see |
| How many ways lead to the same action? | Several, with the same promise, the same failures and the same effects | Several entry points to one operation, in every option. Grouping by screen or by channel copies the decision |
| | One of them asks a different question, or needs a different effect | An operation and a result of its own, maybe a slice of its own |
| How do we find everybody who reads the protected data, or who writes this fact? | One common path already limits and logs it | Keep that path, also inside slices |
| | Reports, scripts or jobs go straight to the tables | Fix that first. New folders don't |
| Does a duty cover every look at some data, such as logging it? | Yes, for every request that reads it | One shared read that checks and logs, in every option. It is easiest to hold in one data layer that every request passes through. In slices, it also takes a check in the build |
| Is it slow because of a long chain of general reads? | One focused query solves it | Give that query to every option, and compare what is left |

Where each one works best

| Option | Works best when | Doesn't when |
| --- | --- | --- |
| A few named operations | There is a handful of operations, one steady way in, one store and little policy | The functions start to repeat the same permission and timing decisions, and no place holds the rule |
| Vertical slices | Most changes are about one whole feature. The requests differ in forms, rules and queries. One team makes the whole change, and it notices when logic has to move to a shared place | Many requests write the same few sensitive facts, and the team has trouble finding and merging shared decisions. Or every screen is the same kind of form over a few records |
| Layers | Several callers use the same rules. Changes to storage, to presentation or to a common rule reach many requests for the same reason. Or the team relies on one shape that is the same everywhere | Every request has to pass through the same set of classes, and most of those only forward. Then a small feature change opens every layer |

| The change that is coming | Where it lands better |
| --- | --- |
| A new field, rule or query for one feature | Slices. It stays in one place, plus a migration when stored data changes |
| Another database, another mapping tool, another way to store a value | Layers. It stays in data access. In slices it reaches every one of them. If they already share one mapper, it is a tie |
| A rule that several requests have to follow, such as one cutoff time | A tie. It is one shared rule with one owner in both. Another rule that only has the same number stays apart in both |
| One channel that sends a value in a new form | A tie. A correct rule can still get a wrong value, so both need a test through that real route |
| A big business change, such as payments or a second location | A tie. It is large either way. Slices show every request that it touches. Layers give the rule one obvious home |
| A provider that is down, an import that failed | A tie. The recovery decides, not the folders |

- An area with deep, long-lived rules and many simple requests around it: slices at the edge, and one shared domain model or layers inside.
- The size of the team is only a hint. The direction of the changes decides more, and so does the team's ability to keep shared rules intact.
- When it is a tie, take what the team already has and can follow.

What each one costs

| | A few named operations | Vertical slices | Layers |
| --- | --- | --- | --- |
| Changing one feature | Few places to look. With many functions, it gets hard to see what is shared | One place. Copied rules, calls to other slices and a growing common folder undo that | Often every layer, and shared types that other requests use too |
| Changing a common rule or a storage format | Every function that has it | Every slice, unless a shared guard or mapper holds it | One place |
| Testing | One real route test, and a few tests of the rule | Every request through its real route, and every writer of each shared rule | Rules with plain values, and mapping on its own. Also the real wiring: each layer can pass alone while the route is put together wrong |
| Speed | One direct query | One query for each screen. All slices still share the database | The same query is possible. A general repository or forced forwarding can add calls |
| Release, restart and scaling | Together | Together | Together. A layer on its own host puts a network in between |
| Protected data | An explicit check and log. Every extra direct path needs the same | Each slice can ask for fewer fields. The reads are spread out, so somebody has to search for bypasses | One place can limit and log. A path around it, or a result that is too wide, still leaks |
| Keeping it healthy | Little, until unplanned sharing grows | Two lists, who writes what and what is shared, and steady refactoring | Removing wrappers that add nothing, and avoiding handoffs between people who each own a layer |
| The first release | Fast, and easy to check early | A whole first request without building every layer. The shared rule has to exist before the second request needs it | Fast when the team knows the layers. Every feature pays for every crossing |
| Keeping a promise | One guarded function can do it | One slice owns the effect of one request. Two chained slices leave a gap | One application operation can commit everything together. The layers alone don't say what commits, or what a job may write |

What combines, and what clashes
- **Combines:** layers inside one slice that has complicated rules. A simple query next to it stays one function
- **Combines:** slices inside modules that each hold a business area. The modules meet only through their public operations
- **Combines:** slices in one area and layers in another, when their changes differ
- **Combines:** separate code for reading and for writing, in every option. A separate store for reading is a further decision, because something has to keep it current
- **Clashes:** "every request passes through the same layers" with slices that use their own data operation. Decide which calls and which imports are allowed, and write it down
- **Clashes:** a private database for each slice with a rule that spans slices
- **Clashes in every option:** one action made of two operations that each commit

What would change the answer
- **From layers to slices:** recent feature changes keep touching common packages, and nothing that is really shared has changed. Move one request. Keep its guard and its route tests. See if the next change to it really stays in one place.
- **From slices to layers, or to a shared domain model:** an important rule keeps turning up in several handlers, one storage change needs the same fix many times, or real paths go around the privacy check. First pull out only that rule, that mapper or that check. Reorganize more only when most of the coming changes follow it.
- **To fewer boundaries:** it stays a handful of simple operations, and a short guarded path keeps the same promises. Remove a step that only forwards, without opening more data.
- **To a mix:** the important changes split by business area.
- **To another question:** the real need is a separate release, isolation from failures or a measured bottleneck. That is about deployment. First show what still fails with the same code and the same capacity.
- **Check it against history.** Count the folders that each of the last ten feature changes touched. Mostly one: the slices work. The same few every time: the code is still in layers, whatever the folders are called.

Then open
- `cache/code/vertical_slices.md` when slices win
- `cache/code/layered.md` when layers win
- `cache/storage/transaction_script.md` (developer) or `cache/storage/enterprise.md` (architect) when the plain way wins
- `cache/dependencies/which_one_fits_dependencies_inside_an_application.md` when the open question is which way the dependencies point
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md` when it is about separate releases or isolation
