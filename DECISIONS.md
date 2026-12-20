# DECISIONS.md

Why the design system is the way it is. Each entry has an ID, a date, the stage it was made in, a status, the decision and the reason.

Entries are append-only. To change a decision, add a new entry and mark the old one "Superseded by D-0xx". IDs are never reused.

Status values: **Accepted** (in force) · **Assumption** (in force until confirmed or replaced; names what would settle it) · **Superseded**.

| ID | Date | Decision | Status |
|---|---|---|---|
| D-001 | 2026-12-16 | Scope: one product, one working tool | Accepted |
| D-002 | 2026-12-16 | English for the repository; Korean and English in the product | Superseded in part by D-018 (UI language) |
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
| D-015 | 2026-12-16 | Viewport and report assumptions (A1, A2) | Superseded: A2 confirmed by D-039, A1 replaced by D-040 |
| D-016 | 2026-12-17 | No brand color or logo; the accent is chosen freely (Q1) | Accepted |
| D-017 | 2026-12-17 | Charts are drawn in the browser from data; D-004 stands (Q4) | Accepted |
| D-018 | 2026-12-17 | The product UI is English only; data can be in any script (Q6) | Accepted |
| D-019 | 2026-12-17 | Large numbers use K, M and B, one notation per table or chart (Q6) | Accepted |
| D-020 | 2026-12-17 | The first version has a calm, unnamed 3D agent character (Q8) | Accepted |
| D-021 | 2026-12-17 | One density (Q9) | Accepted |
| D-022 | 2026-12-17 | Token structure: role tokens, a private tone layer, no raw palette | Accepted |
| D-023 | 2026-12-17 | Theme mechanism: `:root`, the OS preference and a `data-theme` override | Accepted |
| D-024 | 2026-12-17 | The accent is indigo | Accepted |
| D-025 | 2026-12-17 | Status tones say whose turn it is | Accepted |
| D-026 | 2026-12-17 | Contrast policy: 4.5:1 for all text, every surface checked | Accepted |
| D-027 | 2026-12-17 | Categorical palette: seven series plus Other, checked for color vision | Accepted |
| D-028 | 2026-12-17 | Sequential and diverging scales | Accepted |
| D-029 | 2026-12-17 | Typography | Accepted |
| D-030 | 2026-12-17 | Number and date formatting | Accepted |
| D-031 | 2026-12-17 | Spacing, sizes, radius and elevation | Accepted |
| D-032 | 2026-12-17 | Motion | Accepted |
| D-033 | 2026-12-17 | Limits for the 3D agent character | Accepted |
| D-034 | 2026-12-17 | `scripts/check_tokens.py` checks and generates the token tables | Accepted |
| D-035 | 2026-12-17 | Three attempts per step: the original and up to two fixes (Q2) | Accepted |
| D-036 | 2026-12-17 | The run starts when the plan appears; no approval step (Q3) | Accepted |
| D-037 | 2026-12-17 | File limits: 100 MB, 1,000,000 rows, 500 columns, 20 sheets (Q5) | Accepted |
| D-038 | 2026-12-17 | The report is one self-contained HTML file; PDF comes from printing (Q7) | Accepted |
| D-039 | 2026-12-17 | The exported report works from 360 CSS px; A2 confirmed (Q10) | Accepted |
| D-040 | 2026-12-17 | Workspace layout and breakpoints; replaces assumption A1 | Accepted |
| D-041 | 2026-12-17 | S1 gets an agent status region | Accepted |
| D-042 | 2026-12-17 | Status indicator and icon set | Accepted |
| D-043 | 2026-12-17 | Elapsed-time counters slow to whole minutes while motion is paused | Accepted |
| D-044 | 2026-12-17 | Chart marks: minimum sizes and a second cue for every series | Accepted |
| D-045 | 2026-12-17 | New tokens for components, and three new token categories | Accepted |
| D-046 | 2026-12-17 | Notifications: one persistent kind, toasts only for confirmations | Accepted |
| D-047 | 2026-12-17 | During a run: questions queue, the step list follows the run, edits stop only what they change | Accepted |
| D-048 | 2026-12-17 | What the 3D character asset must provide | Accepted |
| D-049 | 2026-12-17 | The check script also checks section 4 | Accepted |
| D-050 | 2026-12-17 | Selected tabs show the indicator bar next to their panel | Accepted |
| D-051 | 2026-12-18 | File limits: MB is 1,000,000 bytes; rows and columns per sheet (Q11) | Accepted |
| D-052 | 2026-12-18 | The exported report follows the reader's theme and prints in grayscale (Q12) | Accepted |
| D-053 | 2026-12-18 | Retry starts a new count of three attempts (Q13) | Accepted |
| D-054 | 2026-12-18 | No system notifications or sound in the first version (Q14) | Accepted |
| D-055 | 2026-12-18 | The project owner approves the character in the data agent project (Q15) | Accepted |
| D-056 | 2026-12-18 | Component IDs for the preview's data-component attributes | Accepted |
| D-057 | 2026-12-18 | `icon-info` is a rounded square, so it no longer shares the disc of `icon-done` | Accepted |
| D-058 | 2026-12-18 | `--dash-series-other` is `2px 8px`; every dash and dot is at least 2px | Accepted |
| D-059 | 2026-12-18 | Gridlines run across the plot at the value ticks, in either direction | Accepted |
| D-060 | 2026-12-18 | Focus outlines go inside the element where a clipping box would cut them | Accepted |
| D-061 | 2026-12-18 | Preview page conventions | Accepted |
| D-062 | 2026-12-18 | Stacked-bar segment names go beside the last bar, outside the marks | Accepted |
| D-063 | 2026-12-18 | Preview text samples use accented Latin only; U7 still holds for the product | Accepted |
| D-064 | 2026-12-18 | The preview stays in English and accented Latin; the checks confirm it is ready for other scripts (Q16) | Accepted |
| D-065 | 2026-12-18 | The "Still image" box is for the preview only; the product shows the text alone until the images exist (Q17) | Accepted |
| D-066 | 2026-12-18 | TYPE-07 covers column names and text values, not numbers; SVG text also takes `unicode-bidi: plaintext` | Accepted |
| D-067 | 2026-12-18 | Variant IDs live in the §4.0 table; a difference that is a state is not a variant | Accepted |
| D-068 | 2026-12-18 | The checks: one command, a separate module for the preview, a self-test in memory | Accepted |
| D-069 | 2026-12-18 | The light theme's default border is darker, so controls keep 3:1 on tinted backgrounds | Accepted |
| D-070 | 2026-12-18 | Read-through of §0–§3: number, type and state rules made exact where the document and the page disagreed | Accepted |
| D-071 | 2026-12-18 | The first version does not design for increased-contrast or forced-colors modes (Q18) | Accepted |
| D-072 | 2026-12-18 | Read-through of §4.0–§4.5: notices, menus, toggles, sorting and the samples made to agree | Accepted |
| D-073 | 2026-12-18 | Read-through of §4.6–§5: chart behavior, fix display labels, toggles and the report made to agree | Accepted |
| D-074 | 2026-12-20 | Looking at the rendered page: focus outlines are never covered and never cross text; two checks for code cells | Accepted |
| D-075 | 2026-12-20 | DESIGN.md is version 1.0 | Accepted |

---

## D-001 — Scope: one product, one working tool

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Accepted
- **Decision:** The design system serves one product: the data analysis agent web app, a desktop web working tool. In scope: tokens, the nine components named in the brief, the screens they make up, and a preview page. Out of scope: a marketing site, brand guidelines, a logo, native mobile apps, email templates.
- **Reason:** A small system tested against one real product is a clearer demo than a general one with nothing to check it against. It also lets every token name its role in this product.

## D-002 — English for the repository; Korean and English in the product

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Superseded in part by D-018: the product UI is English only. The rest stands.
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

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Superseded: A2 confirmed by D-039; A1 replaced by D-040.
- **Decision:**
  - **A1:** The workspace is designed for 1280–1920 CSS px wide, becomes one column below 1024 CSS px, and still works at 320 CSS px, where tables, code and charts may scroll in two directions.
  - **A2:** The exported report is readable from 360 CSS px wide and in grayscale print.
- **Reason:** Analysts mostly work on laptops and external monitors. WCAG 2.2 AA (1.4.10 Reflow) requires content to work at 320 CSS px, which is what a 1280 px screen gives at 400% zoom, so a desktop-only layout would fail AA.
- **To confirm:** A1 in stage 3, when the layout is written; A2 with open question Q10.

## D-016 — No brand color or logo; the accent is chosen freely (Q1)

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Answers open question Q1
- **Decision:** The product has no brand color and no logo. The design system chooses the accent itself; it must pass the contrast rules in both themes. The choice is D-024.
- **Reason:** The product owner's answer to Q1.

## D-017 — Charts are drawn in the browser from data; D-004 stands (Q4)

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Answers open question Q4
- **Decision:** The agent returns data and a chart type, never images. The browser draws every chart from that data with the active theme's tokens (DESIGN.md §3.2.6). D-004 stands: there is no JSON token file, because no Python code needs token values.
- **Reason:** The product owner's answer to Q4. Charts drawn in the browser follow a theme change at once, keep their text readable by screen readers, and can offer hover values and a data table (§4.6).
- **Changed in DESIGN.md:** U6 now describes charts drawn from data instead of chart images.

