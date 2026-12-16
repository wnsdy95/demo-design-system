# DESIGN.md — Data analysis agent design system

Version 0.1 · Stage 1 of 5 (context, principles, outline) · Last updated 2026-12-16

This is the design system for a web app in which an AI agent analyses a user's CSV or Excel file. It is written for two readers: people who design and review the product, and AI tools that build its screens. An AI tool should be able to build a screen from this document alone.

Sections marked **TODO** are not written yet. They are undefined: do not fill them in (rule U4).

## Document status

| Section | Status | Written in |
|---|---|---|
| 0. How to use this document | Written | Stage 1 |
| 1. Product context | Written | Stage 1 |
| 2. Principles | Written | Stage 1 |
| 3. Foundations (tokens) | TODO | Stage 2 |
| 4. Components | TODO (spec template written) | Stage 3 |
| 5. Preview page | TODO | Stage 4 |
| 6. Verification | TODO | Stage 5 |
| A. Glossary | Written | Stage 1 |
| B. Screen checklist | Written; grows each stage | Stage 1 |
| C. Open questions | Open | — |

The decisions behind this document, with dates and reasons, are in [DECISIONS.md](DECISIONS.md).

---

## 0. How to use this document

### 0.1 Rule format

- **IDs.** Every rule has an ID so that people and tools can point at it. Prefixes: `U` usage (this section), `P` principles (§2). Later stages add `COLOR`, `TYPE`, `NUM`, `SPACE`, `RADIUS`, `ELEV`, `MOTION` (§3) and `UPLOAD`, `ASK`, `STEP`, `CODE`, `TABLE`, `CHART`, `FIX`, `EXPORT`, `NOTIFY`, `AGENT` (§4). IDs are never reused.
- **Keywords.** MUST, MUST NOT, SHOULD, SHOULD NOT and MAY, in capitals, mean what RFC 2119 and RFC 8174 define. A SHOULD may be broken only with a stated reason.
- **Examples.** Every rule has one **Good** and one **Bad** example. Good is what to build. Bad is a common mistake, followed by why it is wrong; never copy it.
- **Placeholders.** Token names in stage-1 examples (such as `--color-border-subtle`) are placeholders. The real names arrive with §3 in stage 2.

### 0.2 Usage rules

**U1 — Read in order.** Read §0–§2 in full before building anything, then §3, then the §4 entry of each component you build.
- **Good:** Before building the step list, read the step states (§1.6.2), P3 and §4.3.
- **Bad:** Building the step list from §4.3 alone. *Why:* you miss the shared state vocabulary, and the step list ends up with states no other component uses.

**U2 — Use tokens, not raw values.** Every color, font size, space, radius, shadow, duration and easing in product code MUST be a §3 token, referenced by name.
- **Good:** `border-color: var(--color-border-subtle);`
- **Bad:** `border-color: #E5E7EB; /* looks right */` *Why:* it has no dark-theme value and silently drifts from the system.

**U3 — Report gaps; do not invent.** If no token or rule covers what you need, use the closest existing role, mark the spot with a `DESIGN-GAP:` comment, and list the gap in your reply. You MUST NOT add tokens, states or variants in product code.
- **Good:** `/* DESIGN-GAP: no role for chart gridlines; used --color-border-subtle */`, plus one line about it in your reply.
- **Bad:** Adding `--gridline: #333;` to the product stylesheet. *Why:* a value with no role and no light/dark pair, which nobody will find in this document.

**U4 — TODO means undefined.** A section marked TODO has no values yet. Do not fill it with defaults from a UI kit or from memory. Build what is defined and say which TODO blocks the rest.
- **Good:** "§4.6 (chart card) is TODO, so I built the result table only. Charts are blocked on §4.6."
- **Bad:** Styling a chart card with a charting library's default theme. *Why:* the invented style becomes a decision nobody made.

**U5 — Use the canonical states.** State names MUST come from §1.6. A component MUST implement every state its §4 entry lists, not only the default one.
- **Good:** A step row that renders all eight step states of §1.6.2.
- **Bad:** A step row with only "loading" and "success". *Why:* those names do not exist here, and `fixed`, `stale` and `cancelled` are missing.

