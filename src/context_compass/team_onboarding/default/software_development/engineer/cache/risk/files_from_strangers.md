# Files from strangers: coding version

Purpose
- Let people send a file without handing them the server, the disk or the browser of the next visitor.

Use it when
- "People should be able to upload a photo." Or a CV, an attachment, a ZIP.
- You are about to use the name, the ending or the `Content-Type` that came with a file, or `extractall`.
- An upload works here, and the live server answers 413.
- An uploaded photo lies on its side, or shows where somebody lives.

Don't use it when
- A partner's program sends it, as agreed. That's `cache/data/files_in_and_out.md`. When anybody can upload a table, you need both: this page for the door, and that one for the rows.
- The question is what a language model does with the text in it. That's `cache/language_models/text_from_outside.md`.
- Somebody has already got in this way. `team_onboarding/default/software_development/general/team/incident_loop.md` comes first.

What it looks like in code

**Three things come with a file, and all three are claims:**

| Claim | What it can be | What you do |
| --- | --- | --- |
| The name | `../../app.py`, `NUL`, `photo.jpg.exe`, 5,000 characters | Store the file under a name that you make up. Theirs is a text for showing |
| The kind | A page with a script that begins like a PNG | Read it with a program that may open only the kinds on your list. Keep what that program makes of it |
| The size | A picture of 49 KB with 400 million pixels. A ZIP of 195 KB with 200 MB in it | Set limits at the front door, before the pixels are read, and before unpacking |

The samples belong together. A photo becomes a new one, here with Pillow:

```python
import struct
from io import BytesIO

from PIL import Image, ImageOps

MOST_PIXELS = 60_000_000  # from the design


class RefusedError(Exception):
    """The person who sent the file may read the reason."""


def new_photo(sent: bytes) -> bytes:
    """Return a new JPEG of the same picture: upright, and without the place, the author or a comment."""
    try:
        with Image.open(BytesIO(sent), formats=("JPEG", "PNG", "WEBP")) as picture:
            if picture.width * picture.height > MOST_PIXELS:
                raise RefusedError("The picture is too large.")
            clean = ImageOps.exif_transpose(picture).convert("RGB")
    except (OSError, ValueError, SyntaxError, TypeError, AttributeError, struct.error,
            Image.DecompressionBombError) as error:
        raise RefusedError("We can't read this picture.") from error
    clean.info.clear()  # a comment would come along otherwise
    out = BytesIO()
    clean.save(out, "JPEG", quality=85)
    return out.getvalue()
```

An archive is unpacked under your own names, into an empty folder that goes away when anything fails:

```python
import secrets
import shutil
import zipfile
from pathlib import Path


def unpack(archive: zipfile.ZipFile, folder: Path, most_files: int, most_bytes: int) -> dict[str, str]:
    """Return the new names, each with the one that stood in the archive."""
    entries = [entry for entry in archive.infolist() if not entry.is_dir()]
    if any(entry.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED) for entry in entries):
        raise RefusedError("We can't open this kind of archive.")
    if len(entries) > most_files or sum(entry.file_size for entry in entries) > most_bytes:
        raise RefusedError("There is too much in this archive.")
    names = {secrets.token_hex(16): entry for entry in entries}
    for name, entry in names.items():
        with archive.open(entry) as source, open(folder / name, "xb") as target:
            shutil.copyfileobj(source, target)
    return {name: entry.filename for name, entry in names.items()}
```

Python never writes more than the size that the archive names. When more is in it, it raises `BadZipFile`, unless somebody has forged the checksum too. In memory, it can still get far larger: with bzip2, LZMA or Zstandard, 830 bytes took 2 GB. That's why the sample takes only the two ordinary kinds. Python closed this hole in 3.10.22, 3.11.17, 3.12.15, 3.13.16, 3.14.8 and 3.15. A damaged archive can also raise `zlib.error`, and a locked one `RuntimeError`. In another language, count while you unpack. Office files are archives too.

When you hand a file out, check first who is asking. Then these lines make the browser save it and run nothing. An `<img>` on your page can still show it, and one on somebody else's site can't:

```
Content-Type: <the kind that you found out>
X-Content-Type-Options: nosniff
Content-Security-Policy: default-src 'none'; sandbox
Cross-Origin-Resource-Policy: same-site
Content-Disposition: attachment; filename="download"; filename*=UTF-8''<their name, encoded>
```