## D-018 — The product UI is English only; data can be in any script (Q6)

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Answers open question Q6 (language part) · Supersedes the UI-language part of D-002
- **Decision:** The product UI is English only. The rest of D-002 stands. Uploaded data can still contain any script, including right-to-left scripts and emoji, and text can still be typed through an input method editor (IME); DESIGN.md keeps those behaviors and describes them without naming a language (§1.3, TYPE-07, §4.2).
- **Reason:** The product owner's answer to Q6. One UI language means one set of copy and number formats. The product does not control what is in uploaded files, so the data rules stay general.
- **Changed in DESIGN.md:** Every Korean string was replaced with an English example that tests the same thing. U7 now uses a long header, a long column name, a full-size negative number, a small decimal, a product code and a unit header. The auto-fix example in P2 is now a `KeyError` caused by a space in a column name. The large-number example in P5 now mixes `1.2M` with `1,200K`, and the currency example uses USD. Also changed: the §1.3 rows on UI language, data language and files, the IME note in §4.2, the samples in §5, Appendix B and Appendix C. DECISIONS.md had no Korean strings; D-002 and D-005 keep their original wording as history.

## D-019 — Large numbers use K, M and B, one notation per table or chart (Q6)

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Answers open question Q6 (number part)
- **Decision:** Large numbers use K (thousand), M (million) and B (billion), with one notation per table or chart (NUM-08):
  - Tables show full values unless a column reaches 1,000,000; then every such column uses one suffix, named in its header.
  - A chart axis whose ticks reach 10,000 uses one suffix for every tick and data label.
  - Key figures and prose use a suffix from 10,000, with 3 significant digits.
  - There is no T: 1,000B and above is written `1,250B`.
- **Reason:** The product owner's answer to Q6. One suffix per table or chart lets readers compare digits directly. Tables keep full values longer than charts, because people read exact values in tables and shapes in charts (P5).
- **Alternatives considered:**
  - Compact notation per value (such as `Intl.NumberFormat` with `notation: "compact"`). Not chosen: it puts `950K` and `1.2M` on one axis.
  - Scaling table columns from 1,000. Not chosen: it hides precision people check in tables.
  - Adding T. Not needed yet: such values are rare in uploaded files, and `1,250B` stays unambiguous.

## D-020 — The first version has a calm, unnamed 3D agent character (Q8)

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Answers open question Q8
- **Decision:** The first version has a 3D agent character. It has no name yet. Its personality is calm. It lives only in the agent status region and mirrors the session states of DESIGN.md §1.6.1. Stage 2 sets its motion tokens and limits (§3.8.1, D-033); stage 3 sets its form and placement (§4.10). §4.10 is no longer marked "proposed".
- **Reason:** The product owner's answer to Q8. It works within D-014.

## D-021 — One density (Q9)

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Answers open question Q9
- **Decision:** There is one density. Components have no compact or comfortable variants (SPACE-04).
- **Reason:** The product owner's answer to Q9. One density halves the layouts to design, build and test.

## D-022 — Token structure: role tokens, a private tone layer, no raw palette

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:**
  - Every token has a role (DESIGN.md §3.1). There are three layers: role tokens, state and notice tokens, and tone tokens.
  - State and notice tokens are aliases of tone tokens. Tone tokens are referenced only inside `tokens.css` (TOKEN-01).
  - There is no raw palette such as `--blue-500`.
  - Names follow `--{category}-{group}-{role}[-{variant}]`.
  - Component tokens, if stage 3 needs any, may only alias role tokens.
- **Reason:** The brief allows no value without a role. A raw palette offers values with no role, and AI tools then pick by hue ("blue looks right"). A token per state lets every component use the state name it already knows (P3). The tone layer lets several states share one color with one place to change it.
- **Alternatives considered:**
  - Raw palette ramps plus semantic aliases, common in large systems. Not chosen: it adds values without roles and more tokens than a small system needs.
  - Tone tokens only, with the state-to-tone mapping in prose. Not chosen: every component would repeat the mapping, and a wrong mapping would not show in the CSS.

## D-023 — Theme mechanism: `:root`, the OS preference and a `data-theme` override

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:**
  - Light values are on `:root`.
  - The same dark values are declared twice: in `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) }` and in `:root[data-theme="dark"]`.
  - Each block sets `color-scheme`.
  - `data-theme` goes only on `<html>` (TOKEN-02). Aliases are declared once, on `:root`.
- **Reason:** The theme follows the OS without JavaScript (D-010), and the user can force either theme by setting one attribute. The dark values appear twice, but the check script fails if the two blocks differ.
- **Alternatives considered:**
  - The CSS `light-dark()` function. Not chosen: it works only for colors, so shadows would still need a second mechanism, and forcing a theme would go through `color-scheme` on every element.
  - A theme class on `<body>` or on a region. Not chosen: aliases resolve where they are declared, so the theme has to be set on the root.
  - `data-theme` set only by JavaScript. Not chosen: the wrong theme shows until the script runs.

## D-024 — The accent is indigo

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:** The accent is indigo. Light theme: fill `#4A44D4`, text and links `#4640CC`, with white text on the fill. Dark theme: fill `#8F90FA`, text and links `#A7A9FF`, with dark text (`#121519`) on the fill. The focus ring and the selection indicator use the accent.
- **Reason:**
  - There is no brand color (D-016), so the accent only has to mean "you can act here" and be unlike every status and data color. Indigo is far from the blue of `info` (CIEDE2000 12.07 in light, 12.10 in dark) and from series 1 (29.99), and no state uses it.
  - Contrast: text on the fill 6.84:1 (light) and 6.57:1 (dark); links 7.32:1 and 8.51:1 on the base surface.
  - Dark text on the dark-theme fill: for white text to reach 4.5:1, the fill would have to be dark enough that it stood out from the dark surface by about 4:1 at most. With dark text, the fill can stand out by 6.57:1.
- **Alternatives considered:**
  - Blue. Not chosen: it would look like `info` ("the agent is working") and like series 1.
  - Green or teal. Not chosen: they mean `done` and `fixed`.
  - Purple. Not chosen: it is closer to series 6 and the code keyword color.
  - Black and white with no accent color. Not chosen: the focus ring and selection then look like text and borders.

## D-025 — Status tones say whose turn it is

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:**
  - Six tones: neutral, info, success, fixed, warning and danger.
  - Step states: `pending`, `stale`, `cancelled` → neutral; `running`, `fixing` → info; `done` → success; `fixed` → fixed; `error` → danger.
  - Session states: `empty`, `ready`, `stopped` → neutral; `reading-file`, `planning`, `working` → info; `needs-input` → warning; `complete` → success.
  - Notice levels: info, success, warning and error. The `needs-input` notification is a warning.
- **Reason:**
  - The tones answer "whose turn is it": blue, the agent is working; amber, it is your turn; red, it failed; green, it is finished; teal, it is finished after a fix; gray, nothing is happening.
  - Amber is used for no step state, so `needs-input`, the one state that needs the user, stands out (P4).
  - `fixed` has its own tone because it asks for review and must look different from `done` at a glance (P3, D-012).
  - Every tone reaches 4.5:1 on every surface where text can sit, so a state label can be written in its tone color.
- **Alternatives considered:**
  - `fixing` in amber, read as "warning". Not chosen: it would say the user must act while the agent is still working.
  - `fixed` in success green with only a different icon. Not chosen: the difference would be easy to miss.
  - `stale` in amber. Not chosen: stale steps rerun on their own, so amber would ask for attention nobody needs to give.

## D-026 — Contrast policy: 4.5:1 for all text, every surface checked

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Tightens D-009
- **Decision:**
  - All text, at every size, reaches 4.5:1.
  - The non-text pairs listed in DESIGN.md §3.2.8 reach 3:1: control boundaries, the primary button, focus, selection, and categorical marks against the chart background.
  - Disabled text is exempt and listed for information.
  - Tone colors are checked on all seven surfaces where text can sit, including hover, pressed and selected rows.
  - Decorative borders, the scrim, shadows, and sequential or diverging steps against the background are not checked. Their values are given in labels and tooltips.
- **Reason:** With one text threshold, a text token is safe at any size, so a tool choosing a color never needs to know the font size. It cost almost nothing, because the neutrals already passed.
- **Results** (computed by `scripts/check_tokens.py`; full table in DESIGN.md §3.2.8):
  - Lowest required ratio, light: 3.07:1 (`--color-border-default` on `--color-surface-code`). Dark: 3.46:1 (`--color-border-default` on `--color-surface-raised`).
  - Lowest text ratio, light: 4.75:1 (code comment on a removed diff line). Dark: 5.13:1 (info tone on the pressed surface).
  - Lowest text ratio inside data marks: 4.73:1 (light, sequential step 5) and 4.75:1 (dark, sequential step 4).
- **Alternatives considered:**
  - WCAG's 3:1 for large text. Not chosen, for the reason above.
  - APCA as the measure. Not chosen; see D-009.

## D-027 — Categorical palette: seven series plus Other, checked for color vision

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Sets the method left open in D-011
- **Decision:**
  - Seven series colors plus "Other" and a highlight color, separately tuned for each theme, in a fixed order: blue, orange, green, pink, olive or yellow, purple, red (DESIGN.md §3.2.6).
  - Every one reaches 3:1 against the chart background. An eighth series goes into "Other" (COLOR-12).
  - **Method:** Machado, Oliveira & Fernandes (2009), IEEE TVCG 15(6):1291–1298, doi:10.1109/TVCG.2009.113. Their severity-1.0 (dichromat) matrices simulate protanopia, deuteranopia and tritanopia. They are applied to linear-light sRGB and clipped to 0–1.
  - **Measure:** CIEDE2000 between every pair of the eight colors, in CIELAB with a D65 white. The script checks its implementation against test pairs published by Sharma, Wu & Dalal (2005).
  - **Thresholds:** smallest pair difference ≥ 20 in normal vision and ≥ 10 under each simulation.