**U6 — Build both themes.** Every screen MUST work in the light and the dark theme, including content the agent generates, such as chart images.
- **Good:** Charts take background, text and series colors from the active theme's tokens.
- **Bad:** A chart image with a fixed white background in the dark theme. *Why:* a bright block in a dark screen, and its axis text may fail contrast.

**U7 — Test with real content.** Test with mixed Korean and English, long labels and full-size numbers.
- **Good:** Test strings such as `2024년 3분기 지역별 매출 합계 (Total revenue by region, Q3 2024)`, the column name `고객_세그먼트_최종_v2` and the value `-1,234,567,890.12`.
- **Bad:** Testing only with "Lorem ipsum" and `123`. *Why:* it hides the wrapping, truncation and alignment problems that real data causes.

**U8 — When rules conflict.** Apply this order, then report the conflict: it is a bug in this document.
1. Accessibility requirements: contrast, color not the only cue, keyboard access, visible focus, reduced motion
2. Component rules (§4)
3. Foundation rules (§3)
4. Principles (§2)
5. Your own judgment

- **Good:** A §4 rule puts secondary text on a tinted background at 3.9:1. You use a text token that reaches 4.5:1 and report the conflict.
- **Bad:** Shipping 3.9:1 text because the component rule said so. *Why:* accessibility outranks component rules.

**U9 — Name the rules you applied.** When you describe what you built, list the rule IDs you followed, any you could not follow and why, and every `DESIGN-GAP`.
- **Good:** "Step row follows P3 and STEP-02. DESIGN-GAP: no token for the drag handle."
- **Bad:** "Built according to the design system." *Why:* nobody can check it.

Before you deliver a screen, go through the checklist in Appendix B.

---

## 1. Product context

### 1.1 The product

A user uploads a CSV or Excel file and asks a question in plain language. The agent answers in four moves:

1. **Plans** the analysis as a numbered list of steps.
2. **Writes and runs** Python code for each step.
3. **Fixes** the code on its own when it fails, and records what it changed.
4. **Shows results** as tables, charts and written explanations, and assembles them into a report.

The user can go through the steps one by one and edit any of them. Editing a step reruns that step and the steps after it; earlier steps keep their results. The work can be exported as a Jupyter notebook and as a report.

It is a working tool. People keep it open for a long time, watch progress and read numbers. It is not a marketing site.

### 1.2 Users

| User | Who they are | What they do here | What the UI must give them |
|---|---|---|---|
| Domain analyst (primary) | Works in business, operations or research. Knows the data and the question. Reads little or no Python. | Uploads, asks, reads the plan and the results, exports the report. | Plan and results in plain words; a clear next action when something fails; numbers they can trust without reading code. |
| Data analyst (primary) | Reads and writes Python. Checks the agent's work. | Steps through the plan, reads code and auto-fix changes, edits steps, exports the notebook. | Code, raw errors and fix diffs one action away; full keyboard use; a notebook that runs as exported. |
| Report reader (secondary) | Receives the exported report. Never opens the app. | Reads the report on screen or on paper. | Tables and charts that stand alone; the source of every figure; meaning that survives grayscale printing. |

### 1.3 Conditions of use

| Condition | Value | Design consequence |
|---|---|---|
| Device | Desktop and laptop browsers. | Mouse or trackpad and keyboard; hover is never the only way to reach an action. |
| Viewport | Designed for 1280–1920 CSS px wide. Below 1024 CSS px the workspace becomes one column. It MUST still work at 320 CSS px (WCAG 1.4.10 Reflow); tables, code and charts may scroll in two directions there. *(Assumption A1, DECISIONS D-015)* | Layout and breakpoints in §4.0. |
| Session length | 15 minutes to several hours. One step runs from under a second to several minutes. | State readable at a glance when the user comes back to the tab (P3, P4). |
| Themes | Light and dark, both complete. The default follows the OS (`prefers-color-scheme`); the user can override it. | Every color token has two values (§3.2). |
| UI language | Korean or English. | Copy lengths differ; no fixed-width text containers. |
| Data language | Mixed: Korean column names and values, English codes and units. Code is Python with English keywords and Korean column names in strings. | Type rules for mixed text (§3.3); the monospace font needs a Hangul fallback. |
| Files | CSV (UTF-8, or CP949/EUC-KR, which many Korean systems export) and Excel `.xlsx` with one or more sheets. Size limits: open question Q5. | Upload shows the detected encoding and sheet and lets the user change them (§4.1). |
| Assistive tech | Screen readers (VoiceOver, NVDA), browser zoom to 200%, OS reduced-motion and increased-contrast settings. | Every §1.6 state has a text name for screen readers; motion limits in P4. |
| Report output | Exported report readable on screens from 360 CSS px wide and in grayscale print. *(Assumption A2)* | Charts and tables do not rely on color (P3). |

