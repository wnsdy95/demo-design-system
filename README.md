# demo-design-system

A public demo of how to write a DESIGN.md that AI tools can follow when they build screens, together with the small design system it describes. The product is a web app in which an AI agent analyses a user's CSV or Excel file. The repository was built in five stages, each reviewed before the next: context and principles, tokens, components, a preview page, and a review.

**DESIGN.md is the source of truth.** Every other file follows it. Where a file disagrees with it, the file is wrong.

## Files

| File | What it is |
|---|---|
| [DESIGN.md](DESIGN.md) | The design system: how to use it, product context, principles, tokens, components, the preview page and how it is all checked. |
| [DECISIONS.md](DECISIONS.md) | Every decision, with its date and its reason. Append-only. |
| [tokens.css](tokens.css) | The tokens of DESIGN.md §3 as CSS custom properties: light, dark and reduced motion. |
| [preview.html](preview.html) | One page that shows every token and every state of every component, in both themes. |
| [scripts/check_tokens.py](scripts/check_tokens.py) | The checks, with [scripts/check_preview.py](scripts/check_preview.py). |
| [CLAUDE.md](CLAUDE.md) | Working rules for the AI tool that wrote this repository. |

## Open the preview

Download or clone the repository and open `preview.html` in a browser. It loads only `tokens.css` from the same folder and needs no server, network or build step. It follows your system's light or dark setting; the Theme menu at the top of the page switches between System, Light and Dark.

## Run the checks

You need Python 3, with nothing to install. From the repository root:

```bash
python3 -I scripts/check_tokens.py
```

It compares `tokens.css` and `preview.html` with DESIGN.md, recomputes every contrast ratio, and checks that every rule, token, decision and question that a file cites exists. It exits 0 when everything passes. To confirm that each check catches what it should, run:

```bash
python3 -I scripts/check_tokens.py --self-test
```

DESIGN.md §6 lists what each check covers and what still needs a person, such as testing with a screen reader and with reduced motion.