- **Reason for the thresholds:** A CIEDE2000 difference of about 1 is just noticeable between large patches side by side. Szafir (2018, IEEE TVCG 24(1)) showed that the difference people need grows as marks get smaller, so chart marks need many times that. As a reference, the Okabe–Ito palette, made for color-blind readers, scores 21.72 normal, 12.24 protanopia, 11.60 deuteranopia and 10.86 tritanopia with the same method. 10 under simulation keeps us at that level. 20 in normal vision keeps every pair clearly different for everyone else. Color is never the only cue (D-011), so these thresholds make telling series apart easier, not possible in the first place.
- **Results:**

  | Theme | Normal | Protanopia | Deuteranopia | Tritanopia |
  |---|---|---|---|---|
  | Light | 24.91 | 12.87 | 12.66 | 12.59 |
  | Dark | 25.30 | 13.91 | 12.75 | 12.84 |

  Highlight against "Other" is 28.67 or more in every case.
- **Limitation:** The Machado model is built from data on red–green deficiencies; its tritanopia result is an approximation.
- **Alternatives considered:**
  - Eight series. Not chosen: searching for eight colors that reach 3:1 found none with a smallest simulated difference much above 10; this palette of seven plus Other keeps at least 12.59.
  - Okabe–Ito as is. Not chosen: 3 of its 8 colors (orange 2.25:1, sky blue 2.30:1, yellow 1.32:1) are below 3:1 against white.
  - ColorBrewer Dark2 or Tableau 10. Not chosen: their smallest simulated differences are 2.12 and 0.70, so two series look the same to some readers.
  - One palette for both themes. Not chosen: colors that reach 3:1 on white are mostly too dark on the dark background.

## D-028 — Sequential and diverging scales

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:**
  - Sequential: seven steps of one hue, blue. Light theme from light to dark, dark theme from dark to light.
  - Diverging: seven steps, blue below the midpoint, orange above it, gray at the midpoint.
  - Every step names a label token (dark or light text) that reaches 4.5:1 on it.
  - The script checks that adjacent steps differ by at least 5 L* in one direction, in normal vision and in all three simulations. Mirrored diverging steps differ by at most 5 L*.
- **Reason:** Magnitude is read from lightness. One hue avoids the false boundaries of a rainbow scale. Blue against orange stays distinct under all three simulations, unlike red against green. In the dark theme the scale is reversed, so that high values stand out from the background in both themes.
- **Alternatives considered:**
  - A red–green diverging scale. Not chosen: it fails for protanopes and deuteranopes.
  - A multi-hue sequential scale such as viridis. Not chosen: it reuses hues of the categorical and status sets; one hue keeps one meaning.
  - The same steps in both themes. Not chosen: the lowest values would stand out most on the dark background.

## D-029 — Typography

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:**
  - Two system font stacks (UI and monospace) that name platform fonts instead of `system-ui`.
  - Nine type roles, each with a size, line height and weight, in `rem`. Body text is 14 px; the smallest text is 12 px.
  - Tabular figures wherever numbers are compared; prose lines at most 72 characters.
  - No letter spacing and no capitals by style. A table of wrap and truncation rules; data set with `dir="auto"` (DESIGN.md §3.3).
- **Reason:**
  - On some systems `system-ui` picks a font for the OS language, so Latin letters and figures would change with the user's locale.
  - Sizes in `rem` follow the user's browser font size.
  - 14 px body text fits more rows and steps on screen in a working tool. Prose is 15 px on 24 px lines because explanations are read like documents.
  - Code is 13 px on 20 px lines, so code lines match body lines.
  - Per-character fallback in the stacks covers any script in uploaded data. With D-018, the Hangul fonts named in D-005's reason are no longer a special case; D-005 itself stands.
- **Alternatives considered:**
  - 16 px body text. Not chosen: it shows fewer table rows, and 14 px stays well above the 12 px minimum.
  - A web font. Not allowed by D-005.
  - One size for UI and prose. Not chosen: long explanations are easier to read slightly larger.

## D-030 — Number and date formatting

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:** DESIGN.md §3.4, NUM-01 to NUM-12:
  - English separators. Precision by kind of value; for measures, the decimals that show 3 significant digits of the column's median.
  - U+2212 for negatives, signs on changes, units once in the header.
  - ISO 8601 dates in tables and axes; a fixed set of duration formats.
  - Markers for missing and special values. Identifiers kept as text.
  - Rounding half away from zero, with the exact value in the tooltip and on copy.
- **Reason:** The UI is English (D-018), and P5 asks that numbers can be compared at a glance. The agent's Python code returns raw values and the UI does all display formatting, so Python's half-to-even `round()` never decides what is shown. ISO dates cannot be read two ways and sort correctly.
- **Alternatives considered:**
  - Negatives in parentheses. Not chosen: an accounting habit that reads as an aside to everyone else.
  - Negatives in red. Not chosen: status colors are reserved (COLOR-09).
  - Formatting by the browser's locale. Not chosen: English labels with, say, "1.234" as one thousand two hundred thirty-four would be misread.
  - A fixed 2 decimals everywhere. Not chosen: counts would show `.00`, and small measures would lose their digits.

## D-031 — Spacing, sizes, radius and elevation

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:**
  - **Spacing and sizes:** a 4 px base with seven steps; icons 16 px, controls 32 px high, targets at least 24 px (in `px`, so they hold at any root size).
  - **Radius and borders:** radii of 4, 6 and 8 px and a full round. Borders 1 px, indicator bars 3 px, focus outline 2 px with a 2 px offset.
  - **Elevation:** panels and cards are flat and separated by borders. Only overlays and dialogs have shadows, always with a 1 px outline, and a fixed z-index scale.
- **Reason:**
  - A 4 px base gives the 4, 8 and 12 px steps a dense data tool needs inside rows and cells.
  - Small radii keep tables and code looking exact.
  - Borders separate panels without the weight of shadows (P1).
  - Shadows barely show in the dark theme, so raised surfaces also get an outline.
- **Alternatives considered:**
  - An 8 px base. Not chosen: it has no 4 or 12 px step, which table cells need.
  - Shadows on cards. Not chosen: then everything floats, and menus and dialogs lose their signal.
  - Elevation by lighter surfaces alone in the dark theme. Used together with the outline, not instead of it.

## D-032 — Motion

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:**
  - Durations of 100–200 ms, with exits shorter than entrances. Four easing curves.
  - A table of what may animate and what never does: results appear at once.
  - Progress shown in words first, with a looping bar only inside the running step's row.
  - Under `prefers-reduced-motion: reduce`, every duration token is `0ms` and loops show a still substitute. Loops stop when paused or when the tab is hidden (DESIGN.md §3.8).
- **Reason:**
  - 200 ms or less feels immediate but still shows what changed (P4).
  - A result that animates in can be read mid-animation as a wrong value (P5).
  - With durations at `0ms`, one block in `tokens.css` covers every component that uses the tokens.
- **Alternatives considered:**
  - Keeping short opacity fades under reduced motion, as some systems do. Not chosen: no change here needs a fade to be understood, and one value is easier to check.
  - An overlay spinner while steps run. Not chosen: it hides finished results the user could be reading (P4).

## D-033 — Limits for the 3D agent character

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted · Within D-014 and D-020
- **Decision:** DESIGN.md §3.8.1:
  - A 64 px box in the agent status region only, with exactly one clip per session state.
  - Idle loops only in `reading-file`, `planning` and `working`: cycles of at least 6 s, movement within ±4% of the box and ±5°.
  - One-shot clips of at most 1.5 s, then a still pose; 400 ms blends between clips.
  - At most 30 frames per second. Rendering stops when paused, when the tab is hidden and under reduced motion.
  - Eight still images as the fallback. The character is hidden from screen readers, and the session label is always visible.
  - No sound, and no flashing.
- **Reason:**
  - Calm (D-020) means the character moves only while the agent is busy. Its stillness then means "your turn" or "finished", matching the label beside it.
  - Small, slow movement in the corner of the eye does not pull attention from the data (P4).
  - 64 px is enough to tell eight poses apart without taking space from data.
  - 30 fps is smooth at this size and halves the rendering work of 60 fps over sessions of hours.
- **Alternatives considered:**
  - Idle loops in every state. Not chosen: hours of constant motion (P4).
  - Repeating the `needs-input` gesture until the user acts. Not chosen: the notification already persists; repetition would nag.
  - 48 px. Not chosen: too small to tell the poses apart.
  - 96 px. Not chosen: it competes with the data next to it.
  - Sound cues. Not chosen: P4 and D-014.

## D-034 — `scripts/check_tokens.py` checks and generates the token tables

