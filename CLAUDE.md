# CLAUDE.md

## Purpose

A public demo that shows, stage by stage, how to write a high-quality DESIGN.md and a small design system that AI tools follow when they build screens. The product it serves is a data analysis agent web app (DESIGN.md §1). This repository, its conversations and every tool run in them are public.

## Files

| File | Contents | Status |
|---|---|---|
| `DESIGN.md` | The design system: how to use it, product context, principles, tokens, components, the preview page, verification. Source of truth. | Complete (§0–§6), reviewed in stage 5 |
| `DECISIONS.md` | Dated, append-only log of decisions and their reasons. | Ongoing |
| `CLAUDE.md` | This file: purpose, layout, working rules. | — |
| `README.md` | For visitors: what this is, the files, how to open the preview and run the checks. | Stage 5 written |
| `tokens.css` | CSS custom properties that mirror DESIGN.md §3, light, dark and reduced motion. | Complete |
| `preview.html` | One page that renders every token and every component state in both themes (DESIGN.md §5). Opens from the folder; loads only `tokens.css`. | Complete, reviewed in stage 5 |
| `scripts/check_tokens.py` | Compares `tokens.css` with DESIGN.md §3, computes contrast and color-vision results, checks what §4 states (states, status indicator, icons, rules, raw values, layout), and generates the §3 and §4.0.2 tables and the contrast block in `preview.html`. Python standard library only. Loads `scripts/check_preview.py` and runs it, so one command runs every check. | Complete |
| `scripts/check_preview.py` | Checks a to g of DESIGN.md §6: the preview against the document (coverage, tokens only, self-contained, structure, direction, motion) and the cross-references between the documents. Run through `check_tokens.py`, never on its own. | Stage 5 written |

## Stages

1 Context, principles, outline · 2 Tokens · 3 Components · 4 Preview page · 5 Review.
After each stage: commit, push, stop and wait for review. Do not start the next stage unasked.

## Checks

Run from the repository root. Python standard library only. DESIGN.md §6 says what each check covers and what still needs a person.

- `python3 -I scripts/check_tokens.py`: every check (1 to 11 and a to g). Commit only when it exits 0.
- `python3 -I scripts/check_tokens.py --write`: also regenerates the §3 and §4.0.2 tables in DESIGN.md and the contrast block in `preview.html`.
- `python3 -I scripts/check_tokens.py --self-test`: confirms each check fails on a copy broken on purpose, held in memory. Run it after changing a check.

## Working rules

- Write files, commit messages and replies in English. A commit message is one line.
- Record every decision in DECISIONS.md with the date and the reason.
- DESIGN.md wins. If another file disagrees with it, fix that file, or record a decision and change DESIGN.md first.
- After changing a token, a state, an icon or §4: change DESIGN.md first, then `tokens.css`, then run `python3 -I scripts/check_tokens.py --write` and `python3 -I scripts/check_tokens.py`. Commit only when the second exits 0.
- If `preview.html` shows a component or token differently from DESIGN.md, fix the page, or record a decision and change DESIGN.md first. The page's contrast block is generated: never edit it by hand. After changing the page, run `python3 -I scripts/check_tokens.py`.
- A new component, state or variant goes into the DESIGN.md §4.0 Component IDs table first; a new number or page property in the page's CSS goes into the §5.2 lists first.
- Work only inside this folder. Do not read or print other folders, the home folder, global settings or environment variables (no `env`, no `echo $PATH`).
- Use relative paths in shell commands. Do not use commands that print file owners, such as `ls -l`.
- Do not install packages. Use only Markdown, JSON, CSS and HTML; scripts use only the Python standard library.
- No external fonts or CDNs. System fonts only.
- Do not change `git config`. Do not commit `.claude/`, `.mcp.json` or `.gitignore`: stage files by name, never `git add -A` or `git add .`.
- Never use `git push --no-verify`. If the pre-push check blocks a push, stop and report what it flagged.
- cxthub MCP tools: read only this repository's records. Never list other repositories.