In Python, `urllib.parse.quote(name, safe="")` encodes the name. Without it, a line break in there begins a header of its own.

Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The design lists what you take,** and everything else is refused, in a sentence that helps | A list of what is forbidden always lacks something | An SVG counts as `image/`, and runs a script when somebody opens it |
| **Make a new file where you can. What you can't make new is only for saving** | A PDF can start something, and its first bytes don't show it | It opens inside your page, in your name |
| **It lies where nothing runs it and no address leads to it:** outside the web folder, or in a private bucket | A web server runs what lies in its folder | `uploads/x.php` is a page of yours |
| **Arrived and checked are two places** | With a direct upload to a bucket, the file is there before your code sees it. The address works until it runs out, and a second file replaces the first | People open what nobody has checked |
| **The work on it runs apart:** no network, no keys, limits on time and memory | The program that reads pictures has holes of its own. Pillow 13 closed one for JPEG in October 2026 | One picture stops the shop, or gets in |
| **A scanner is extra.** "Clean" isn't proof | It finds what is known already. ClamAV, for example, counts a file over 100 MB as clean, and says nothing about encrypted ones, unless you change that. A public service gets to see the file | Everybody trusts a file that nobody has read |

**Set each limit yourself.** Without your setting, as of December 2026:

| Where | What it does |
| --- | --- |
| nginx | Takes 1 MB, and answers 413 to a larger photo. The browser can't show that properly |
| Django 6.1 | Doesn't count files in its limit |
| Flask 3.1, FastAPI | No limit. Set `MAX_CONTENT_LENGTH`, or `max_body_size`, new in November 2026 |
| A signed address for a bucket | Names no size by itself. A form with a signed policy has `content-length-range`, at Amazon and at Google. Google also has a header that you can sign along, `x-goog-content-length-range` |
| Pillow 13 | Warns above 89 million pixels, and stops at twice as many |

Steps
1. Ask the architect what isn't in the design: which kinds, how large, how much for each person, who may send and see it, how long it stays, and what happens with a harmful one.
2. Set the limits from the outside in. Try the largest file that is allowed through each way in.
3. When you hand over, say where the files lie, that the backup has them, and which library reads them. Its updates are urgent.

Tests that prove it

| Try | You should see |
| --- | --- |
| A photo that was taken sideways, with its place in it | Upright, and no place in the new file |
| A page called `photo.jpg`, and an SVG with a script | Refused, with a sentence |
| 400 million pixels, and a ZIP full of zeros, also one that was packed with bzip2 | Refused, and the memory stays flat |
| A name with `../`, a quote and a line break | Your own name on the disk, and one whole header |
| Somebody else's file | Refused |
| The EICAR test file: alone, in a ZIP, and in a ZIP above the scanner's limit | Found, or held. Never "clean" |

What a break looks like
- `content_type.startswith("image/")`, or a check on the ending alone.
- `Image.verify()` as the proof. It doesn't read the pixels.
- The upload folder lies inside the folder for scripts and styles.

When to push back
- "All kinds of files." Ask which ones people really have, and bring what each one costs.
- People should see an uploaded page or SVG right on the site. That takes a domain of its own. An ordinary subdomain isn't enough.

Watch for
- **HEIC.** iPhones store photos that way. Whether one arrives as HEIC or JPEG depends on the version of the browser, and Pillow needs a package for it. Read it, or say in the refusal what to do.
- **`MPO`.** Pillow reports that for some JPEGs from phones. So don't compare the format with "JPEG".
- **Python 3.10.** Pillow 13 needs 3.11 or newer, so an older project doesn't get its repairs any more.
- A photo with a color profile of its own changes its colors when the profile goes. Turn it into sRGB first. A transparent PNG becomes solid, and shows what lay hidden below.
- What a law says about such files isn't covered here, such as illegal pictures or the rights of others. Ask the owner, and give people a way to report one.

Done when
- Nothing that came with a file decides where it lies, what it's called there, or how it's opened.
- Every test above has run in the test place, behind the same front door as on the live system.
- Each file has a day on which it goes, and something deletes it.

Then open
- `cache/access/roles_and_rights.md` for who may see it.
- `subjects/work_in_the_background.md` when the work on it takes longer than people wait.
- `cache/practices/the_same_everywhere.md` when uploads are gone after a restart.
- `cache/data/deleting_personal_data.md` for photos of people, and their end date.