### 1.4 Screens and regions

| ID | Screen | Purpose | Regions |
|---|---|---|---|
| S1 | Start | Begin a session: upload a file, ask the first question, or reopen a recent session. | App bar · upload area · question input · recent sessions |
| S2 | Analysis workspace | Where most time is spent: watch the plan run, inspect and edit steps, read results. | App bar · conversation · plan (step list) · step detail · agent status |
| S3 | Report | Read and adjust the assembled report before export. | App bar · report outline · report body |
| S4 | Export | Choose and produce the notebook and report files. A dialog over S2 or S3. | Dialog |

Regions:

- **App bar:** session name, file name, run controls (run, stop), theme switch, export.
- **Conversation:** the user's questions and the agent's messages (plan summary, questions to the user, final answer).
- **Plan (step list):** the steps in order, each with number, title, state and duration. Selecting a step opens it in step detail.
- **Step detail:** for the selected step: explanation, code cell, outputs (tables, charts, text) and the record of attempts and fixes.
- **Agent status:** the session state in words, and optionally a 3D character that mirrors it (P4, §4.10).

Region sizes and breakpoints: TODO (§4.0).

### 1.5 Main flows

**F1 — First analysis**
1. The user drops or selects a file on S1.
2. The app reads it and shows a file summary: rows, columns, detected column types, encoding, and the sheet for Excel files.
3. The user asks a question. The session moves to `planning`.
4. The plan appears in the step list; every step is `pending`.
5. Steps run in order. Each goes `running` → `done`, or into F2.
6. Each step's outputs appear in step detail when it finishes. The conversation gets a final answer that names the steps it is based on.
7. The session moves to `complete`.

**F2 — Auto-fix**
1. A step's code fails.
2. The step moves to `fixing`: the agent reads the error, changes the code and runs it again (attempt 2 of N; N is open question Q2).
3. If an attempt succeeds, the step moves to `fixed`. Step detail keeps the failed attempt, the error, the code change as a diff and the reason for it.
4. If the agent stops trying, the step moves to `error` and the session to `needs-input`. One notification, which stays until handled, says which step needs the user and what they can do.

**F3 — Edit a middle step**
1. The user opens step *k* and edits its instruction or its code.
2. Before anything runs, the UI says what will rerun: step *k* and steps *k*+1 to *n*. Steps 1 to *k*−1 keep their results.
3. The user confirms.
4. Step *k* moves to `pending`. Every later step that has a result moves to `stale`: its old result stays visible, marked outdated.
5. Step *k* runs, then the later steps run in order and replace their results.

**F4 — Step-through review**
The user moves through the steps in order with previous and next (buttons and keyboard). Each step shows its explanation, code and outputs. The position, for example "Step 3 of 7", is always visible.

**F5 — Export**
The user opens export from S2 or S3, picks the notebook (`.ipynb`), the report, or both, and downloads the files. If any step is not `done` or `fixed`, the dialog lists those steps before the user exports (§4.8).

### 1.6 States

These names are the only state names in this system. Tokens (§3.2) and components (§4) use them exactly as written. Every state needs a visual and a text label (P3); the visuals are defined in §3 and §4. Session, step and interaction states are separate lists, and no name appears in more than one of them.

#### 1.6.1 Session states

Shown in the agent status region and the app bar.