- **Date:** 2026-12-17 · **Stage:** 2 · **Status:** Accepted
- **Decision:** A Python standard-library script, run with `python3 -I scripts/check_tokens.py`.
  - **Reads:** `tokens.css` and the token tables in DESIGN.md §3.
  - **Exits 1 when:**
    - a value differs, or a token is missing on either side;
    - DESIGN.md mentions a token that does not exist;
    - the two dark blocks differ;
    - a required contrast pair fails;
    - a color-vision or scale rule fails;
    - a generated table in DESIGN.md is out of date.
  - **Generates:** the contrast, state, color-vision and scale tables; `--write` puts them into DESIGN.md between `generated:` markers.
  - **Self-test:** before reporting anything, it checks its formulas: 21:1 for black on white, Sharma's CIEDE2000 test pairs, and matrix rows that sum to 1. If the self-test fails, it exits 2.
- **Reason:** The brief asks for computed ratios and a check that `tokens.css` matches DESIGN.md. The numbers in DESIGN.md come from the same code that checks them, so they cannot drift from the values. `-I` keeps Python from reading environment variables or the user's site packages.
- **Alternatives considered:**
  - A Node.js script. Not chosen: it needs an install (D-005).
  - Checking only, with hand-written tables. Not chosen: the tables would drift.
  - A JSON source file. Not chosen; see D-004 and D-017.

## D-035 — Three attempts per step: the original and up to two fixes (Q2)

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Answers open question Q2 · Retry confirmed by D-053
- **Decision:** A step gets at most three attempts: the original and up to two automatic fixes. While fixing, the label reads "attempt 2 of 3" or "attempt 3 of 3". After the third failed attempt, the step moves to `error`. When the user presses "Retry" on a step in `error`, the count starts again: up to three more attempts.
- **Reason:** The product owner's answer to Q2.

## D-036 — The run starts when the plan appears; no approval step (Q3)

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Answers open question Q3
- **Decision:** The run starts as soon as the plan is shown. There is no approval step. The user can stop the run or edit any step at any time (F3). D-047 says what an edit during a run does.
- **Reason:** The product owner's answer to Q3.

## D-037 — File limits: 100 MB, 1,000,000 rows, 500 columns, 20 sheets (Q5)

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Answers open question Q5 · Readings confirmed by D-051
- **Decision:** A file can be up to 100 MB, with up to 1,000,000 rows, 500 columns and 20 sheets. Over a limit, the upload fails with a message that names the limit and the file's value (UPLOAD-01). Two readings of the answer, chosen here:
  - **MB is 1,000,000 bytes**, matching K, M and B in D-019. The message shows sizes with one decimal: "This file is 142.3 MB. The limit is 100 MB."
  - **Size and sheet count apply to the file; rows and columns apply to each sheet.** A CSV file counts as one sheet. The size is checked before reading starts; sheets, rows and columns are checked while reading, and reading stops at the first limit exceeded (UPLOAD-02).
- **Reason:** The product owner's answer to Q5. Checking the size first means a file that is too large fails at once instead of after a long upload.
- **Alternatives considered:** MiB (1,048,576 bytes). Not chosen: the rest of the UI uses powers of ten, and a file of "100 MB" in the operating system's decimal units should pass.

## D-038 — The report is one self-contained HTML file; PDF comes from printing (Q7)

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Answers open question Q7 · Theme confirmed by D-052
- **Decision:** The report is exported as one HTML file that needs nothing else: no external files, fonts or scripts. There is no separate PDF export; the dialog tells users to print the report from the browser to get a PDF. Choices made here:
  - The file embeds all of `tokens.css`, so it follows the reader's light or dark preference like the app. Charts are inline SVG whose colors and sizes are `var()` references to the tokens, so they change with the theme without a script.
  - Each chart has its data table in a `<details>` element below it, which works without a script.
  - The print stylesheet forces the light theme, prints marker shapes and dash patterns, which are always on (CHART-01), keeps figures and table rows from splitting across pages, and repeats table headers on every page.
  - Charts keep the width they were drawn at. On a narrower screen they scroll sideways inside their figure, with title, summary and data outside the scroll, so chart text never shrinks below the caption size. WCAG 1.4.10 allows two-dimensional scrolling for charts and data tables.
- **Reason:** The product owner's answer to Q7. Without a script, the file is safer to open from an email and keeps working in years to come.
- **Alternatives considered:** Charts as raster images in the file. Not chosen: they do not follow the theme, cannot be read by screen readers, and blur when printed.

## D-039 — The exported report works from 360 CSS px; A2 confirmed (Q10)

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Answers open question Q10 · Confirms assumption A2 of D-015
- **Decision:** The exported report must be readable from 360 CSS px wide and in grayscale print (EXPORT-04).
- **Reason:** The product owner's answer to Q10: people read the report on phones.

## D-040 — Workspace layout and breakpoints; replaces assumption A1

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Replaces assumption A1 of D-015
- **Decision:** DESIGN.md §4.0.3.
  - Two breakpoints, in `em`: `--breakpoint-two-column` (64em) and `--breakpoint-three-column` (80em). At the default font size these are 1024 and 1280 CSS px, as A1 assumed.
  - From the three-column breakpoint, S2 has three columns: the left column (agent status and conversation, `--size-region-side`), the step list (`--size-region-steps`) and step detail, which takes the rest.
  - Between the two breakpoints, the left column holds the plan and the conversation as two tabs.
  - Below the two-column breakpoint, S2 is one column with three tabs: Conversation, Plan and Step. The character is not shown there.
  - At 320 CSS px nothing is cut off and the page never scrolls sideways; wide tables, code and charts scroll inside their own containers.
- **Reason:** A1 was right about the widths but not about the unit. Breakpoints in `em` follow the user's default font size: someone who sets a larger font gets the narrower layout sooner instead of squeezed columns. Step detail keeps at least 40rem (640 px) at both breakpoints, enough for a table of four or five columns.
- **Alternatives considered:**
  - Breakpoints in `px`. Not chosen, for the font-size reason above.
  - A drawer for the conversation between the two breakpoints. Not chosen: a drawer covers step detail (P1, P4).
  - Keeping the character in one column. Not chosen: it takes height from data on small screens, and it is decorative, so nothing is lost.

## D-041 — S1 gets an agent status region

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Changes DESIGN.md §1.4
- **Decision:** S1 has an agent status region above the upload area. The character can therefore show `empty`, `reading-file` and `ready`, which only happen on S1.
- **Reason:** The character lives only in the agent status region (D-020), but three of its eight clips belong to states that happen before S2 exists. Without a region on S1 those clips would never be seen.
- **Alternatives considered:** No character on S1. Not chosen: the first screen would be the only one without the agent, and three clips would be wasted.

## D-042 — Status indicator and icon set

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted
- **Decision:** DESIGN.md §4.0.1 and §4.0.2.
  - Every lifecycle state has one icon, one label, one color token and one accessible name.
  - Icons are an inline SVG sprite on a 16 × 16 grid, with 1.5-unit strokes. Filled shapes cut out a mark at least 2 units wide.
  - Outline icons mean "not finished"; filled icons mean "finished" or "needs you".
  - Three session states share an icon with the step state of the same meaning: `working` uses the running icon, `complete` the done icon, and `stopped` the cancelled icon.
  - Any two different status icons must differ in at least 15% of their combined ink at 16 px. The check script rasterizes them to verify this.
- **Reason:** P3 needs states that stay apart without color. The first draft had `ready` (a ring with a dot) and `cancelled` (a ring with a square) only 4.3% apart. They looked alike at 16 px, and `stopped`, which uses the cancelled icon, sits in the same region as `ready`. After `ready` was redrawn as a speech bubble and `info` as a filled disc, the closest pairs are `done` against `info` and `pending` against `stale`, both at 15.6%. These pairs differ in their inner mark (a check against an "i", a clock hand against nothing), which the eye reads at 16 px. The 15% threshold sits between the pair that failed by eye and the pairs that pass. The chart markers (§4.6) are held to the same threshold at their own size, `--size-chart-marker`; the closest, circle against square, differ by 17.9%.
- **Alternatives considered:**
  - An icon font or an icon library. Not allowed by D-005, and its shapes could not be checked.
  - A unique icon for every session state. Not chosen: `working` and `running` mean the same thing to the user, and two icons for one meaning would have to be learned twice.

## D-043 — Elapsed-time counters slow to whole minutes while motion is paused

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted
- **Decision:** Elapsed-time counters ("Running · 0:12") update once a second. While the user has paused motion with the agent status pause control, they show whole minutes ("Running · 2 min") and update once a minute. Counters are never live regions.
- **Reason:** A counter that starts by itself and updates for more than 5 s alongside other content is auto-updating information under WCAG 2.2.2, which needs a way to pause, stop or hide it, or to control how often it updates. Freezing the counter would show a wrong time; slowing it stays true and meets the "control the frequency" option.
- **Alternatives considered:** Freezing the counter with a "paused" mark. Not chosen: "paused" would read as "the run is paused".

## D-044 — Chart marks: minimum sizes and a second cue for every series

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Acts on both stage-2 review notes
- **Decision:** DESIGN.md §4.6.
  - **Fixed cues:** every series has a fixed color, marker shape and dash pattern, in the same order as the colors.
  - **Minimum sizes:** lines are at least `--size-chart-line` (2px) and markers `--size-chart-marker` (8px). Adjacent fills are separated by a `--size-chart-gap` gap.
  - **A cue besides color for each chart type:** dashes, end markers and direct labels for lines; marker shapes for scatter plots; bar order matching the legend and a marker above each bar for grouped bars; stack order for stacked bars; printed values for heatmaps.
  - **Where marks sit:** chart marks appear only on `--color-surface-base`. Series swatches also appear in tooltips on `--color-surface-raised`; the check script now covers that pair. In the dark theme, "Other" is lowest at 3.15:1.
  - **Chart types:** only bar, grouped bar (up to 3 series), stacked bar (up to 5 segments), line, scatter, histogram and heatmap. No pie, donut, 3D or dual-axis charts. Bars are square-ended and start at zero.
