# Daily Coding Problem brand kit

![Daily Coding Problem brand overview](brand-overview.png)

## Idea

The name is the logo. *Problem* and *Daily* cross *Coding* in a crossword, and
the last square is always open, with a cursor waiting in it. A crossword is a
puzzle people return to every day, which is the habit this project supports.

**Promise:** There’s always one square left to fill in.

**Audience:** People building a problem-solving habit for coding interviews.

## Identity

- **Avatar:** D, C, P and one open square. Use it at 32 px or larger where you
  can; the letters soften below that, though the violet square still reads.
- **Wordmark:** use the crossword at 400 px wide or larger, and set the full
  name in plain text beside it, because the open square hides the final G.
- **Open square:** one per composition, always violet, always last in its word.
- Keep a quarter of the avatar's width clear around it. Do not recolor, rotate
  or fill in the open square.

## Color

| Role | Hex | Use |
| :--- | :--- | :--- |
| paper | `#FFCDB8` | Backgrounds |
| ink | `#17121F` | Lettering and square outlines |
| square | `#FFFFFF` | Squares and alternate backgrounds |
| cursor | `#5145DD` | The open square, and one supporting area at most |

Set text in ink on paper or white, and in white on violet.

## Typography

Libre Franklin: weight 800 for the name, headings and letters in squares, 400 to
500 for supporting copy. Exports outline all lettering, so viewers need no
installed fonts.

## Repository covers

Each cover shows a project's name, one line about it, and a short entry whose
last letter is the open square. To add one, add it to `covers` in
[tokens.json](tokens.json) and rebuild. Keep entries to nine letters or fewer;
shorten a longer name to its most recognizable word.

## Voice

Plain and brief, like a good clue. Avoid guaranteed interview outcomes, invented
streaks, and claims that an email subscription is currently operating.

## Assets and provenance

- [Avatar](avatar.png) and [SVG](avatar.svg)
- [Banner](social-preview.png) and [SVG](social-preview.svg)
- [Overview](brand-overview.png) and [SVG](brand-overview.svg)
- [Covers](covers)
- [Tokens](tokens.json) hold the palette and copy; [build.py](build.py) holds the compositions.
- [Libre Franklin](fonts/LibreFranklin.ttf) 3.000 comes from the
  [Google Fonts repository](https://github.com/google/fonts/tree/main/ofl/librefranklin),
  retrieved on 2026-12-26, under the [SIL Open Font License](fonts/LibreFranklin-OFL.txt).
- [Checksums](checksums.json) cover the exports, fonts, tokens and retained files.

The previous identity's Geist font, technology icons and illustration remain in
`fonts/`, `icons/` and `source/` with their licenses. No current export uses them.

## Rebuild and verify

From the repository root:

```sh
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py
.venv/bin/python assets/brand/build.py --check
python3 scripts/check.py
```

Install `rsvg-convert` from librsvg for exports. The validator checks integrity,
dimensions and links; it does not replace the render check.

The organization profile loads images through absolute raw GitHub URLs, so they
appear once the files are on `main`. GitHub may cache earlier versions for a while.
