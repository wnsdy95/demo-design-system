# CLAUDE.md

## Purpose

A public demo that shows, stage by stage, how to write a high-quality DESIGN.md and a small design system that AI tools follow when they build screens. The product it serves is a data analysis agent web app (DESIGN.md §1). This repository, its conversations and every tool run in them are public.

## Files

| File | Contents | Status |
|---|---|---|
| `DESIGN.md` | The design system: how to use it, product context, principles, tokens, components, the preview page. Source of truth. | Stages 1–4 written (§0–§5) |
| `DECISIONS.md` | Dated, append-only log of decisions and their reasons. | Ongoing |
| `CLAUDE.md` | This file: purpose, layout, working rules. | — |
| `README.md` | Repository title. | — |
| `tokens.css` | CSS custom properties that mirror DESIGN.md §3, light, dark and reduced motion. | Stages 2–4 written |
| `preview.html` | One page that renders every token and every component state in both themes (DESIGN.md §5). Opens from the folder; loads only `tokens.css`. | Stage 4 written |
| `scripts/check_tokens.py` | Compares `tokens.css` with DESIGN.md §3, computes contrast and color-vision results, checks what §4 states (states, status indicator, icons, rules, raw values, layout), and generates the §3 and §4.0.2 tables and the contrast block in `preview.html`. Python standard library only. | Stages 2–4 written |

## Stages

1 Context, principles, outline · 2 Tokens · 3 Components · 4 Preview page · 5 Review.
After each stage: commit, push, stop and wait for review. Do not start the next stage unasked.

## Working rules

- Write files, commit messages and replies in English. A commit message is one line.
- Record every decision in DECISIONS.md with the date and the reason.
- DESIGN.md wins. If another file disagrees with it, fix that file, or record a decision and change DESIGN.md first.
- After changing a token, a state, an icon or §4: change DESIGN.md first, then `tokens.css`, then run `python3 -I scripts/check_tokens.py --write` and `python3 -I scripts/check_tokens.py`. Commit only when the second exits 0.
- If `preview.html` shows a component or token differently from DESIGN.md, fix the page, or record a decision and change DESIGN.md first. The page's contrast block is generated: never edit it by hand.
- Work only inside this folder. Do not read or print other folders, the home folder, global settings or environment variables (no `env`, no `echo $PATH`).
- Use relative paths in shell commands. Do not use commands that print file owners, such as `ls -l`.
- Do not install packages. Use only Markdown, JSON, CSS and HTML; scripts use only the Python standard library.
- No external fonts or CDNs. System fonts only.
- Do not change `git config`. Do not commit `.claude/`, `.mcp.json` or `.gitignore`: stage files by name, never `git add -A` or `git add .`.
- Never use `git push --no-verify`. If the pre-push check blocks a push, stop and report what it flagged.
- cxthub MCP tools: read only this repository's records. Never list other repositories.
