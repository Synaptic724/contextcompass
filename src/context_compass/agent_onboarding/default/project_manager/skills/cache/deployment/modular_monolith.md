# Modular monolith: planning version

Purpose
- Cut the work along the modules, so that agents don't get in each other's way.

Use it when
- The design says that the system is a modular monolith.

What it changes in cutting, ordering and starting the work
- Keep each piece inside one module, where that works.
- Run pieces in different modules side by side, as long as no public interface changes.
- Run a changed public interface alone. It touches every caller, so list the callers on the ticket.
- Start with one complete path: a real way in, the owning module, the real database, a visible result.
- Plan one release for everything, with the jobs and the migrations.
- Stop a piece that needs another module's tables, and ask the architect.
