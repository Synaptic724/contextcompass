# Layered architecture: docs version

Purpose
- Compare the layers and the allowed skips with the code, and then follow one real request through.

Use it when
- The design entry or the ticket names layers, and a change adds a route, a job, an export or a direct read
- Somebody asks whether the code still follows its layers

What to write down, and what shows that the code has left it
- **Which package belongs to which layer, and what that layer decides.** The code has left it when a package fits no layer, or when a limit, a duration or a permission is worked out in a screen, a job or a mapper.
- **Which layer may use which.** Say whether that covers imports, calls or both. The code has left it when an import isn't in the table, also through a helper or a relative import.
- **Each allowed skip: one caller, one operation, the exact fields.** The code has left it when somebody else uses it, or when it returns or promises more than before.
- **Every way in:** routes, links, replies, jobs, imports and scripts. The code has left it when one of them reads or writes without the application operation, and no skip allows that.
- **Where each shared rule is enforced, and what commits together.** The code has left it when one operation uses several data methods that each commit.
- **Then follow one real request.** Start at the handler or job that really runs, with its wiring. Go on to the saved rows, and to what the caller gets. Imports don't show an object that is connected at startup, raw SQL in a job, or a cache that answers first.
- **Before you report a difference,** make sure that both sides are the same version, and that each package is mapped to the right layer. Then say which kind it is. The code broke the design: the code gets fixed. An agreed change never reached the design: the architect brings the design up to date, and names the decision. The design never said: ask the architect. Don't redraw the table to fit a bypass.