- **Reason:** In the light theme, series 1 (3.11:1) and series 4 (3.13:1) only just pass 3:1 against white, and a thin line or a small marker in a near-threshold color is hard to see and to tell apart. Fixing the second cue per chart type means no chart relies on color alone, also in grayscale print (D-038). Square bar ends keep the value at the exact end of the bar.
- **Alternatives considered:**
  - Rounded bar ends. Not chosen: rounding removes the corner pixels at the exact value.
  - Hatching textures for bars. Not chosen: they add noise, and order plus markers already work in grayscale.

## D-045 — New tokens for components, and three new token categories

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Extends D-022
- **Decision:** Stage 3 adds 28 tokens, each with a role in DESIGN.md §3 and a value in `tokens.css`:
  - **Layout sizes:** `--size-app-bar`, `--size-region-side`, `--size-region-steps`, `--size-region-outline`, `--size-region-detail-min`, `--size-report-body`.
  - **Component sizes:** `--size-dialog`, `--size-toast`, `--size-tooltip`, `--size-table-column-max`, `--size-progress`.
  - **Chart sizes:** `--size-chart-plot`, `--size-chart-line`, `--size-chart-marker`, `--size-chart-gap`.
  - **Breakpoints:** `--breakpoint-two-column`, `--breakpoint-three-column`.
  - **Dash patterns:** `--dash-series-1` to `--dash-series-7`, `--dash-series-other`.
  - **Times:** `--time-tooltip-delay`, `--time-toast`, `--time-confirmation`.

  None are colors, so no new contrast pairs come from them. Three categories are new: `breakpoint`, `dash` and `time`.
- **Reason:** Each value is needed by a component and had no token. Breakpoints are tokens even though CSS media queries cannot read custom properties: the value is written once in DESIGN.md, media queries repeat it, and scripts can read it. Times are not motion tokens because reduced motion must not shorten them: a toast that closed at once would be lost.
- **Alternatives considered:**
  - Dash patterns as `--size-*` tokens. Not chosen: a dash pattern is a list, not a size.
  - Times under `--motion-*`. Not chosen, for the reduced-motion reason above.

## D-046 — Notifications: one persistent kind, toasts only for confirmations

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Confirmed for the first version by D-054
- **Decision:** DESIGN.md §4.9.
  - **Inline notices** sit in the region they concern.
  - **The `needs-input` notification** is the only notification that persists until handled.
  - **Toasts** only confirm user actions, close after `--time-toast` (counted only while not hovered or focused), and never carry information that is not also visible elsewhere.
  - **The tab title** tells a user who is away about `needs-input` and about a finished run.
  - **Not in the first version:** browser system notifications and sound.
- **Reason:** P4 asks that interruptions match importance. A system notification needs a permission prompt, and nothing in the first version decides when to ask for it.
- **Alternatives considered:** A toast for each finished step. Not chosen: P4.

## D-047 — During a run: questions queue, the step list follows the run, edits stop only what they change

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Follows D-036
- **Decision:**
  - A question sent during `planning` or `working` is queued and planned when the run finishes. It is shown as queued, with a way to cancel it (ASK-03).
  - The step list follows the running step only until the user selects a step themselves. A "Follow the run" button turns following back on (STEP-02).
  - An edit to a step that has not run yet takes effect when the run reaches it, and nothing else reruns. An edit to a step that has run or is running stops the run, and that step and every later step rerun after the user confirms (F3, STEP-03).
- **Reason:** With no approval step (D-036), the user works alongside a running agent. Interrupting a run for a new question, or moving the step detail under the user, would break P4. An edit to a step not yet run changes nothing that exists, so it need not stop anything.
- **Alternatives considered:**
  - A new question stops the run. Not chosen: it throws away work the user did not ask to stop.
  - The step list always follows the run. Not chosen: it moves what the user is reading.

## D-048 — What the 3D character asset must provide

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Within D-020 and D-033 · Approval set by D-055
- **Decision:** DESIGN.md §4.10. The data agent project builds the asset to this specification:
  - **File:** one glTF 2.0 binary file (`.glb`) using no extensions that need a decoder. At most 1 MB, 10,000 triangles, 1 material, one texture of at most 512 × 512 px and 32 joints. Clips are sampled at 30 frames per second.
  - **Clips:** eight clips named exactly as the session states. Loops are seamless and last at least 6 s; one-shots last at most 1.5 s and end on the state's poster pose.
  - **Camera:** a camera named `status-camera` frames the character in a square view.
  - **Poster frames:** for each state, PNG images at 64, 128 and 192 px square with a transparent background.
- **Reason:** The asset does not exist yet. A named, measurable specification lets another team build it and lets this project check it on delivery. The limits follow from §3.8.1: a 64 px box, a 30 fps cap and one clip per state. glTF binary is the open standard format browsers' WebGL renderers load. Leaving out compression extensions means no decoder has to be shipped, which keeps D-005's no-external-code rule simple.
- **Alternatives considered:**
  - A video or animated image per state. Not chosen: eight separate files cannot blend from one state to the next (§3.8.1).
  - Compressed meshes (Draco) to fit a larger model. Not chosen: a decoder has to be shipped, and a 64 px character does not need the detail.

## D-049 — The check script also checks section 4

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Extends D-034
- **Decision:** `scripts/check_tokens.py` now also fails when:
  - **Rules:** a rule lacks a Good or a Bad example or the "Why" of its Bad example, uses a prefix not listed in §0.1, or reuses an ID.
  - **Component entries:** an entry in §4.1 to §4.10 lacks one of the ten template parts or has them out of order.
  - **States:** a States table names a session, step or interaction state that is not in §1.6, or a component state that collides with §1.6 or with another component.
  - **Status indicator:** the table does not cover every session and step state exactly once, names an icon that is not in the sprite, or gives a tone that differs from what the state token resolves to in `tokens.css`.
  - **Icons:**
    - an icon breaks the drawing rules (grid, elements, colors, stroke width);
    - an icon draws outside its live area;
    - two status icons differ in less than 15% of their ink;
    - §4 names an icon the sprite lacks.
  - **Raw values:** §4 contains a raw color, or a length or duration in code that is not a breakpoint value in a media query.
  - **Layout:** step detail would get less than 40rem at either breakpoint.

  It also adds categorical, "Other" and highlight colors against `--color-surface-raised`, and `--color-accent-fill` against `--color-selection-bg`, to the required contrast pairs.
- **Reason:** These are the facts §4 states that a script can check. Every one of them would otherwise drift silently when §3 or §4 is edited.
- **Alternatives considered:** Checking the icons by eye in the stage-4 preview only. Not chosen: the preview shows the icons but cannot measure them, and the `ready`/`cancelled` collision in D-042 shows that the eye misses it at 16 px.

## D-050 — Selected tabs show the indicator bar next to their panel

- **Date:** 2026-12-17 · **Stage:** 3 · **Status:** Accepted · Clarifies COLOR-07
- **Decision:** In a horizontal tab list, the selection indicator bar of the selected tab runs along the edge next to the tab panel, not along the tab's leading edge. Everything else in COLOR-07 applies: the selection background and `aria-selected="true"`.
- **Reason:** COLOR-07 was written for vertical lists such as the step list, where the leading edge is the side. In a horizontal row of tabs, a bar on the leading edge would sit between two tabs and read as a divider; next to the panel, it shows which tab the panel belongs to.
- **Alternatives considered:** The bar on the leading edge for tabs too. Not chosen, for the divider reason above.

## D-051 — File limits: MB is 1,000,000 bytes; rows and columns per sheet (Q11)

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Answers open question Q11 · Confirms D-037
- **Decision:** Both readings in D-037 are confirmed:
  - **Size:** "MB" means 1,000,000 bytes. The 100 MB limit applies to the whole file.
  - **Rows and columns:** the 1,000,000-row and 500-column limits apply to each sheet.
  - **Sheets:** the 20-sheet limit applies to the file.
- **Reason:** The product owner's answer to Q11.

## D-052 — The exported report follows the reader's theme and prints in grayscale (Q12)

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Answers open question Q12 · Confirms D-038
- **Decision:** On screen, the exported report follows the reader's light or dark preference. When printed, it always uses the grayscale print stylesheet of D-038.
- **Reason:** The product owner's answer to Q12.

## D-053 — Retry starts a new count of three attempts (Q13)

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Answers open question Q13 · Confirms D-035
- **Decision:** "Retry" on a step in `error` starts a new run of the step with three attempts again: the original and up to two fixes. The label counts again from "attempt 1 of 3".
- **Reason:** The product owner's answer to Q13.

## D-054 — No system notifications or sound in the first version (Q14)

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Answers open question Q14 for the first version · Confirms D-046
- **Decision:** The first version has no browser system notifications and no sound. Q14 stays open for a later version.
- **Reason:** The product owner's answer to Q14.

## D-055 — The project owner approves the character in the data agent project (Q15)

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Answers open question Q15 · Q15 stays open in the data agent project
- **Decision:** The project owner approves the character's form and art direction in the data agent project. The approval checks the character against DESIGN.md §3.8.1, §4.10 and D-048. This repository records no design for the character; Q15 stays open and points to that project.
- **Reason:** The product owner's answer to Q15.

