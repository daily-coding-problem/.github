# Daily Coding Problem · GitHub profile

The public organization profile is [profile/README.md](profile/README.md).

This repository contains the **Crossword** brand system: the avatar, the banner, repository covers and a one-page overview.

![Daily Coding Problem brand overview](assets/brand/brand-overview.png)

## Brand kit

- [Brand guide, usage and provenance](assets/brand/README.md)
- [Avatar](assets/brand/avatar.png) — 1024 × 1024 PNG
- [Banner and social preview](assets/brand/social-preview.png) — 1280 × 640 PNG
- [Repository covers](assets/brand/covers) — 800 × 400 PNG
- [Overview](assets/brand/brand-overview.png) — 1600 × 1120 PNG
- [Palette, clues and cover copy](assets/brand/tokens.json)
- [Editable build source](assets/brand/build.py)

## Check and rebuild

```sh
python3 scripts/check.py
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py --check
```

The export step requires `rsvg-convert` from librsvg. Edit the tokens and run
`.venv/bin/python assets/brand/build.py` to rebuild every export and its checksum.
The validator uses only Python's standard library.

CI and the native check verify asset integrity and local links. Before publication,
run the render check above, then verify the outgoing commit in isolation:

```sh
flox activate -- python3 scripts/check.py
bellows verify --repository daily-coding-problem/.github --profile native \
  --base origin/main --head HEAD --mode head
```

Retain the passing native receipt for the outgoing commit before pushing or merging.

Two images are set by hand in GitHub, separately from this repository's files:
upload `avatar.png` as the organization's profile picture, and `social-preview.png`
under a repository's Settings → General → Social preview.