| State | Meaning | Example label (English) |
|---|---|---|
| `empty` | No file yet. | "Add a file to start" |
| `reading-file` | The file is uploading or being read (encoding, sheets, column types). | "Reading file…" |
| `ready` | The file is read; waiting for a question. | "Ready" |
| `planning` | The agent is writing the plan. | "Planning…" |
| `working` | Steps are running; one step is `running` or `fixing`. | "Running step 3 of 7" |
| `needs-input` | Stopped and waiting for the user: a step is in `error`, or the agent asked a question. | "Step 5 needs your input" |
| `complete` | Every step is `done` or `fixed`. | "Done" |
| `stopped` | The user stopped the run. | "Stopped at step 4" |

#### 1.6.2 Step states

| State | Meaning | The user must be able to see | The user can |
|---|---|---|---|
| `pending` | In the plan; not run yet. | Number and title. | Read and edit the step. |
| `running` | Its code is running (first attempt). | That it is the active step; elapsed time. | Stop the run. |
| `fixing` | An attempt failed; the agent is changing the code and running it again. | Attempt number ("attempt 2 of 3"); the error that started the fix. | Stop the run; open the failed attempt. |
| `done` | Succeeded on the first attempt. | Outputs; duration. | Inspect; edit (F3). |
| `fixed` | Succeeded after one or more failed attempts. | Outputs; that the code was changed; what failed and what changed (diff); attempt count. | Inspect the fix; edit (F3). |
| `error` | Failed, and the agent has stopped trying: attempts are used up, or the cause is outside the code (for example, a column the user has to choose). | The error in plain words; the raw error; what the agent tried; what the user can do next. | Edit the step; answer the agent; retry. |
| `stale` | Has a result, but an earlier step changed after it ran. It will rerun. | The old result, marked outdated. | Inspect the old result. |
| `cancelled` | The user stopped the run before this step finished. | Where it stopped; partial output, if any. | Run again from this step. |

Transitions:

| From | To | When |
|---|---|---|
| `pending` | `running` | The run reaches the step. |
| `running` | `done` | The first attempt succeeds. |
| `running` | `fixing` | An attempt fails and attempts remain. |
| `fixing` | `fixed` | A later attempt succeeds. |
| `running`, `fixing` | `error` | Attempts are used up, or the cause is outside the code. |
| `running`, `fixing` | `cancelled` | The user stops the run. |
| `done`, `fixed`, `error`, `cancelled`, `stale` | `pending` | The user edits this step (F3). |
| `done`, `fixed` | `stale` | An earlier step is edited (F3). |
| `stale` | `running` | The rerun reaches the step. |
| `error`, `cancelled` | `running` | The user retries the step. |

A `pending` step after a step in `error` stays `pending` until that step is resolved.

#### 1.6.3 Interaction states

For controls: buttons, inputs, rows, tabs. They combine with the lifecycle states above; a `done` step row can also be `hover`, `focus-visible` or `selected`.

| State | Meaning | Rule |
|---|---|---|
| `default` | At rest. | — |
| `hover` | A pointer is over it. | Never the only way to reveal an action or information. |
| `focus-visible` | It has keyboard focus. | Always visible; the indicator is ≥ 3:1 against adjacent colors (WCAG 1.4.11, 2.4.7). |
| `pressed` | Being activated. | — |
| `selected` | The current choice, such as the open step. | Shown by more than color (for example, a side bar or a weight change), plus `aria-selected` or `aria-current`. |
| `disabled` | Cannot be used now. | The reason MUST be shown as text: helper text, or a tooltip on a control that stays focusable. |
| `read-only` | Visible but not editable, such as the code of a running step. | Looks different from `disabled`; text keeps full contrast. |

#### 1.6.4 Component states

States that belong to one component, such as the upload area's `drag-over`, are defined in that component's §4 entry and are not used anywhere else.

---

## 2. Principles

Five principles explain the rules in §3 and §4. Where a rule exists, follow the rule (U8). Where none exists, decide with these principles and report the gap (U3).

### P1 — The data is the interface

Tables, charts, numbers and code get the space, the contrast and the color. Everything around them stays neutral, so it never competes with data or state.

*Why:* People read results for hours. Every colored or decorated element around the data weakens the signals that matter: state, data series and errors.