## D-056 — Component IDs for the preview's data-component attributes

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted
- **Decision:** Each component in §4 has an ID in lowercase words joined by hyphens, listed in the §4.0 component table: `status-indicator`, `control`, `file-upload`, `question-input`, `step-list`, `code-cell`, `result-table`, `chart-card`, `fix-display`, `export-dialog`, `notification`, `agent-status`. The preview marks every rendered state with `data-component` set to one of these IDs and `data-state` set to one state name from §1.6 or the component's States table.
- **Reason:** Stage 5 checks that the preview renders every state that §4 lists. It needs one name per component that the document and the page share. Section numbers would break if sections were renumbered, and rule prefixes such as `FIX` are names for rules, not components.
- **Alternatives considered:** Using the rule prefixes (`upload`, `ask`, `fix`) as component IDs. Not chosen: `control` and `status-indicator` have no prefix of their own, and prefixes are short for rule IDs, not readable as names.

## D-057 — `icon-info` is a rounded square, so it no longer shares the disc of `icon-done`

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Refines D-042 · From the stage 3 review
- **Decision:** `icon-info` keeps its letter i but its outer shape is now a filled square with corners of radius 3 units, from 1 to 15 on the grid. The §4.0.2 rule "Distinct in grayscale" adds that icons which often sit side by side differ in outer shape: the notice icons are a disc (`icon-done`), a rounded square (`icon-info`), a triangle (`icon-needs-input`) and an octagon (`icon-error`).
- **Reason:** The stage 3 review asked to see `icon-done` and `icon-info` side by side at `--size-icon` in grayscale. In the preview both read as the same dark disc; only a 2-unit mark inside told them apart, and you had to look at the mark itself. They were 15.6% apart, just above the 15% floor, and they meet in practice: success and info notices often stack. With the new shape they are 31.8% apart, measured by the check script. The smallest status pair is now `icon-pending` and `icon-stale` at 15.6%: an empty ring against a ring with clock hands. The preview shows that pair, and the next two closest pairs, in grayscale. They read as different at a glance, so they stay.
- **Alternatives considered:**
  - Redrawing `icon-done` instead. Not chosen: the disc with a check is the most familiar "done" mark, and `complete` and the success notice share it.
  - A speech bubble for `icon-info` (38% from the nearest icon). Not chosen: a bubble suggests a message or comment, and `icon-ready` already uses that outline.

## D-058 — `--dash-series-other` is `2px 8px`; every dash and dot is at least 2px

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Changes a value from D-045 · From the stage 3 review
- **Decision:** `--dash-series-other` changes from `1px 6px` to `2px 8px`: sparse dots that still read as background. §3 adds that every dash and dot is at least 2px long. Every chart sample with an "Other" group draws its dash.
- **Reason:** The stage 3 review asked to keep the "Other" dash visible in every chart sample, because `--color-data-other` on `--color-surface-raised` (3.15:1) is the lowest dark pair. The preview measured the drawn pixels of the "Other" line. With `1px 6px` at the 2px line width, each dot is 1px long and is spread over two pixels at half strength. Measured in the browser, no drawn pixel reached 3:1: the best was 1.88:1 in dark and 1.98:1 in light, although the color itself is 3.84:1 and 4.92:1 on the base surface. With 2px dots, the dots reach the color's full ratio. The 3:1 rule of §3.2.8 could not be met as written, so the value changed.
- **Alternatives considered:**
  - `2px 6px`. Not chosen: it is too close to series 3's `2px 4px`.
  - Round line caps on a 1px dash. Not chosen: each dot then becomes 3px long with 4px gaps, which looks almost the same as series 3.

## D-059 — Gridlines run across the plot at the value ticks, in either direction

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Changes the §4.6 Tokens table
- **Decision:** Gridlines are drawn at the value ticks only, across the plot. They are horizontal, or vertical when the value axis is horizontal (horizontal bars). A scatter plot draws them at its vertical axis's ticks.
- **Reason:** §4.6 said "horizontal only, at the value ticks". The bar variant is horizontal, because the categories are names, so its value ticks run along the horizontal axis. Horizontal gridlines there would sit between the bars and help no reading. The rule could not be met as written for horizontal bars.

## D-060 — Focus outlines go inside the element where a clipping box would cut them

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Changes COLOR-06
- **Decision:** Where a scroll container, or another box that clips its content, would cut the focus outline off, the element MUST draw it inside its edge, with `outline-offset: calc(-1 * var(--outline-width-focus))`. This applies to rows in a scrolling list (as before), a chart's plot in its scroll container, header sort buttons in a table's scroll container, and a scroll container inside a card that clips. The §4.0.1 interaction table and the §4.6 `focus-visible` row say the same.
- **Reason:** COLOR-06 allowed an inside outline only for rows in a scrolling list, as a MAY. In the preview, a chart's plot is focusable inside the container that scrolls it sideways (LAYOUT-03). Its outline, 2px outside the plot, was cut off completely, so keyboard focus did not show. Code and table scroll containers sit inside cards that clip to their radius, and had the same problem. "Focus is always visible" could not be met as written.
- **Alternatives considered:** Padding every scroll container by the outline width plus offset. Not chosen: it moves content inward in every card to serve a state that is rarely on screen, and it does not help elements at the scrolled edge.

## D-061 — Preview page conventions

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Extends D-056
- **Decision:** `preview.html`, described in DESIGN.md §5:
  - **Markup:** every sample is a `<figure>` with `data-component` and `data-state`. When a component has variants, `data-variant` names the variant shown, and a variant shown in its plain state has `data-state="default"`. In §4.10 each state figure holds both variants, each block marked with its own `data-variant`.
  - **Static states:** hover, pressed and focus states are drawn with the classes `is-hover`, `is-pressed` and `is-focus`, which reuse the real state rules. Samples are not live regions, do not move focus and do not trap it. The dialog is drawn in place, not as a modal.
  - **Live parts:** the theme control, motion samples, tooltips, the toast, copy, disclosures, tabs and chart keyboard and pointer navigation work as §4 describes.
  - **Theme:** the control sets or removes `data-theme` on `<html>`. The choice is not kept: every load starts at System.
  - **Values:** token values shown next to names are read from `tokens.css` in the browser, so they follow the active theme. Contrast ratios and color values come from the generated block that `scripts/check_tokens.py --write` fills.
  - **Size:** samples sit in columns at least `--size-region-side` wide, or `--size-region-detail-min` for components that live in step detail.
- **Reason:** Stage 5 checks the page against §4 by these attributes, so their meaning has to be fixed now. Drawing interaction states with classes shows every state at once in both themes, which pointer and keyboard alone cannot. Keeping the theme would make the default, System, hard to see on a second visit.
- **Alternatives considered:** A separate figure for each variant of each §4.10 state. Not chosen: it doubles 12 figures to show what one figure shows.

## D-062 — Stacked-bar segment names go beside the last bar, outside the marks

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted · Changes the §4.6 Variants table
- **Decision:** In a stacked bar chart, each segment's name is a direct label beside the last bar, outside the marks, in text tokens. Totals stay labeled at the end of each bar.
- **Reason:** §4.6 asked for "a direct label inside each segment", but COLOR-16 says labels for categorical marks go outside the mark. Segments are categorical marks, and §3 has no label token checked against categorical fills. The two rules could not both be met.

## D-063 — Preview text samples use accented Latin only; U7 still holds for the product

- **Date:** 2026-12-18 · **Stage:** 4 · **Status:** Accepted
- **Decision:** The preview's sample text uses English and accented Latin ("Zürich", "São Paulo", "Łódź") and no other scripts. §5 says so. U7, which asks screens to be checked with data in more than one script, still applies to the product and to its tests.
- **Reason:** The stage 4 brief limits the preview's text to accented Latin. The old §5 outline promised "samples in several scripts", so §5 changes. Right-to-left and other scripts in data stay a product requirement (TYPE-07) that the preview does not show.

## D-064 — The preview stays in English and accented Latin; the checks confirm it is ready for other scripts (Q16)

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted · Answers Q16
- **Decision:** The preview's text stays in English and accented Latin, like every file in this repository (D-063). Instead of showing other scripts, the stage 5 checks confirm in code that the page is ready for them:
  - every column name and text value in the result-table and chart-card samples carries `dir="auto"` on its cell or inside it;
  - the script writes data text only through `dataText()`, which sets `dir="auto"`;
  - the page's CSS uses no physical left or right property or value where a logical one exists.
- **Reason:** The answer to Q16. These checks cover what samples in other scripts would have shown, which is whether data text takes its own direction, without adding scripts that no other file uses. U7 still asks product screens to be tested with data in more than one script. That stays a task for a person (DESIGN.md §6).

## D-065 — The "Still image" box is for the preview only; the product shows the text alone until the images exist (Q17)

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted · Answers Q17
- **Decision:** The preview's 4.10 samples keep the dashed box labelled "Still image". It marks an asset that does not exist yet. DESIGN.md §4.10 and §5.6 now say that the product shows the text alone, meaning the label, caption and progress, with no box, placeholder or empty space, until the still images are delivered. MOTION-08 is unchanged and applies from then on. The character is made in the data agent project (Q15, D-055).
- **Reason:** The answer to Q17. On a sample sheet the box shows where the image will go and how much room it takes. In the product an empty box looks broken, which is MOTION-08's Bad example, so the product shows nothing there until it has the images.

