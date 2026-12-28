# The same everywhere: coding version

Purpose
- Get the same program on every computer: the same versions, without a compiler, and with nothing lost when it starts anew.

Use it when
- "It builds on my machine only." Or it's green here, and the server says `SyntaxError`.
- "`pip` wants a compiler."
- "Since the restart, all uploads are gone."
- The same commit gives something else today than last week.
- You write a Dockerfile, an installation or the list of packages.

## Don't use it when
- You want a newer version of something. That's `cache/practices/update_a_library.md`.
- One build gets checked, and goes to every place. That's rule 4 in `cache/practices/ci_cd.md`, and it removes most of these differences. This page is about what goes into that build, and about your own computer.
- Two places differ in data, keys or suppliers. That's `cache/practices/a_place_to_try_it.md`.

## What has to be fixed

| What | How | What moves without it |
| --- | --- | --- |
| Packages, and what they bring along | A lock file, with the version and the hash of each | Each installation takes today's newest |
| The language | One exact version, such as in `.python-version`. The lock doesn't say which one runs it | It's whichever lies on that computer |
| The system below | The image by its digest: `python:3.13-slim@sha256:...` | The tag points to another image next month |
| The system's own packages | Build once, and take that image everywhere | `apt-get install` takes the versions of the day, also on a fixed image |

A digest keeps repairs out as well. So something has to propose new ones, such as Dependabot.

## What it looks like

```bash
uv lock                        # only whoever changes a package
uv sync --locked --no-build    # everywhere else
pip install --require-hashes --only-binary :all: -r requirements.txt    # the same with pip
npm ci                         # the same for JavaScript
```

- **`--locked` stops when the lock is older than your list of packages. `--frozen` doesn't look.** A package that somebody has just added is missing then, and the installation says that all is well.
- **A lock that was made on Windows isn't one for a Linux server,** unless the tool locks for all systems. Packages differ by system.
- As of December 2026, Python has a standard form, `pylock.toml`. uv has its own file for all systems at once, and exports the standard one. pip writes and reads it as an experiment, for one system and one Python.
- The lock is in git. Its hashes notice a file that was swapped under the same number. `.venv` isn't in git, and stands in `.dockerignore`, because it holds the paths of one computer.

## When `pip` wants a compiler
It found no ready build (a wheel) that fits, so it tries to build one here.

1. `pip debug --verbose` lists what this computer takes. Compare that with the file names on the package's page. `cp313-cp313-manylinux_2_28_x86_64` means Python 3.13, on a Linux with glibc 2.28 or later, on that processor.
2. The usual reasons: Python is newer than the package's last release. The image is Alpine, which needs `musllinux`. The processor is another one, such as ARM. Or pip is old, and doesn't know the name.
3. The ways out, cheapest first: a newer pip. A version of the package, or of Python, that has a file for you. An image with glibc, such as `-slim` instead of `-alpine`. At last, build it once, in a first stage with the compiler, and copy only the result into the image.
4. Never put a compiler on the live server. It would take today's build tools, which no lock holds, and run a stranger's code there.
5. Ask before the server does. `uv pip compile --python-platform x86_64-manylinux_2_28 --python-version 3.13 --only-binary :all: requirements.in` fails when a file is missing. `pip download --platform` asks the same, but takes only the names that you give it. With `manylinux_2_28` alone, a file for the older `manylinux2014` counts as missing, although it would run.

## Rules for the code

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The tests run on the oldest version of the language that counts, and on the newest.** `requires-python` names the oldest | A check of the grammar misses things. Python's own parser, set to 3.10, lets `f"{x["a"]}"` pass, which is an error up to 3.11. And it doesn't ask whether a function was there yet | `SyntaxError`, on the server only |
| **Names of files stand in the code as on the disk** | Windows and macOS take `logo.png` for `Logo.png`, and Linux doesn't. When only the capitals change, git on Windows notices nothing. Use `git mv` | A picture is missing, on the server only |
| **`.gitattributes` sets the line ends:** `* text=auto` and `*.sh text eol=lf` | A script with Windows line ends fails in a Linux container. Git Bash on Windows runs it all the same | It worked when you tried it |
| **Every `open()` names its `encoding`** | Up to Python 3.14, Windows takes its own set of characters. From 3.15 on, it's UTF-8 everywhere | Wrong letters, and no error |
| **Sort what a folder lists** | Python doesn't promise an order | Right here, by chance |

As of December 2026, Python 3.11 is the oldest one with repairs, until October 2027. But what runs on the server decides.

A test can ask for the capitals on Windows too. Give it each file name that stands in a template or a setting:

```python
from pathlib import Path, PurePosixPath


def stands_like_this(root: Path, name: str) -> bool:
    """Is the file there with exactly these capitals? On Windows, `exists()` doesn't ask."""
    folder = root
    for part in PurePosixPath(name).parts:
        if part not in {entry.name for entry in folder.iterdir()}:
            return False
        folder = folder / part
    return True
```

## What a container loses

| Where something was written | The program crashes, and starts again | A new version comes |
| --- | --- | --- |
| In the container | Docker: it's still there, unless it was started with `--rm`. Kubernetes: gone. Cloud Run: gone, and until then it used up memory | Gone |
| In a volume without a name | Still there, unless it was started with `--rm` | `docker compose up` keeps it. After a `down`, the next `up` doesn't find it any more |
| In a volume with a name | Still there | Still there, on this one computer |
| In a database or an object store outside | Still there | Still there, for every copy |

- **So in Docker, it survives every restart, until the first update.** When the image or a setting has changed, the next `docker compose up` makes a new container.
- **What has to live outside:** uploads, a database file, keys that the program makes at its first start, who is signed in, when a job last ran, half-done work. Ask of each container: could I delete it right now?
- A volume isn't a backup. And with copies on two computers, each one has its own, so uploads belong into an object store.
- A volume that has something in it hides what a newer image brings in that folder.
- By default, Docker keeps everything that a program prints, without a limit. Set one, or the disk fills up.

**When it's gone already,** and it was people's work, it's an incident (`team_onboarding/default/software_development/general/team/incident_loop.md`). Nobody cleans up: no `prune`, no `docker compose down`, and no `up`. Even without `--volumes`, `down` deletes the containers and what was written in them, and `up` replaces them when something has changed. `docker ps -a` shows whether the old container is still there, and `docker cp` takes files out of it, even when it's stopped. `docker volume ls` shows the volumes without a name too, under a long random one. After that, it's the backup.

## Tests that prove it
- A fresh clone, in a container with the server's image: installation and tests pass, and there's no compiler in it.
- Add a package to the list, and not to the lock. The installation stops.
- Upload a file, run `docker compose up --force-recreate`, and open it again.

## What a break looks like

| You see | Look here first |
| --- | --- |
| A package is missing, on the server only | It was installed by hand here, or the lock is old |
| "Not found", and the file is there | Capitals, or the line ends in a script's first line |
| The image doesn't start on the server | It was built for another processor |

## When to push back
- Several copies, and a folder for uploads. Show the upload that the second copy doesn't find.
- Alpine, to save space. Show the packages that have no ready build there.
- "It has to run on all systems." Each one needs its own checks. Ask which one is really used.

## Done when
- A fresh clone installs from the lock, without a compiler, on the server's system.
- The oldest and the newest version of the language are green.
- You have deleted the container once, and nothing was missing.

## Then open
- `cache/practices/update_a_library.md` when the lock has to change
- `cache/practices/ci_cd.md` to build once, and to carry that one build on
- `cache/running/recovery.md` for the backup of what lives outside
- `subjects/find_the_cause.md` when both sides are the same, and it still fails
