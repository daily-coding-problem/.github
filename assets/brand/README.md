# Daily Coding Problem brand kit

![Daily Coding Problem nine-panel brand system](brand-overview.png)

## Idea and repository evidence

**The practice journal.** LeetCode study plans and NeetCode solutions provide structure; Squidleet supports terminal practice; Neetleet connects problems to explanations. Paper, branching paths, numbered steps, and violet ink turn repeated problem solving into a deliberate daily ritual. Warm ivory and a small burnt-orange progress accent make the identity distinct from infrastructure and builder brands.

Reviewed on 2026-11-29: [Study plans](https://github.com/daily-coding-problem/leetcode-study-plans), [NeetCode 150](https://github.com/daily-coding-problem/neetcode-150), [Squidleet](https://github.com/daily-coding-problem/squidleet), [Neetleet](https://github.com/daily-coding-problem/neetleet), and [frontend](https://github.com/daily-coding-problem/frontend).

## Identity

Keep the existing organization avatar unchanged, including its proportions and colors. The avatar is the identity mark; the illustration is a supporting visual, not a replacement logo. Leave at least one quarter of the avatar width as clear space. The profile uses a 40 px avatar; use 48 px or larger for standalone applications when possible. Do not redraw the logo from the generated illustration.

**Promise:** Practice today. Think further.

**Core idea:** Small sessions. Lasting understanding.

**Audience:** For people building a problem-solving habit.

## Color

| Role | Hex |
| :--- | :--- |
| background | `#F6F0E4` |
| foreground | `#27213B` |
| muted | `#62596F` |
| rule | `#D8CEBC` |
| primary | `#5145DD` |
| surface | `#EAE2D2` |
| accent | `#B94D24` |

Use foreground for main copy, muted for supporting copy, and primary for small highlights. Rules and surfaces separate areas; they are not text colors. The unchanged avatar and illustration may contain additional legacy or material colors. The palette is a layout system, not a requirement to recolor the logo.

## Typography and layout

Geist is the primary face. Use weight 550–600 for headings, 400–500 for supporting copy, and short uppercase labels for navigation or detail. Font source and its SIL Open Font License are retained in [fonts/](fonts/). Exports outline all lettering, so viewers need no installed fonts.

The preview is 1200 × 630, with a minimum 32 px copy safety margin. The overview is 1600 × 1120 with a 3 × 3 grid. Keep the organization name readable at thumbnail sizes and repeat the core palette across all applications. Use the SVG for resizing and the PNG for GitHub and sharing.

## Voice

Encourage reasoning, comparison, and return visits. Avoid guaranteed interview outcomes, invented streak metrics, and claims that an email subscription is currently operating.

## Visual direction

Use the practice journal imagery. Keep one central idea, generous space, and fine detail that supports the subject. Avoid a shared template across the three organizations, pixel-art islands, generic AI gradients, stock dashboards, and unreadable fake interface text. Artwork is an original generated brand illustration; it is not a screenshot, architecture specification, or a measured product behavior.

## Assets and provenance

- [Social preview](social-preview.png) and [outlined SVG](social-preview.svg).
- [Brand overview](brand-overview.png) and [outlined SVG](brand-overview.svg).
- [Existing avatar](avatar.png), preserved byte-for-byte from the previous kit.
- [Original generated artwork](source/hero.png), produced with the built-in image generation tool on 2026-11-29; [exact prompt](source/prompt.txt) retained for future art direction.
- [Tokens](tokens.json) hold the exact palette, copy, principles, and layout direction. [Build source](build.py) defines compositions.
- [Font license](fonts/OFL.txt) and [third-party technology icon notice](icons/LICENSE.md) are retained. Technology SVGs are supporting assets rather than the main preview composition.
- [Checksums](checksums.json) cover distributed images, artwork, prompt, tokens, fonts, and supporting icons.

Existing organization marks remain the property of their owners. Font and third-party icon licenses are retained; this kit does not grant rights to third-party marks.

## Rebuild and verify

From the repository root:

```sh
python3 -m venv .venv
.venv/bin/pip install -r assets/brand/requirements.txt
.venv/bin/python assets/brand/build.py
.venv/bin/python assets/brand/build.py --check
python3 scripts/check.py
```

Install `rsvg-convert` from librsvg for exports. Rendering uses the retained font and local sources; generation is not needed to rebuild. Keep the pinned fontTools version and compare exports with `--check` before publishing. The standard-library validator checks integrity and links; it does not replace the render check.

The organization profile references the PNG through an absolute raw GitHub URL so it resolves from the organization landing page. Committing a PNG does not set GitHub's repository-level social-preview metadata: upload `social-preview.png` in the repository's Settings → General → Social preview when that separate sharing image is needed. GitHub may cache previously rendered images.
