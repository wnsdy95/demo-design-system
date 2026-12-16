# DECISIONS.md

Why the design system is the way it is. Each entry has an ID, a date, the stage it was made in, a status, the decision and the reason.

Entries are append-only. To change a decision, add a new entry and mark the old one "Superseded by D-0xx". IDs are never reused.

Status values: **Accepted** (in force) · **Assumption** (in force until confirmed or replaced; names what would settle it) · **Superseded**.

| ID | Date | Decision | Status |
|---|---|---|---|
| D-001 | 2026-12-16 | Scope: one product, one working tool | Accepted |
| D-002 | 2026-12-16 | English for the repository; Korean and English in the product | Accepted |
| D-003 | 2026-12-16 | Five stages with a review after each; one-line commits | Accepted |
| D-004 | 2026-12-16 | Files and formats | Accepted |
| D-005 | 2026-12-16 | Technical constraints | Accepted |
| D-006 | 2026-12-16 | DESIGN.md is the source of truth | Accepted |
| D-007 | 2026-12-16 | Rule format: IDs, RFC 2119 keywords, a Good and a Bad example | Accepted |
| D-008 | 2026-12-16 | TODO means undefined; gaps are reported, not filled | Accepted |
| D-009 | 2026-12-16 | Accessibility target: WCAG 2.2 AA, with ratios computed and written down | Accepted |
| D-010 | 2026-12-16 | Light and dark themes are both complete | Accepted |
| D-011 | 2026-12-16 | Color is never the only cue | Accepted |
| D-012 | 2026-12-16 | One state vocabulary, defined before tokens and components | Accepted |
| D-013 | 2026-12-16 | Five principles | Accepted |
| D-014 | 2026-12-16 | 3D and motion are allowed, within limits | Accepted |
| D-015 | 2026-12-16 | Viewport and report assumptions (A1, A2) | Assumption |

---

## D-001 — Scope: one product, one working tool

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** The design system serves one product: the data analysis agent web app, a desktop web working tool. In scope: tokens, the nine components named in the brief, the screens they make up, and a preview page. Out of scope: a marketing site, brand guidelines, a logo, native mobile apps, email templates.
- **Reason:** A small system tested against one real product is a clearer demo than a general one with nothing to check it against. It also lets every token name its role in this product.

## D-002 — English for the repository; Korean and English in the product

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** All files, commit messages and replies are in English. The product UI is in Korean or English and its data mixes both, so DESIGN.md uses Korean strings in examples wherever they test real behavior: line breaking, IME input, column names, number units.
- **Reason:** The repository is a public demo for readers who may not read Korean. The product's users do, and type and number rules that are never tested with Korean text break on the first real file.

## D-003 — Five stages with a review after each; one-line commits

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** The work runs in five stages: (1) context, principles and outline; (2) tokens; (3) components; (4) preview page; (5) review of the document against the preview. Each stage ends with a commit and a push, then stops for review. Commit messages are one line, in English, with no trailer lines.
- **Reason:** Reviewing each layer before building on it stops mistakes from spreading: wrong states would flow into tokens, and wrong tokens into components. The brief asks for one-line commit messages; a co-author trailer would add lines, so none is added.

## D-004 — Files and formats

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** A flat layout at the repository root:

  | File | Format | Role |
  |---|---|---|
  | `DESIGN.md` | Markdown | The design system. Read by people and AI tools. |
  | `DECISIONS.md` | Markdown | This log. |
  | `CLAUDE.md` | Markdown | Rules for AI agents working in this repository. |
  | `tokens.css` (stage 2) | CSS custom properties | Mirror of DESIGN.md §3 for the preview and the app, both themes. |
  | `preview.html` (stage 4) | HTML | One self-contained page that renders the tokens and components. |
  | `scripts/*.py` (when needed) | Python, standard library only | Checks, such as contrast ratios. |

  No JSON token file for now.
- **Reason:** Markdown is read directly by AI tools and people, and Git diffs show every change to a rule. CSS custom properties work in the preview and in a web app without a build step. Leaving out JSON means one fewer copy of every value to keep in sync.
- **Alternatives considered:** A `tokens.json` file (Design Tokens Community Group format) as the source, generating the CSS and the Markdown tables. Not chosen now: it needs a build script before anything is visible, and it puts the values outside the document AI tools read. Revisit if open question Q4 shows that the agent's Python chart code needs token values.

## D-005 — Technical constraints

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** No package installs, external fonts or CDNs. System font stacks only. Icons are inline SVG. Scripts use the Python standard library only.
- **Reason:** Anyone can clone the repository and open the preview offline with no setup, and nothing is loaded from third parties. System fonts on macOS (Apple SD Gothic Neo) and Windows (Malgun Gothic) include Hangul, so Korean text needs no web font.

## D-006 — DESIGN.md is the source of truth

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** DESIGN.md holds every value, rule and reason. `tokens.css` and `preview.html` mirror it. When they disagree, the mirror is fixed, unless the disagreement shows that DESIGN.md is wrong; then a new entry here records the change, and DESIGN.md is changed first.
- **Reason:** The goal is a document that AI tools can follow on its own. The preview is evidence that the document works, not a second specification.