**This means**
- Color has three jobs only: encoding data (chart palettes), showing state (status colors) and marking interaction (one accent for the primary action, selection and focus). Everything else uses neutral tokens.
- At most one accent-filled (primary) button per region (§1.4).
- Results sit on the base surface (§3.2.1) with no gradients, illustrations or decorative backgrounds behind tables and charts.
- Result areas get the remaining width; side regions have fixed widths from layout tokens (§4.0).

**This does not mean**
- A flat grey UI where controls are hard to find. Control boundaries and icons still meet 3:1 (WCAG 1.4.11).
- No brand. Brand and personality live in S1 and the agent status region, not inside results.

- **Good:** A result table with a neutral header row, numbers right-aligned in tabular figures, and one out-of-range cell marked with a warning icon and the word "Outlier".
- **Bad:** A table with an accent-colored header, accent-tinted zebra stripes and a gradient card behind it. *Why:* the accent no longer means "you can act here", and the one warning cell no longer stands out.

### P2 — Show the work

Every result can be traced to the step, the code and the input that produced it, and the user can change any step.

*Why:* An agent that writes and fixes its own code is only useful if people can check it. Trust comes from being able to inspect the work, not from confident wording.

**This means**
- Every output (table, chart, number in the report) shows the step that produced it, for example "Step 3", and links to it.
- Auto-fixes are never silent. A `fixed` step shows the error type and message, the code change as a diff, and the number of attempts.
- Details are layered: summary → explanation → code → full log. Each layer is one action (click or key) from the one before.
- Before an edit reruns anything, the UI says which steps will rerun (F3).

**This does not mean**
- Everything expanded by default. The domain analyst sees the summary first; code and logs are one action away.
- Asking for approval at every step. The agent works on its own; the user inspects and changes.

- **Good:** "Step 4 · Fixed after 1 retry — `KeyError: '매출액'`. The column is named `매출 액` (with a space); the code now uses that name. [View change]"
- **Bad:** Step 4 turns green with no trace of the failed attempt, or a toast says "Something went wrong, retrying…" and disappears. *Why:* the user cannot know the code changed, so they cannot check that the fix is right.

### P3 — One state, one look

Each state has one name, one icon, one color role and one label, and they are the same in every component.

*Why:* Users glance at progress while doing something else. A state that looks different in the step list, the code cell and a notification has to be relearned each time. A state shown by color alone is invisible to people with color vision deficiencies and on grayscale prints.

**This means**
- State names come only from §1.6.
- Every state is shown with an icon shape **and** a text label (visible, or as the accessible name where §4 allows icon-only). Color is a third, redundant cue (WCAG 1.4.1).
- Status icons differ in shape, not only in color, so they can be told apart in grayscale.
- `done` and `fixed` look different (different icon and label), although both mean success.
- Chart series can be told apart without color: direct labels, marker shapes or line dashes as well as color.
- A state change is announced to screen readers once, through a polite live region, not for every log line.

**This does not mean**
- Loud states. A state is an icon and its §1.6 label, not a full-row background color.
- More states. If something does not fit §1.6, it is a gap to report (U3), not a new state.

- **Good:** Step rows show a check icon with "Done", a different icon with "Fixed" and a cross icon with "Error", each also in its status color, and all three can be told apart in grayscale.
- **Bad:** A green dot for done and a red dot for error, nothing else; or "running" shown as a spinner in the step list but as a pulsing blue bar in the code cell. *Why:* the first fails for color-blind users and in print; the second makes one state look like two.

### P4 — Calm over long sessions

The interface stays quiet while work happens. Motion, sound and interruptions are used only to tell the user about a change they need to know about.

*Why:* A run can take minutes and a session hours. Constant movement, jumping layout and pop-ups tire people and hide the one change that matters: a step that needs them.