## D-066 — TYPE-07 covers column names and text values, not numbers; SVG text also takes `unicode-bidi: plaintext`

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted · Changes TYPE-07
- **Decision:**
  - Column names, and data values that are text, take `dir="auto"` on their cell or on an element inside it. Text values include names, categories, dates written as text, identifiers and codes (NUM-02).
  - A numeric column's header takes `dir="auto"` on an element inside the cell, so the cell keeps the right alignment of NUM-04.
  - Numbers formatted by §3.4 keep the UI's left-to-right direction and MUST NOT take `dir="auto"`. These are measures, axis ticks, totals and the missing-value markers in number cells.
  - SVG ignores `dir`, so chart text with `dir="auto"` also takes `unicode-bidi: plaintext`. The label's anchor stays where the chart put it.
  - The preview's script writes every text through `dataText()` or `uiText()`. It builds the chart data table and the chart tooltip from elements, not HTML strings, so data is never parsed as markup.
- **Reason:** The stage 5 brief asks whether TYPE-07 covers number cells.
  - Formatted numbers hold digits, separators, signs and Latin unit letters, never right-to-left letters, so `dir="auto"` gains nothing on them.
  - A number cell whose direction followed its content could move its alignment and its sign. In a right-to-left paragraph, "−0.8" shows its minus sign on the right.
  - In the built-in browser, `dir="auto"` on SVG `<text>` changed nothing, while `unicode-bidi: plaintext` ordered a right-to-left label correctly and kept its anchor.
  - The old chart script inserted category and series names into the data table as HTML strings without escaping them.
- **Alternatives considered:** `dir="auto"` on every cell, numbers included. Not chosen: numbers would rely on the browser's fallback direction for no gain, and a check could not tell a misplaced `dir` from a deliberate one.

## D-067 — Variant IDs live in the §4.0 table; a difference that is a state is not a variant

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted · Extends D-056 and D-061
- **Decision:**
  - The §4.0 Component IDs table gains two columns. **States** names the states a component's samples must cover: lists from §1.6, or the component's own States table. **Variants** gives each variant's ID for `data-variant`; variants that the preview does not draw come after "not in the preview".
  - Each Variants part names its variants' IDs in backticks.
  - The code cell's read-only view and editor, and the fix display's `fixing`, `fixed` and `error` forms, are states, so those two components have no variants.
  - The status indicator's variants are its four notice rows: `notice-info`, `notice-success`, `notice-warning` and `notice-error`.
  - The controls' variants are `button`, `field`, `checkbox`, `tabs`, `tooltip`, `menu` and `dialog`.
  - The preview follows:
    - the "line-highlight" sample is the `line` variant;
    - "dialog-unfinished" is the `dialog` variant;
    - the tooltip-and-menu sample is split into `tooltip` and `menu`;
    - "fields" becomes `field`;
    - a `button` sample is added.
- **Reason:** The coverage check needs one list of variants per component, kept in the document. Before this decision:
  - variants were prose;
  - the page used IDs the document never defined, such as "line-highlight", "dialog-unfinished" and "tooltip-menu";
  - two Variants parts listed states.

## D-068 — The checks: one command, a separate module for the preview, a self-test in memory

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted
- **Decision:**
  - `scripts/check_preview.py` holds checks a to g of DESIGN.md §6. `scripts/check_tokens.py` loads it, so `python3 -I scripts/check_tokens.py` stays the one command.
  - `python3 -I scripts/check_tokens.py --self-test` runs each check on a copy of a file that is broken on purpose and held in memory. It fails if any check passes on its broken copy. No broken copy is written to disk.
  - §5.2 holds two lists that the check reads: the table of numbers the page's CSS may use, and the custom properties the page declares. Changing either is a change to DESIGN.md.
  - The page's script writes text only through `dataText()` and `uiText()`. The check confirms this, and that `dataText()` sets `dir="auto"`. A person checks which of the two each call uses (§6).
  - Each failure names the file, the place and, in square brackets, the rule.
- **Reason:** The stage 5 brief asks for one documented command and for checks that keep the document and the preview from drifting apart.
  - A separate file keeps `check_tokens.py` about tokens and §4.
  - Tables in §5.2 make every exception part of the document.
  - The script writes chart text when the page runs, so a check of the markup alone would pass without ever seeing it.
- **Alternatives considered:**
  - Every check in `check_tokens.py`. Not chosen: one file of about 2,000 lines doing two jobs.
  - Running the page in a headless browser. Not chosen: the scripts may use the Python standard library only.

## D-069 — The light theme's default border is darker, so controls keep 3:1 on tinted backgrounds

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted · Changes `--color-border-default` and CONTROL-03
- **Decision:**
  - `--color-border-default` changes from `#858D97` to `#808892` in the light theme. The dark value stays `#727A85`.
  - The checks now require 3:1 for the default border on `--color-surface-hover`, `--color-selection-bg` and the four notice backgrounds, and for the focus ring on the notice and diff backgrounds.
  - CONTROL-03 stays. The pressed background is still below 3:1, at 2.89:1 light and 2.85:1 dark. So a bordered control never sits on a hover or pressed background, because a hovered container turns pressed when clicked.
- **Reason:** The stage 5 read-through computed the default border on every background. Six light-theme pairs fell below 3:1, though §3.2.8 named only one:
  - hover: 2.91:1;
  - selection: 2.89:1;
  - notice info, success and error: 2.95, 2.97 and 2.91:1.

  The error notice holds the "Edit step" and "Retry" buttons (§4.7), and an upload error holds the encoding select (§4.1). So real controls failed WCAG 1.4.11. `#808892` is the lightest step of the same gray that clears 3:1 on all of them: 3.09:1 on selection, 3.11:1 on hover and the error notice. Against the base surface it is 3.58:1.
- **Alternatives considered:** Extending CONTROL-03 to notice and selection backgrounds, and moving the error notice's actions outside it. Not chosen: it changes §4.7's layout, and a checkbox in a selected row would still fail. Darkening the border fixes every case at once, and the checks now hold it.
- Confirmed by the owner on 2026-12-20.

## D-070 — Read-through of §0–§3: number, type and state rules made exact where the document and the page disagreed

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted · Changes P3, P5, NUM-04, NUM-07, NUM-08, NUM-10, NUM-11, TYPE-02, §1.6.2, §1.6.3 and §3.8
- **Decision:**
  - **NUM-08.** Key figures and prose use a suffix with up to 3 significant digits, and trailing zeros after the decimal point are dropped (`−$1.2M`, not `−$1.20M`). An exact count that a provenance line or a sentence states as a count is written in full ("12,480 rows").
    - Confirmed by the owner on 2026-12-20.
  - **NUM-10.** While motion is paused, a live timer shows whole minutes, rounded up so it never reads `0 min`, and updates once a minute.
  - **NUM-04.** Date and time columns align like numbers, right-aligned in tabular figures. Booleans and identifiers are text, aligned to the start.
  - **NUM-11.** A marker's glyph is hidden from screen readers. Its accessible name ("missing") is visually hidden text beside it, because `aria-label` does not name a plain element.
  - **NUM-07 and §3.4.** A duration column reads "Duration (s)", with bare numbers in its cells.
  - **TYPE-02.** Inline code takes the code family and size, and keeps the line height of the text around it.
  - **§1.6.2.** Editing a `running` or `fixing` step, or an earlier one, stops the run and returns the step to `pending` (D-047). When an earlier step is edited, later steps in `error` or `cancelled` also return to `pending`.
  - **§1.6.3.** The `read-only` example is a step's code before the user presses Edit. `selected` takes COLOR-07's treatment, not "a weight change".
  - **§3.8.** Selected backgrounds may fade, over `--motion-duration-feedback`, as §4.0.1 already said.
  - **P3 and P5.** P3 points to §4.0.1 for every state's label, and §1.6.1's column is "Label", not "Example label". P5 no longer allows decimal-point alignment, which NUM-04 does not.
  - **Roles.** No token role names a control that §4 does not define (radio buttons, switches, status dots). Tooltips use `--radius-control`, and progress-bar tracks use `--color-border-subtle`. `--color-accent-fill` and COLOR-04 name the upload area's drag-over border.
  - **The page.** It now shows `--font-family-ui`, the weights of every type role, and the values of `--radius-round`, the shadows and the easings. It also shows a NUM-04 row, and NUM-11 markers with hidden glyphs.
- **Reason:** In each case the page did one thing and the document said another, or two rules said different things:
  - `−$1.2M` broke "3 significant digits";
  - "Updated 2 min" had no rule;
  - the page right-aligned dates under no rule;
  - "Duration (ms)" broke NUM-10;
  - D-047 already let the user edit a running step, but §1.6.2 had no transition for it.

  Each fix follows what the product needs. The rule now says what the page shows.

## D-071 — The first version does not design for increased-contrast or forced-colors modes (Q18)

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted for the first version · Answers Q18 for the first version
- **Decision:** §1.3 no longer lists the OS increased-contrast setting as supported. The product follows the reduced-motion setting. Its colors already meet §3.2.8 in both themes. A later version of this document may design for `prefers-contrast: more` and `forced-colors: active`.
- **Reason:** §1.3 named the increased-contrast setting, but no token, rule or sample handled it. In forced-colors mode, parts drawn as backgrounds would disappear: swatches, progress fills and selection bars. Designing for these modes means new rules for every component, which is beyond a review stage. So the document now says plainly what the first version does not do, and Q18 records who owns the rest.
- Confirmed by the owner on 2026-12-20.