## D-007 — Rule format: IDs, RFC 2119 keywords, a Good and a Bad example

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** Every rule has a stable ID (prefixes in DESIGN.md §0.1), uses MUST, SHOULD and MAY as defined in RFC 2119 and RFC 8174, and has one Good and one Bad example; the Bad example says why it is wrong. IDs are never reused.
- **Reason:** IDs let reviewers, this log and AI tools point at an exact rule (U9). The keywords separate hard requirements from defaults. A Good/Bad pair shows where a rule's boundary lies better than prose does.

## D-008 — TODO means undefined; gaps are reported, not filled

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** Unwritten sections are marked TODO with the stage that will write them. An AI tool must not fill a TODO with its own values (U4). When no rule covers a need, it uses the closest existing role and reports a `DESIGN-GAP` (U3).
- **Reason:** Given a partial spec, an AI tool fills the gaps with generic UI-kit defaults, and those defaults then look like decisions. Keeping gaps visible lets each stage fill them on purpose.

## D-009 — Accessibility target: WCAG 2.2 AA, with ratios computed and written down

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** WCAG 2.2 Level AA is the minimum. In numbers:
  - Text ≥ 4.5:1. Large text (≥ 18 pt, which is 24 CSS px, or ≥ 14 pt bold, about 18.67 CSS px) ≥ 3:1.
  - Non-text contrast ≥ 3:1 against adjacent colors: control boundaries, state icons, focus indicators, and chart marks needed to read the chart.
  - Targets ≥ 24 × 24 CSS px. Content reflows at 320 CSS px. Anything that moves for more than 5 s can be paused. No more than 3 flashes per second.

  Contrast ratios are computed by a script with the WCAG 2.x relative-luminance formula and written with two decimals, truncated: 4.499 is written 4.49 and fails. They are never rounded up.
- **Reason:** The brief asks for AA or better and for the actual ratios. Computing the ratios instead of judging by eye makes them checkable; truncating prevents a "4.50" that actually fails.
- **Alternatives considered:** APCA (from the WCAG 3 draft) as the pass/fail measure. Not used as the gate because WCAG 3 is still a draft; it may be reported alongside later.

## D-010 — Light and dark themes are both complete

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** Every color token has a light and a dark value, each with its contrast recorded. The default theme follows the OS (`prefers-color-scheme`), and the user can override it. Content the agent generates, such as charts, follows the active theme.
- **Reason:** Sessions last hours and many analysts work in dark mode. A dark theme added later usually breaks status and chart colors that were tuned for light only.
- **Alternatives considered:** Light first, dark later. Not chosen, for the reason above.

## D-011 — Color is never the only cue

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** States are shown by icon shape, text label and color together. Chart series are told apart by color plus direct labels, marker shapes or line dashes. Chart palettes are checked under simulated protanopia, deuteranopia and tritanopia; the method is set in stage 2.
- **Reason:** WCAG 1.4.1 (Use of Color). About 1 in 12 men and 1 in 200 women have a color vision deficiency, and the exported report may be printed in grayscale.

## D-012 — One state vocabulary, defined before tokens and components

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** DESIGN.md §1.6 defines 8 session states, 8 step states and 7 interaction states. Status tokens (stage 2) and components (stage 3) use these names only. `fixed` is separate from `done`, and `stale` marks results made outdated by an edit to an earlier step.
- **Reason:** States appear in at least five components: step list, code cell, error display, notifications and agent presence. Naming them once stops each component from inventing its own. `fixed` is separate because the user must be able to review code the agent changed (P2); `stale` is needed for partial reruns (F3).
- **Alternatives considered:** Generic success, warning and error. Not chosen: they cannot express "succeeded after the agent changed the code" or "result outdated".

## D-013 — Five principles

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** P1 The data is the interface · P2 Show the work · P3 One state, one look · P4 Calm over long sessions · P5 Exact, comparable numbers.
- **Reason:** Each one answers a risk specific to this product: decoration competing with data (P1), agent code nobody can check (P2), states that are hard to read at a glance or without color (P3), fatigue in long sessions (P4), and misleading numbers (P5).
- **Alternatives considered:** "Delight": a marketing value; the agent character can carry personality within P4's limits. "Consistency": too general; its concrete part became P3. "User control": folded into P2, since the user can change any step. "Speed": perceived speed is covered by the always-visible progress in P4.

## D-014 — 3D and motion are allowed, within limits

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** A 3D character or object may appear only in the agent status region. It never covers data, mirrors the session state shown in text beside it, can be paused if it moves for more than 5 s, shows a static image under `prefers-reduced-motion: reduce`, and plays no sound unless the user turns sound on. Elsewhere, motion only shows a state change, spatial continuity or progress (P4).
- **Reason:** The brief allows 3D and motion, and the product is a tool people watch for hours. Keeping 3D in one region keeps the data areas still while still giving the product a presence.

## D-015 — Viewport and report assumptions (A1, A2)

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Assumption
- **Decision:**
  - **A1:** The workspace is designed for 1280–1920 CSS px wide, becomes one column below 1024 CSS px, and still works at 320 CSS px, where tables, code and charts may scroll in two directions.
  - **A2:** The exported report is readable from 360 CSS px wide and in grayscale print.
- **Reason:** Analysts mostly work on laptops and external monitors. WCAG 2.2 AA (1.4.10 Reflow) requires content to work at 320 CSS px, which is what a 1280 px screen gives at 400% zoom, so a desktop-only layout would fail AA.
- **To confirm:** A1 in stage 3, when the layout is written; A2 with open question Q10.