**This means**
- Motion has one of three jobs: showing a state change, keeping spatial continuity (expand, collapse, move) or showing progress. Durations and easing come from motion tokens (§3.8).
- Anything that moves for more than 5 seconds (a progress animation, a 3D character's idle loop) has a pause control (WCAG 2.2.2) and stops when `prefers-reduced-motion: reduce` is set.
- Nothing flashes more than 3 times per second (WCAG 2.3.1). No sound plays unless the user turns it on.
- Arriving results never move what the user is reading. New output fills space reserved for it or appears below. The view does not auto-scroll once the user has scrolled away from the bottom.
- Interruptions match importance. Only `needs-input` creates a notification that stays until handled. Routine progress, such as a step finishing, updates in place without a toast. Focus never moves without a user action.
- A 3D character or object stays in the agent status region, never covers data, shows the same session state as the text next to it, and has a static fallback.

**This does not mean**
- No motion and no 3D. Motion that explains a change is wanted; a 3D agent character is allowed within the limits above.
- Hidden progress. Progress is always visible (step *n* of *m*, elapsed time), just quiet.

- **Good:** The running step row shows "Running · 0:12" and a progress bar inside the row; nothing else on screen moves. When the agent cannot fix step 5, one notification appears and stays: "Step 5 needs your input".
- **Bad:** A full-screen spinner over the results, a toast for every finished step, the page jumping down as each chart renders, and a character bouncing beside the table with no way to pause it. *Why:* the user cannot read while it runs, and the one message that needs them looks like all the others.

### P5 — Exact, comparable numbers

Numbers follow one set of formatting rules, so values in a table column, on a chart axis and in report text can be compared at a glance and are never misleading.

*Why:* The product's output is numbers. Inconsistent precision, missing units or hidden rounding make people distrust a correct analysis, or trust a wrong one.

**This means**
- Numbers that are compared (table columns, axes, key figures) use tabular (fixed-width) figures and are right-aligned or aligned on the decimal point.
- Within a column or axis, every value has the same precision, and the unit appears once, in the header or axis title.
- Missing values (null, NaN, empty) use a distinct marker (§3.4). They are never shown as 0 or as an empty cell.
- Rounding is visible: the displayed value is rounded to the column's precision, and the exact value is available (tooltip and copy).
- One notation for large numbers per table or chart: never 1.2M in one cell and 120만 in the next (rules in §3.4; open question Q6).

**This does not mean**
- Every digit. `0.30000000000000004` is shown at the column's precision, for example `0.3`.
- One precision for everything. Precision is set per measure: for example, KRW amounts with no decimals and percentages with one.

- **Good:** A column headed "Revenue (KRW million)" showing `1,234.5`, `987.0`, the missing-value marker and `12,000.1`, right-aligned in tabular figures.
- **Bad:** The same column showing `1234.5`, `987`, `0` (actually missing), `1.2e4` and `12,000.10`, left-aligned in proportional figures. *Why:* the eye cannot compare magnitudes, and the 0 reports a value that does not exist.

### When principles pull against each other

| Tension | Resolution |
|---|---|
| P2 Show the work vs P4 Calm | Everything is recorded; only the summary and the state are visible by default. A fix is always in the step's record (P2) but announced quietly unless it needs the user (P4). |
| P1 The data is the interface vs brand and 3D | Brand and the agent character live in S1 and the agent status region, never inside result areas. |
| P5 Exact numbers vs readable numbers | Show values rounded to the column's precision; keep the exact value one action away. |

---

## 3. Foundations (tokens)

> **TODO (stage 2).** Nothing in this section is defined yet. Do not invent values (U4).

Every token will have a name, a value (a light and a dark value for colors) and a role: where it is used. No value is added without a role.

Planned contents:

- **3.1 Token structure:** layers (raw values → semantic roles → component tokens, only where needed), naming pattern, light/dark pairing, and the mirror file `tokens.css`.
- **3.2 Color**
  - 3.2.1 Surfaces: page, panel, raised, overlay, code background.
  - 3.2.2 Text and icons: primary, secondary, disabled, inverse, link.
  - 3.2.3 Borders and dividers.
  - 3.2.4 Interaction: accent (primary action), selection, focus indicator.
  - 3.2.5 Status: one role set (text, icon, background, border) for each step state in §1.6.2, plus info, warning and error for notices.
  - 3.2.6 Data: a categorical palette for series, a sequential one for magnitude and a diverging one around a midpoint, plus highlight and "other" colors; each checked under simulated protanopia, deuteranopia and tritanopia.
  - 3.2.7 Code: syntax colors for the code cell, and diff colors (added, removed) for auto-fix changes.
  - 3.2.8 Contrast table: every text/background and non-text pair, light and dark, with the ratio to two decimals (truncated, never rounded up) and the WCAG level it meets.
- **3.3 Typography:** system font stacks (UI sans-serif with Hangul fallbacks; monospace with a Hangul fallback); size scale with line heights and weights; rules for mixed Korean and English (line height, line breaking with `word-break`, letter spacing, matching Hangul and Latin sizes); tabular figures.
- **3.4 Numbers and data formatting:** precision per kind of measure, thousands separators, decimal alignment, negative numbers, percentages, currency (KRW, USD), large-number notation, dates and times, durations ("0:12"), markers for null, NaN and infinity, truncation of long text and numbers, units in headers.
- **3.5 Spacing:** base unit and scale; density.
- **3.6 Radius.**
- **3.7 Elevation:** surface levels; shadows in the light theme, lighter surfaces in the dark theme.
- **3.8 Motion:** durations, easing, what may animate, reduced-motion substitutes, progress indicators, limits for 3D characters and objects.

---

## 4. Components

> **TODO (stage 3).** Only the spec template below is written. Components are undefined (U4).

### 4.0 Shared parts

**Component spec template.** Every component entry will have these parts, in this order:

1. **Purpose:** what it is for and where it appears (screen, region).
2. **Anatomy:** named parts, with a diagram.
3. **Tokens:** every token it uses, by part.
4. **Variants:** only variants with a stated use.
5. **States:** lifecycle states (§1.6) and interaction states, each with its visual and its text.
6. **Behavior:** what happens on each user action and each state change.
7. **Content:** copy rules, number formats, truncation.
8. **Accessibility:** semantics and roles, keyboard map, screen-reader text and live regions, contrast pairs, target size (at least 24 × 24 CSS px, WCAG 2.5.8).
9. **Don'ts.**
10. **Examples:** one Good and one Bad for each rule.

Also in §4.0 (TODO): the **status indicator** (icon, label and color for every §1.6 state, shared by the step list, code cell, error display, notifications and agent status), the status icon shapes (inline SVG, no icon CDN), and the **workspace layout** (region sizes, breakpoints, the one-column layout below 1024 CSS px).

| § | Component | Will cover |
|---|---|---|
| 4.1 | File upload | Drop and select; reading progress; file summary (rows, columns, types, encoding, sheet picker); errors for unsupported type, unreadable encoding and size. |
| 4.2 | Question input | Multi-line input; Korean IME composition (Enter while composing does not send); states while a file is being read or a run is active; suggested questions. |
| 4.3 | Analysis step list | All step states; selected step; "Step n of m"; keyboard navigation (F4); showing which steps will rerun before an edit runs (F3). |
| 4.4 | Code cell | Read-only and editable; syntax colors; line numbers; outputs; switching between attempts; diff of a fix; copy. |
| 4.5 | Result table | Number formats and alignment (§3.4); sticky header; column types; missing values; large tables (row count, virtual scrolling); sort; copy. |
| 4.6 | Chart card | Title and unit; chart; legend or direct labels; source step; data-table alternative for screen readers; image export; color plus a second encoding. |
| 4.7 | Error and auto-fix display | `fixing` (attempt n of N); `fixed` (summary and diff); `error` (plain-language message, raw traceback collapsed, next actions). |
| 4.8 | Report export | Formats; what is included; progress; done; warning for steps that are not `done` or `fixed`. |
| 4.9 | Notifications | Levels (info, success, warning, `needs-input`); inline, toast or persistent; tab title and badge while the user is away; live regions; no focus stealing. |
| 4.10 | Agent presence *(proposed; not in the original component list)* | Session state in words, always; an optional 3D character that mirrors it; size and placement; pause; static fallback. Depends on Q8. |

---

## 5. Preview page

> **TODO (stage 4).**

`preview.html`, using `tokens.css`: one self-contained page, with system fonts and no external files, that renders every token (color swatches with their contrast ratios, the type scale with Korean and English samples, spacing, radius, elevation, motion) and every component in every state, in the light and the dark theme. Reviewers use it to check this document against something they can see.

---

## 6. Verification

> **TODO (stage 5).**

How the document and the preview are checked against each other: contrast ratios recomputed by a script (Python standard library only), token values in `tokens.css` compared with §3, and every state listed in §4 present in the preview. Findings and fixes are recorded in DECISIONS.md.

---

## Appendix A — Glossary

| Term | Meaning |
|---|---|
| Session | One uploaded file with its conversation, plan, results and report. |
| Question | What the user asks, in plain language. |
| Plan | The ordered list of steps the agent proposes to answer the question. |
| Step | One unit of the plan: a title, an explanation, Python code and its outputs. Numbered from 1. |
| Run | Executing the steps in order. **Rerun:** executing a step and the steps after it again. |
| Attempt | One execution of a step's code. Attempt 1 is the original; each auto-fix makes a new attempt. |
| Auto-fix | The agent changing a failed step's code and running it again without being asked. |
| Fix record | What an auto-fix leaves behind: the error, the code change (diff), the reason and the attempt count. |
| Output | What a step produces: a table, a chart, text or a single value. Also called a result. |
| Report | A document assembled from outputs and explanations, for people who do not use the app. |
| Notebook | The `.ipynb` export of the steps' code and outputs. |
| Agent presence | How the agent's state is shown: always as text, optionally as a 3D character. |
| Token | A named design value with a role (§3). |
| Role | Where, and for what, a token is used. |

## Appendix B — Screen checklist

Go through this before delivering any screen. Items that point at a TODO section apply once that section is written.

- [ ] Only tokens; no raw values (U2). Every `DESIGN-GAP` is listed in your reply (U3).
- [ ] Every state in each component's §4 entry is built (U5), each with icon, label and color (P3).
- [ ] The light and the dark theme both work, including agent-generated charts (U6).
- [ ] Contrast: text ≥ 4.5:1; large text ≥ 3:1; control boundaries, icons and focus indicators ≥ 3:1 (§3.2.8).
- [ ] Every action works with the keyboard; focus is always visible and never moves without a user action (P4).
- [ ] Anything that moves for more than 5 s can be paused; `prefers-reduced-motion` is respected; nothing flashes more than 3 times per second (P4).
- [ ] Numbers: tabular figures, aligned, unit in the header, one precision per column, missing-value marker (P5, §3.4).
- [ ] Every output shows the step it came from (P2).
- [ ] Tested with mixed Korean and English text, long labels and full-size numbers (U7).
- [ ] Works at 200% zoom and at 320 CSS px wide (§1.3).
- [ ] Your reply names the rule IDs you followed and any you could not (U9).

## Appendix C — Open questions

| ID | Question | Affects | Needed by |
|---|---|---|---|
| Q1 | Is there a brand color or logo to respect, or is the accent free to choose? | §3.2.4 | Stage 2 |
| Q2 | How many auto-fix attempts per step before `error` (the N in "attempt 2 of N")? | §1.6.2, §4.3, §4.7 | Stage 3 |
| Q3 | Does the user approve the plan before the run starts, or does it start at once? | F1, §4.2, §4.3 | Stage 3 |
| Q4 | Where are charts drawn: in the browser from data, or as images by the agent's Python code? If by Python, chart tokens must also be readable from Python (a JSON copy). | §3.2.6, D-004 | Stage 2 |
| Q5 | File limits: maximum size, rows, columns and sheets? | §4.1, §4.5 | Stage 3 |
| Q6 | Large numbers in the Korean UI: Korean units (만, 억) or K / M / B? | §3.4 | Stage 2 |
| Q7 | Report export format: HTML, PDF or both? | §4.8 | Stage 3 |
| Q8 | Is a 3D character in the first version? If so, does it have a name or a personality? | §3.8, §4.10 | Stage 2 (motion), stage 3 |
| Q9 | One density, or a compact and a comfortable mode? | §3.5 | Stage 2 |
| Q10 | Is the exported report read on phones (assumption A2)? | §4.8 | Stage 3 |