## D-072 — Read-through of §4.0–§4.5: notices, menus, toggles, sorting and the samples made to agree

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted · Changes COLOR-10, CONTROL-04, LAYOUT-04, §4.0.4 and §4.1 to §4.5
- **Decision:**
  - **Notice level (COLOR-10, §4.0.1).** Icons stay hidden from screen readers (§4.0.2). A notice's title says the level, in visible words or as visually hidden text at its start ("Warning: "). Before this, three places said three things, and one of them, "the icon's accessible name", contradicted §4.0.2.
  - **Controls (§4.0.4, CONTROL-04).**
    - A menu is a button with `aria-haspopup="menu"` and `aria-expanded`, and a `role="menu"` of `menuitem` items (`menuitemradio` for a choice), with Up, Down, Home, End, Enter, Space and Escape.
    - A disabled checkbox's label is `--color-text-disabled`.
    - A disabled icon button, which cannot take focus, gives its reason as visible text beside it.
  - **Reserved space (LAYOUT-04).** Reserved space is drawn as the page drew it, a dashed `--color-border-subtle` frame, or a table header with empty rows, with the status indicator centered.
  - **Upload (§4.1).** Once the first question is asked, the file is fixed. Replace is `disabled`, with its reason, and the file name is `read-only`.
  - **Question input (§4.2).**
    - The field clears once the question is accepted.
    - During a run, the placeholder is "Ask a follow-up question" and the button says "Queue".
    - "Replace queued question" is one of the button labels.
  - **Step list (§4.3).**
    - The rerun preview keeps the duration: "Done · 1.2 s · will rerun".
    - The header counts every step in the list, follow-up steps included.
    - "Follow the run" is a toggle with a fixed label and `aria-pressed`, shown on with the selection look (COLOR-07).
    - The question divider is read by screen readers and is not counted as a step.
  - **Result table (§4.5).**
    - Text sorts by locale-aware collation (`Intl.Collator`, English), numbers by value and dates in time order. Missing values sort last.
    - The sort button covers the header cell and uses hover and pressed backgrounds, never the accent.
    - A text first column stays in place when the table scrolls sideways.
    - Tab also reaches rounded cells that have a tooltip (NUM-12).
    - "Show first 10 rows" returns to the preview.
    - Copying announces "Table copied".
    - The outdated notice is an info notice; the step list shows the `stale` state.
  - **The page.**
    - Each code-cell attempt has its own code and output.
    - The copy buttons copy everything and announce what §4 says.
    - The attempt and layout tabs work.
    - The sorted sample is in collation order.
    - Markers have hidden glyphs and visible-to-screen-reader names.
    - Every sample uses only the menu items, options and reasons that §4 defines.
    - A second `error` sample shows the encoding select inside an upload error.
- **Reason:** The read-through found 39 places in §4.0–§4.5 where the page and the document disagreed, or where the document disagreed with itself. Some samples were wrong:
  - code-point order put "Montréal" before "Málaga" and left "Århus" and "Łódź" out of the first ten;
  - the first attempt's code could not produce its own error;
  - sort buttons turned accent-colored on hover, against §4.5's Don'ts.

  Elsewhere the page had to choose because the document was silent: menu roles, the divider, the toggle. The rules now say what was chosen. Where a sample showed something §4 never defined, such as a CSV export or a "Copy data" menu item, the sample changed, not the document.

## D-073 — Read-through of §4.6–§5: chart behavior, fix display labels, toggles and the report made to agree

- **Date:** 2026-12-18 · **Stage:** 5 · **Status:** Accepted · Changes CHART-01, STATUS-01, STEP-04, §1.6.3, §4.6 to §4.10 and §5; records the owner's reading of D-058
- **Decision:**
  - **"Other" (the owner's reading of D-058, accepted at the stage 4 review).** "Every chart sample" means every chart with an "Other" group. Line charts draw its dash and ring marker, and scatter charts its ring marker; both name it. Bar charts show it by its gray color and its label only. In a stacked bar, every segment is named beside the bar, "Other" included, and no label is dropped.
  - **Second cues (CHART-01).** Every series keeps the second cue that the §4.6 Variants table gives its chart type, always drawn. Markers belong only to the types whose cue is a marker: line, grouped bar and scatter.
  - **Chart behavior (§4.6).**
    - Values carry their unit everywhere outside the axes. Table headers read "North (USD M)", and tooltips, announcements and summaries read "$3.42M".
    - "N series and Other": "Other" is not counted as a series.
    - Copy puts tab-separated raw values on the clipboard (NUM-12).
    - The active mark changes only the crosshair, the ring and the tooltip. The plot stays focused, and keeps the active mark in view.
    - Each chart type has its own key map, and the arrow keys never scroll the page.
    - A stacked bar is active as a whole.
    - An axis takes the next larger step when it would have more than 6 ticks.
    - Each type has its own summary pattern.
    - Hit areas cover the whole mark and are at least the target size.
    - The chart tooltip uses `--radius-control`.
  - **Status labels (STATUS-01, §4.7).** The fix display's header is the status indicator, word for word: "Fixing · attempt 2 of 3", "Fixed · after 1 retry · 4.8 s", "Error · 3 attempts". Any longer explanation is the cause sentence below it. Where only the icon fits, the label is visually hidden text beside the hidden icon.
  - **The outdated notice (§4.9, STEP-04).** It is defined once, in §4.9. The step list shows "Outdated · will rerun", and step detail shows the notice above each old output.
  - **Toggles (§1.6.3, §4.10).** A toggle button that is on (`aria-pressed="true"`) stays `pressed`, with the selection look of COLOR-07. This applies to "Follow the run" and the pause control.
  - **Agent status (§4.10).**
    - The label changes with the crossfade of §4.0.1.
    - The compact row's caption is defined per state, and it keeps the `needs-input` notification.
  - **Report (§4.8).** Charts in the report, in S3 and in the exported file, are static SVG with their summary and data table. They have no tooltip, keys, Copy or More.
  - **The page.**
    - The chart samples follow all of the above.
    - The fictional session's numbers agree across charts, and the fixed step is step 2 everywhere.
    - The report's outline is a list, not a second navigation landmark.
    - §5.6 lists the chart cases that have no sample.
- **Reason:** The read-through found 40 places in §4.6 to the end where the page and the document disagreed. The largest group was chart behavior that the script computes when the page runs, so no file check could see it:
  - a seventh tick;
  - an unlabelled "Other" segment;
  - a hover that picked the wrong bar;
  - a plot that was replaced on every key press, so focus moved.

  Elsewhere the document disagreed with itself:
  - "Fixed by the agent after 1 retry" against the status indicator's "Fixed";
  - `pressed` as a moment and as a held toggle;
  - three wordings of the outdated notice.

  Each fix follows the rule that the rest of the document already applied. Where the document was silent, as with stacked bars and heatmap keys, it now says what the page does.

## D-074 — Looking at the rendered page: focus outlines are never covered and never cross text; two checks for code cells

- **Date:** 2026-12-20 · **Stage:** 5 · **Status:** Accepted · Changes COLOR-06, §4.4, §4.5, §4.6, §5.2 and §6; replaces the part of D-060 about a chart's plot
- **Decision:**
  - **Focus (COLOR-06).** Nothing covers a focus outline, and it crosses no text.
    - A table's scroll container has sticky cells, so its outline is drawn above them.
    - A chart's plot shows its outline around the plot's scroll container, not inside the plot's edge.
  - **Headers (§4.5).** The "…" of a truncated header stays visible in a right-aligned header.
  - **Code cells (§4.4).** A cell names one step everywhere: "Code for step 2", "Edit step 2", "Editing step 2", `step_2.py`.
  - **Checks.** Check d now confirms that each numbered code line has a row of its own, and that a code cell names one step. Both have a self-test case. §6.3 asks a person to scroll through the whole page in each theme.
  - **The page.**
    - Code lines are on separate rows again.
    - The export dialog has a gap under its title.
    - The compact agent status has its label and caption on one baseline.
    - The narrow app bar keeps its buttons in one row and cuts the session name in the middle (TYPE-06).
    - The Ask and Queue buttons stay at the end of their row.
    - A chart redrawn with its tooltip open keeps its full width.
    - The sheet menu stays inside its card at 320 px.
    - "About this page" says what moves without a Play button, as §5.2 does.
- **Reason:** Every check passed while every code cell drew all its code on one line, in stage 4 and again at the first push of stage 5. The checks read files and cannot see a layout, and nobody had looked at the whole rendered page. Looking at it found the problems above. Two of them can be checked in the files, so they are. The others are layout, which §6.3 leaves to a person. An outline drawn inside the plot's edge ran through the axis labels, and sticky cells hid most of the outline on a wide table, so a keyboard user could not see what had focus.

## D-075 — DESIGN.md is version 1.0

- **Date:** 2026-12-20 · **Stage:** 5 · **Status:** Accepted
- **Decision:** DESIGN.md carries version 1.0, as set in the stage 5 review. No rule, token or value changes.
- **Reason:** Every section is complete and every open question has an answer. The number had no decision of its own, so this entry records it. Version 1.0 does not mean that everything has been tested: §6.3 lists what still needs a person, including screen readers, reduced motion, and the exported and printed report.
- Confirmed by the owner on 2026-12-20.
