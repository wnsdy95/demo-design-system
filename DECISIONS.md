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
| D-015 | 2026-12-16 | Viewport and report assumptions (A1, A2) | Assumption |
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

- **Date:** 2026-12-16 · **Stage:** 1 · **Status:** Assumption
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
