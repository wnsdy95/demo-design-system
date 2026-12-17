# DESIGN.md — Data analysis agent design system

Version 0.2 · Stage 2 of 5 (tokens) · Last updated 2026-12-17

This is the design system for a web app in which an AI agent analyses a user's CSV or Excel file. It is written for two readers: people who design and review the product, and AI tools that build its screens. An AI tool should be able to build a screen from this document alone.

Sections marked **TODO** are not written yet. They are undefined: do not fill them in (rule U4).

## Document status

| Section | Status | Written in |
|---|---|---|
| 0. How to use this document | Written | Stage 1 |
| 1. Product context | Written | Stage 1 |
| 2. Principles | Written | Stage 1 |
| 3. Foundations (tokens) | Written; values that depend on a component are marked TODO (stage 3) | Stage 2 |
| 4. Components | TODO (spec template written) | Stage 3 |
| 5. Preview page | TODO | Stage 4 |
| 6. Verification | TODO | Stage 5 |
| A. Glossary | Written | Stage 1 |
| B. Screen checklist | Written; grows each stage | Stage 1 |
| C. Open questions | Q1, Q4, Q6, Q8, Q9 answered; the rest open | Stages 1–2 |

The decisions behind this document, with dates and reasons, are in [DECISIONS.md](DECISIONS.md).

---

## 0. How to use this document

### 0.1 Rule format

- **IDs.** Every rule has an ID so that people and tools can point at it. Prefixes: `U` usage (this section), `P` principles (§2), `TOKEN`, `COLOR`, `TYPE`, `NUM`, `SPACE`, `RADIUS`, `ELEV`, `MOTION` (§3). Stage 3 adds `UPLOAD`, `ASK`, `STEP`, `CODE`, `TABLE`, `CHART`, `FIX`, `EXPORT`, `NOTIFY`, `AGENT` (§4). IDs are never reused.
- **Keywords.** MUST, MUST NOT, SHOULD, SHOULD NOT and MAY, in capitals, mean what RFC 2119 and RFC 8174 define. A SHOULD may be broken only with a stated reason.
- **Examples.** Every rule has one **Good** and one **Bad** example. Good is what to build. Bad is a common mistake, followed by why it is wrong; never copy it.
- **Token names.** Every token name in this document exists in §3 and in `tokens.css`; `scripts/check_tokens.py` fails if one does not. Bad examples may show names that do not exist.

### 0.2 Usage rules

**U1 — Read in order.** Read §0–§2 in full before building anything, then §3, then the §4 entry of each component you build.
- **Good:** Before building the step list, read the step states (§1.6.2), P3 and §4.3.
- **Bad:** Building the step list from §4.3 alone. *Why:* you miss the shared state vocabulary, and the step list ends up with states no other component uses.

**U2 — Use tokens, not raw values.** Every color, font size, space, radius, shadow, duration and easing in product code MUST be a §3 token, referenced by name.
- **Good:** `border-color: var(--color-border-subtle);`
- **Bad:** `border-color: #E5E7EB; /* looks right */` *Why:* it has no dark-theme value and silently drifts from the system.

**U3 — Report gaps; do not invent.** If no token or rule covers what you need, use the closest existing role, mark the spot with a `DESIGN-GAP:` comment, and list the gap in your reply. You MUST NOT add tokens, states or variants in product code.
- **Good:** `/* DESIGN-GAP: no role for the panel resize handle; used --color-border-default */`, plus one line about it in your reply.
- **Bad:** Adding `--resize-handle: #333;` to the product stylesheet. *Why:* a value with no role and no light/dark pair, which nobody will find in this document.

**U4 — TODO means undefined.** A section marked TODO has no values yet. Do not fill it with defaults from a UI kit or from memory. Build what is defined and say which TODO blocks the rest.
- **Good:** "§4.6 (chart card) is TODO, so I built the result table only. Charts are blocked on §4.6."
- **Bad:** Styling a chart card with a charting library's default theme. *Why:* the invented style becomes a decision nobody made.

**U5 — Use the canonical states.** State names MUST come from §1.6. A component MUST implement every state its §4 entry lists, not only the default one.
- **Good:** A step row that renders all eight step states of §1.6.2.
- **Bad:** A step row with only "loading" and "success". *Why:* those names do not exist here, and `fixed`, `stale` and `cancelled` are missing.

**U6 — Build both themes.** Every screen MUST work in the light and the dark theme, including content the agent generates, such as tables and charts.
- **Good:** Charts are drawn in the browser from the agent's data and take background, text and series colors from the active theme's tokens (§3.2.6).
- **Bad:** A chart drawn with a fixed white background and black axis text. *Why:* a bright block in a dark screen, and when the theme changes nothing in it follows.

**U7 — Test with real content.** Test with long labels, long column names, full-size and negative numbers, codes and units, and data in more than one script.
- **Good:** Test strings such as the header `Total revenue by region and sales channel, Q3 2024 (excluding returns and cancelled orders)`, the column name `customer_segment_final_v2_after_dedup`, the values `-1,234,567,890.12` and `0.000123`, the code `SKU-00042-B`, the unit header `Revenue (USD M)`, and a few right-to-left and emoji values in a text column.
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
| UI language | English only (D-018). | Copy is English; still no fixed-width text containers, since labels come from the user's data. |
| Data language | Any script, including right-to-left scripts and emoji, in column names and values; codes and units are often Latin. Code is Python with English keywords; column names inside strings can be in any script. Text is typed in through an input method editor (IME) in many languages. | Font stacks fall back per character (§3.3); data keeps its own direction (TYPE-07); inputs respect IME composition (§4.2). |
| Files | CSV (UTF-8, or a legacy regional encoding, which many older systems export) and Excel `.xlsx` with one or more sheets. Size limits: open question Q5. | Upload shows the detected encoding and sheet and lets the user change them (§4.1). |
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
- **Agent status:** the session state in words, and the 3D agent character that mirrors it (P4, §3.8.1, §4.10).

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
- No personality. The product has no brand color or logo (D-016); its personality is the calm agent character, which lives in the agent status region, not inside results (§3.8.1).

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

- **Good:** "Step 4 · Fixed after 1 retry — `KeyError: 'net_revenue'`. The column is named `net revenue` (with a space); the code now uses that name. [View change]"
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
- The 3D agent character stays in the agent status region, never covers data, shows the same session state as the text next to it, and has a static fallback (§3.8.1).

**This does not mean**
- No motion and no 3D. Motion that explains a change is wanted, and the first version has a 3D agent character within the limits above (D-020).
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
- One notation for large numbers per table or chart: never `1.2M` in one cell and `1,200K` or `1,200,000` in the next (NUM-08).

**This does not mean**
- Every digit. `0.30000000000000004` is shown at the column's precision, for example `0.3`.
- One precision for everything. Precision is set per kind of measure: for example, counts with no decimals, USD amounts with two and percentages with one (§3.4).

- **Good:** A column headed "Revenue (USD)" showing `1,234.50`, `987.00`, the missing-value marker and `−12,000.10`, right-aligned in tabular figures.
- **Bad:** The same column showing `1234.5`, `987`, `0` (actually missing), `1.2e4` and `(12,000.1)`, left-aligned in proportional figures. *Why:* the eye cannot compare magnitudes, and the 0 reports a value that does not exist.

### When principles pull against each other

| Tension | Resolution |
|---|---|
| P2 Show the work vs P4 Calm | Everything is recorded; only the summary and the state are visible by default. A fix is always in the step's record (P2) but announced quietly unless it needs the user (P4). |
| P1 The data is the interface vs the 3D character | The agent character lives only in the agent status region, never inside result areas (MOTION-07). |
| P5 Exact numbers vs readable numbers | Show values rounded to the column's precision; keep the exact value one action away. |

---

## 3. Foundations (tokens)

This section defines every token. [tokens.css](tokens.css) mirrors it; when the two disagree, this section wins (D-006). `python3 -I scripts/check_tokens.py` (D-034) fails if any value differs, computes every contrast ratio and color-vision result quoted here, and fails if a generated table below is out of date.

Sizes in px are CSS px at the browser's default root font size of 16 px. Type, spacing and control sizes are in `rem`, so they grow when a user raises their default font size; borders, radii, shadows and the minimum target size are in px.

Values that can only be decided together with a component are marked **TODO (stage 3)** where they come up.

### 3.1 Token structure

**Layers.** There are three layers, and no raw palette: there is no `--blue-500`. Every value sits on a token that has a role (D-022).

| Layer | Examples | Who may reference it |
|---|---|---|
| Role tokens | `--color-surface-base`, `--space-4`, `--motion-duration-state` | Product code and components |
| State and notice tokens | `--color-step-fixed`, `--color-session-needs-input`, `--color-notice-warning-bg` | Product code and components. Each one is an alias of a tone token. |
| Tone tokens | `--color-tone-success-fg` | Only other tokens, inside `tokens.css` (TOKEN-01) |

Stage 3 may add component tokens, but only as aliases of role tokens, never with new values.

**Naming.** `--{category}-{group}-{role}[-{variant}]`, lowercase, words joined by hyphens. Categories: `color`, `font`, `type`, `space`, `size`, `radius`, `border-width`, `outline`, `shadow`, `z`, `motion`. Examples: `--color-text-secondary`, `--type-body-size`, `--motion-duration-enter`.

**Light and dark.** Every color token has a light and a dark value (D-023):

- Light values, and every token that does not change with the theme, are declared on `:root`, which also sets `color-scheme: light`.
- Dark values are declared twice, identically: in `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { … } }` and in `:root[data-theme="dark"] { … }`. Both set `color-scheme: dark`, so native controls and scrollbars match.
- `data-theme="light"` on `<html>` forces the light theme; `data-theme="dark"` forces dark; no attribute follows the OS.
- Aliases (`var(--…)`) are declared once, on `:root`. They resolve per theme because the dark blocks also apply to `:root`.

**Reduced motion.** `@media (prefers-reduced-motion: reduce) { :root { … } }` sets the values in the "Reduced motion" column of §3.8.

**Reading the tables.** A token table has the columns Token, Light, Dark and Role (colors), Token, Value and Role (the same in both themes), or Token, Value, Reduced motion and Role (motion). `scripts/check_tokens.py` reads these tables, so every token in `tokens.css` appears in exactly one row.

**TOKEN-01 — Reference role, state and notice tokens only.** Product code MUST NOT reference `--color-tone-*` tokens or raw values.
- **Good:** `.step-status { color: var(--color-step-fixed); }`
- **Bad:** `.step-status { color: var(--color-tone-fixed-fg); }` *Why:* if `fixed` is later mapped to another tone, this element does not follow, and one state ends up with two looks (P3).

**TOKEN-02 — Switch themes only on `<html>`.** The theme MUST be set by the OS preference or by `data-theme` on the `<html>` element. Components MUST NOT contain `prefers-color-scheme` queries or theme-specific values.
- **Good:** `document.documentElement.dataset.theme = "dark";`
- **Bad:** `<main data-theme="dark">`. *Why:* the dark values are declared on `:root[data-theme="dark"]`, so this does nothing; copying the dark block onto other elements would still leave aliases such as `--color-step-done`, which are computed on `:root`, in the light theme.

**TOKEN-03 — Opaque colors wherever contrast counts.** Text, icons, control boundaries, focus indicators and data marks MUST use opaque tokens. Transparency is allowed only in `--color-scrim` and in shadows.
- **Good:** row hover uses `background: var(--color-surface-hover);`
- **Bad:** row hover uses `background: rgba(0, 0, 0, 0.04);` *Why:* the result depends on what is underneath, so its contrast cannot be computed or checked.

### 3.2 Color

Color has three jobs (P1): encoding data (§3.2.6), showing state (§3.2.5) and marking interaction (§3.2.4). Everything else is neutral (§3.2.1–§3.2.3).

#### 3.2.1 Surfaces

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-surface-base` | `#FFFFFF` | `#121519` | Result areas: step detail, report body, tables, the chart background, the S1 start area. |
| `--color-surface-subtle` | `#F6F7F9` | `#181C21` | Side regions: app bar, conversation, step list. Table header rows. |
| `--color-surface-code` | `#F3F5F7` | `#1C2127` | Code cells, inline code, raw error text. |
| `--color-surface-raised` | `#FFFFFF` | `#22272E` | Menus, popovers, tooltips, toasts and dialogs, always with a shadow and an outline (§3.7). |
| `--color-surface-hover` | `#EDEFF2` | `#262C34` | Hover background of rows, list items, menu items and secondary buttons. |
| `--color-surface-pressed` | `#E4E7EB` | `#2E353E` | Pressed background of the same controls. |
| `--color-scrim` | `rgba(17, 20, 24, 0.45)` | `rgba(0, 0, 0, 0.6)` | Backdrop behind dialogs (S4). Never behind text that must be read. |

**COLOR-01 — One surface per region.** Result areas MUST use `--color-surface-base`; side regions `--color-surface-subtle`; code `--color-surface-code`; menus, popovers, tooltips, toasts and dialogs `--color-surface-raised`.
- **Good:** A chart card in step detail sits on `--color-surface-base` with a `--color-border-subtle` outline.
- **Bad:** A chart card on `--color-surface-subtle` inside step detail, "to make it stand out". *Why:* the data no longer sits on the surface its colors were checked against (§3.2.6), and the card looks like a side region.

#### 3.2.2 Text and icons

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-text-primary` | `#1B1F24` | `#E6E9ED` | Body text, headings, table values, default code text, notice body text. |
| `--color-text-secondary` | `#57606A` | `#A3ABB5` | Metadata, captions, axis and tick labels, placeholders, units, missing-value markers (NUM-11). Also the neutral state color, through `--color-tone-neutral-fg`. |
| `--color-text-disabled` | `#9BA2AA` | `#5F6670` | Labels of disabled controls only. Exempt from contrast requirements (WCAG 1.4.3); never used for readable text. |
| `--color-text-on-accent` | `#FFFFFF` | `#121519` | Text and icons on an accent fill: the primary button, checked checkboxes. |

Icons have no tokens of their own. An icon takes `currentColor`, the color of the text it labels; a state icon takes its state token (§3.2.5).

**COLOR-02 — Text uses text tokens; icons follow their text.** Text MUST use `--color-text-primary` or `--color-text-secondary`, or a state, notice, accent or code token where those sections say so. Icons MUST use `currentColor`.
- **Good:** The caption "Updated 2 min ago" in `--color-text-secondary`, with a clock icon in `currentColor`.
- **Bad:** Placeholder text in `--color-text-disabled`. *Why:* a placeholder is text the user needs to read; the disabled color reaches only 2.40:1 on `--color-surface-subtle`.

#### 3.2.3 Borders

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-border-subtle` | `#E2E5E9` | `#2B3038` | Dividers between regions and rows, table cell lines, chart gridlines, outlines of cards and raised surfaces. Decorative: no contrast requirement. |
| `--color-border-default` | `#858D97` | `#727A85` | Boundaries that identify a control: inputs, checkboxes, radio buttons, secondary buttons. Chart axis lines. At least 3:1. |

**COLOR-03 — A border that identifies a control uses the default border.** Inputs, checkboxes, radio buttons, secondary buttons and chart axis lines MUST use `--color-border-default`. Dividers, table lines, gridlines and card outlines MUST use `--color-border-subtle`.
- **Good:** A text input outlined in `--color-border-default` on `--color-surface-base`.
- **Bad:** A text input outlined in `--color-border-subtle`. *Why:* 1.26:1 against white; people with low vision cannot find the field (WCAG 1.4.11).

#### 3.2.4 Interaction

The accent is indigo (D-024). No status color is indigo, so the accent always means "you can act here".

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-accent-fill` | `#4A44D4` | `#8F90FA` | Background of the primary button and of checked checkboxes, radio buttons and switches. |
| `--color-accent-fill-hover` | `#3E38BA` | `#A3A4FF` | The same controls on hover. |
| `--color-accent-fill-pressed` | `#342FA0` | `#B4B5FF` | The same controls while pressed. |
| `--color-accent-text` | `#4640CC` | `#A7A9FF` | Links (always underlined), text buttons, icons of accent actions. |
| `--color-selection-bg` | `#EDEDFC` | `#262850` | Background of the selected item: the open step, a selected table row, the current tab. |
| `--color-selection-indicator` | `#4A44D4` | `#8F90FA` | The bar of `--border-width-indicator` beside the selected item. |
| `--color-focus-ring` | `#4A44D4` | `#A7A9FF` | The keyboard focus outline. |

**COLOR-04 — The accent marks what you can act on.** Accent tokens MUST be used only for the primary action, checked controls, selection, focus and links. A region (§1.4) MUST NOT contain more than one accent-filled button.
- **Good:** The export dialog has one filled "Export" button and an outlined "Cancel" button.
- **Bad:** Accent-colored section headings in the report. *Why:* the accent then appears on things that do nothing, and the real actions stop standing out (P1).

**COLOR-05 — Links are underlined.** Links MUST be underlined in every state, in `--color-accent-text`.
- **Good:** "See step 3", underlined, inside an explanation.
- **Bad:** A link shown by color alone that underlines only on hover. *Why:* color alone separates it from the text around it (WCAG 1.4.1), and keyboard users never see the hover.

**COLOR-06 — Focus is always visible.** Every focusable element MUST show, on `:focus-visible`, `outline: var(--outline-width-focus) solid var(--color-focus-ring)` with `outline-offset: var(--outline-offset-focus)`. Rows inside a scrolling list MAY use `outline-offset: calc(-1 * var(--outline-width-focus))` so the outline is not clipped.
- **Good:** A focused step row shows the 2 px indigo outline inside its edges, even while it is also selected.
- **Bad:** `:focus { outline: none; }` with a background change only. *Why:* the hover background is only 1.07:1 against the step list's surface; keyboard users lose their place (WCAG 2.4.7).

**COLOR-07 — Selection shows by more than color.** A selected item MUST have `--color-selection-bg`, the `--color-selection-indicator` bar on its leading edge, and `aria-selected="true"` or `aria-current`.
- **Good:** The open step: tinted background, indigo bar on the left, `aria-current="step"`.
- **Bad:** The open step shown only by the tinted background. *Why:* the tint is only 1.08:1 against the step list's surface in the light theme; in grayscale or for low-vision users nothing looks selected.

#### 3.2.5 Status

Status colors say whose turn it is (D-025):

| Tone | Meaning | Step states | Session states | Notice level |
|---|---|---|---|---|
| neutral (gray) | Nothing is happening to it now. | `pending`, `stale`, `cancelled` | `empty`, `ready`, `stopped` | — |
| info (blue) | The agent is working. | `running`, `fixing` | `reading-file`, `planning`, `working` | info |
| success (green) | Finished. | `done` | `complete` | success |
| fixed (teal) | Finished after the agent changed its code; worth a look. | `fixed` | — | — |
| warning (amber) | Needs the user. | — | `needs-input` | warning |
| danger (red) | Failed. | `error` | — | error |

`fixing` is blue, not amber: while it fixes, it is still the agent's turn (P4). Amber is kept for "your turn", so `needs-input` stands out.

Tone tokens. Product code never references these (TOKEN-01).

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-tone-neutral-fg` | `var(--color-text-secondary)` | `var(--color-text-secondary)` | Icon and label of neutral states. |
| `--color-tone-info-fg` | `#1D5FBF` | `#6EA8FE` | Icon and label of info states; info notice icon and title. |
| `--color-tone-info-bg` | `#EAF1FC` | `#14243A` | Background of info notices. |
| `--color-tone-success-fg` | `#1A7034` | `#5CC983` | Icon and label of success states; success notice icon and title. |
| `--color-tone-success-bg` | `#E8F4EC` | `#132A1D` | Background of success notices. |
| `--color-tone-fixed-fg` | `#0D6E6A` | `#4CC9C0` | Icon and label of the `fixed` step state. |
| `--color-tone-warning-fg` | `#8A5000` | `#E5A84B` | Icon and label of `needs-input`; warning notice icon and title. |
| `--color-tone-warning-bg` | `#FCF2E0` | `#2D2312` | Background of warning notices. |
| `--color-tone-danger-fg` | `#B42318` | `#FF8A80` | Icon and label of the `error` step state; error notice icon and title. |
| `--color-tone-danger-bg` | `#FCEBEA` | `#331A19` | Background of error notices. |

State tokens: the icon and label color of every state in §1.6.

| Token | Value | Role |
|---|---|---|
| `--color-step-pending` | `var(--color-tone-neutral-fg)` | Step state `pending`. |
| `--color-step-running` | `var(--color-tone-info-fg)` | Step state `running`. |
| `--color-step-fixing` | `var(--color-tone-info-fg)` | Step state `fixing`. |
| `--color-step-done` | `var(--color-tone-success-fg)` | Step state `done`. |
| `--color-step-fixed` | `var(--color-tone-fixed-fg)` | Step state `fixed`. |
| `--color-step-error` | `var(--color-tone-danger-fg)` | Step state `error`. |
| `--color-step-stale` | `var(--color-tone-neutral-fg)` | Step state `stale`. |
| `--color-step-cancelled` | `var(--color-tone-neutral-fg)` | Step state `cancelled`. |
| `--color-session-empty` | `var(--color-tone-neutral-fg)` | Session state `empty`. |
| `--color-session-reading-file` | `var(--color-tone-info-fg)` | Session state `reading-file`. |
| `--color-session-ready` | `var(--color-tone-neutral-fg)` | Session state `ready`. |
| `--color-session-planning` | `var(--color-tone-info-fg)` | Session state `planning`. |
| `--color-session-working` | `var(--color-tone-info-fg)` | Session state `working`. |
| `--color-session-needs-input` | `var(--color-tone-warning-fg)` | Session state `needs-input`. |
| `--color-session-complete` | `var(--color-tone-success-fg)` | Session state `complete`. |
| `--color-session-stopped` | `var(--color-tone-neutral-fg)` | Session state `stopped`. |

Notice tokens: banners and toasts at four levels. The `needs-input` notification (P4) uses the warning level.

| Token | Value | Role |
|---|---|---|
| `--color-notice-info-fg` | `var(--color-tone-info-fg)` | Icon and title of info notices. |
| `--color-notice-info-bg` | `var(--color-tone-info-bg)` | Background of info notices. |
| `--color-notice-success-fg` | `var(--color-tone-success-fg)` | Icon and title of success notices. |
| `--color-notice-success-bg` | `var(--color-tone-success-bg)` | Background of success notices. |
| `--color-notice-warning-fg` | `var(--color-tone-warning-fg)` | Icon and title of warning notices, including `needs-input`. |
| `--color-notice-warning-bg` | `var(--color-tone-warning-bg)` | Background of warning notices. |
| `--color-notice-error-fg` | `var(--color-tone-danger-fg)` | Icon and title of error notices. |
| `--color-notice-error-bg` | `var(--color-tone-danger-bg)` | Background of error notices. |

State icon shapes and the status indicator layout: **TODO (stage 3, §4.0)**.

**COLOR-08 — A state wears its state token, and never alone.** A state's icon and label MUST use `--color-step-{state}` or `--color-session-{state}`, and the state MUST show both its icon and its label (P3).
- **Good:** A step row shows the `fixed` icon and the label "Fixed", both in `--color-step-fixed`.
- **Bad:** Done steps get a full-row background in `--color-tone-success-bg`. *Why:* the state takes over the row (P3 asks for an icon and a label, not a loud row), and tone tokens are not for product code (TOKEN-01).

**COLOR-09 — Status colors mean status only.** State, tone and notice tokens MUST NOT be used for anything that is not a state or a notice: not for negative numbers, chart series or decoration.
- **Good:** A fall shows as "−4.2" in a "Change (%)" column, in `--color-text-primary`.
- **Bad:** Negative values in `--color-step-error` red. *Why:* red means "a step failed"; a falling number is not an error, and readers go looking for a problem that does not exist.

**COLOR-10 — A notice has a tone, an icon and its level in words.** A notice MUST use `--color-notice-{level}-bg` for its background, `--color-notice-{level}-fg` for its icon and title, and `--color-text-primary` for its body. Its title or its icon's accessible name MUST say the level ("Warning", "Error").
- **Good:** A warning notice: warning icon named "Warning", title "12 rows have no date" in `--color-notice-warning-fg`, body in `--color-text-primary`.
- **Bad:** A pale yellow box with body text and no icon. *Why:* the level is carried by color alone (WCAG 1.4.1).

#### 3.2.6 Data

Charts are drawn in the browser from data, with the active theme's tokens (D-017). Chart chrome uses existing tokens:

| Chart part | Token |
|---|---|
| Plot and card background | `--color-surface-base` |
| Gridlines | `--color-border-subtle` |
| Axis lines | `--color-border-default` |
| Tick labels, axis titles, legend text, direct labels, values | `--color-text-secondary` (ticks) and `--color-text-primary` (labels and values), caption or body type |
| Tooltip | `--color-surface-raised` with `--shadow-overlay` |

Marker shapes, line dashes, mark sizes and the legend layout: **TODO (stage 3, §4.6)**.

**Categorical palette.** Seven named series plus "Other", in a fixed order (D-027).

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-data-cat-1` | `#0095FF` | `#0B90FF` | Series 1 (blue). |
| `--color-data-cat-2` | `#7C4308` | `#E86500` | Series 2 (orange: brown in light, orange in dark). |
| `--color-data-cat-3` | `#349474` | `#59E6C2` | Series 3 (green). |
| `--color-data-cat-4` | `#C976B0` | `#CC4DB5` | Series 4 (pink). |
| `--color-data-cat-5` | `#9D902E` | `#E0CC4F` | Series 5 (olive in light, yellow in dark). |
| `--color-data-cat-6` | `#7B1A9E` | `#D6B6FE` | Series 6 (purple). |
| `--color-data-cat-7` | `#BF3B48` | `#FF9295` | Series 7 (red). |
| `--color-data-other` | `#6E707A` | `#737279` | The "Other" group (series beyond the seventh), and every non-highlighted series when one is highlighted (COLOR-15). |
| `--color-data-highlight` | `#D2410F` | `#FF7A45` | The one emphasized series or value (COLOR-15). |

**Sequential scale (D-028).** One hue (blue), seven steps from low to high. Light theme: light to dark; dark theme: dark to light, so higher values always stand further from the background.

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-data-seq-1` | `#ECF5FE` | `#16324D` | Lowest bin of a magnitude scale. |
| `--color-data-seq-2` | `#C7DFFA` | `#1C4770` | Bin 2. |
| `--color-data-seq-3` | `#9CC5F0` | `#225F97` | Bin 3. |
| `--color-data-seq-4` | `#6FA8E2` | `#3076B9` | Bin 4 (middle). |
| `--color-data-seq-5` | `#488DD1` | `#579ADC` | Bin 5. |
| `--color-data-seq-6` | `#196CB3` | `#88B9EC` | Bin 6. |
| `--color-data-seq-7` | `#064F89` | `#BED9F6` | Highest bin. |

**Diverging scale.** Blue below the midpoint, orange above it, gray at the midpoint; blue and orange stay distinct under all three simulations.

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-data-div-1` | `#17559B` | `#B5D4F8` | Furthest below the midpoint. |
| `--color-data-div-2` | `#598EC8` | `#6AA2E1` | Below the midpoint. |
| `--color-data-div-3` | `#9EBEE0` | `#3F70AD` | Just below the midpoint. |
| `--color-data-div-4` | `#ECEFF1` | `#3A3D41` | The midpoint (0, a target or an average, named in the legend). |
| `--color-data-div-5` | `#DDB18D` | `#9B5E30` | Just above the midpoint. |
| `--color-data-div-6` | `#C37944` | `#D58B4B` | Above the midpoint. |
| `--color-data-div-7` | `#8B4113` | `#F4C89D` | Furthest above the midpoint. |

**Labels inside marks.** Text inside a filled mark uses one of two label tokens, chosen per step by the table below.

| Token | Value | Role |
|---|---|---|
| `--color-data-label-dark` | `#1B1F24` | Text inside a filled data mark whose step lists `data-label-dark`. |
| `--color-data-label-light` | `#FFFFFF` | Text inside a filled data mark whose step lists `data-label-light`. |

<!-- generated:scales -->
| Step | Light | L* | Label | Ratio | Dark | L* | Label | Ratio |
|---|---|---|---|---|---|---|---|---|
| `--color-data-seq-1` | `#ECF5FE` | 96.1 | `data-label-dark` | 15.02:1 | `#16324D` | 20.0 | `data-label-light` | 13.14:1 |
| `--color-data-seq-2` | `#C7DFFA` | 87.9 | `data-label-dark` | 12.11:1 | `#1C4770` | 29.2 | `data-label-light` | 9.61:1 |
| `--color-data-seq-3` | `#9CC5F0` | 78.0 | `data-label-dark` | 9.19:1 | `#225F97` | 39.2 | `data-label-light` | 6.66:1 |
| `--color-data-seq-4` | `#6FA8E2` | 67.2 | `data-label-dark` | 6.60:1 | `#3076B9` | 48.4 | `data-label-light` | 4.75:1 |
| `--color-data-seq-5` | `#488DD1` | 57.1 | `data-label-dark` | 4.73:1 | `#579ADC` | 61.9 | `data-label-dark` | 5.56:1 |
| `--color-data-seq-6` | `#196CB3` | 44.5 | `data-label-light` | 5.47:1 | `#88B9EC` | 73.5 | `data-label-dark` | 8.04:1 |
| `--color-data-seq-7` | `#064F89` | 32.8 | `data-label-light` | 8.44:1 | `#BED9F6` | 85.6 | `data-label-dark` | 11.39:1 |
| `--color-data-div-1` | `#17559B` | 36.1 | `data-label-light` | 7.47:1 | `#B5D4F8` | 83.8 | `data-label-dark` | 10.83:1 |
| `--color-data-div-2` | `#598EC8` | 57.7 | `data-label-dark` | 4.83:1 | `#6AA2E1` | 65.2 | `data-label-dark` | 6.20:1 |
| `--color-data-div-3` | `#9EBEE0` | 75.7 | `data-label-dark` | 8.59:1 | `#3F70AD` | 46.5 | `data-label-light` | 5.08:1 |
| `--color-data-div-4` | `#ECEFF1` | 94.3 | `data-label-dark` | 14.33:1 | `#3A3D41` | 25.6 | `data-label-light` | 10.91:1 |
| `--color-data-div-5` | `#DDB18D` | 75.3 | `data-label-dark` | 8.47:1 | `#9B5E30` | 45.9 | `data-label-light` | 5.20:1 |
| `--color-data-div-6` | `#C37944` | 57.7 | `data-label-dark` | 4.84:1 | `#D58B4B` | 64.3 | `data-label-dark` | 6.01:1 |
| `--color-data-div-7` | `#8B4113` | 36.6 | `data-label-light` | 7.33:1 | `#F4C89D` | 83.4 | `data-label-dark` | 10.72:1 |

Adjacent steps differ by at least 5 L* and change in one direction (sequential) or toward the midpoint (diverging) in normal vision and in all three simulations; mirrored diverging steps differ by at most 5 L*.
<!-- /generated:scales -->

**Color vision check.** Method (D-027):

1. **Simulation:** Machado, Oliveira & Fernandes (2009), "A Physiologically-based Model for Simulation of Color Vision Deficiency", *IEEE Transactions on Visualization and Computer Graphics* 15(6), 1291–1298, doi:10.1109/TVCG.2009.113. We use the published matrices for severity 1.0, which the authors give as dichromacy (protanopia, deuteranopia, tritanopia), applied to linear-light sRGB values and clipped to 0–1. The model is built for red–green deficiencies; its tritan result is an approximation, so the tritanopia row is a weaker guarantee than the other two.
2. **Difference:** CIEDE2000 (ΔE₀₀) between every pair of the eight categorical colors (seven series plus "Other"), in CIELAB with a D65 white. The script's implementation reproduces published test pairs from Sharma, Wu & Dalal (2005), *Color Research & Application* 30(1), 21–30, before it reports anything.
3. **Thresholds:** the smallest difference between any two colors MUST be at least **20 in normal vision** and at least **10 under each simulation**. Reasons: a ΔE₀₀ of about 1 is just noticeable between large patches side by side, and Szafir (2018), "Modeling Color Difference for Visualization Design", *IEEE TVCG* 24(1), found that the difference people need grows as marks get smaller, so chart marks need many times that. As a reference point, the Okabe–Ito palette, designed for color-blind readers, scores 10.86 to 12.24 under the same three simulations with this script's method, and 3 of its 8 colors are below 3:1 against white. 10 keeps our palette at that level. 20 in normal vision keeps every pair clearly different for readers who see all colors. Color is never the only cue (COLOR-13), so these thresholds make telling series apart easier; they are not what makes it possible.

<!-- generated:color-vision -->
| Theme | Vision | Smallest CIEDE2000 difference | Between | Required | Result |
|---|---|---|---|---|---|
| light | normal | 24.91 | cat-4, cat-7 | ≥ 20 | pass |
| light | protanopia | 12.87 | cat-1, cat-4 | ≥ 10 | pass |
| light | deuteranopia | 12.66 | cat-2, cat-7 | ≥ 10 | pass |
| light | tritanopia | 12.59 | cat-1, cat-3 | ≥ 10 | pass |
| dark | normal | 25.30 | cat-2, cat-7 | ≥ 20 | pass |
| dark | protanopia | 13.91 | cat-3, cat-7 | ≥ 10 | pass |
| dark | deuteranopia | 12.75 | cat-1, cat-4 | ≥ 10 | pass |
| dark | tritanopia | 12.84 | cat-2, cat-4 | ≥ 10 | pass |

| Theme | Vision | Highlight vs other, CIEDE2000 | Required | Result |
|---|---|---|---|---|
| light | normal | 31.96 | ≥ 20 | pass |
| light | protanopia | 30.23 | ≥ 10 | pass |
| light | deuteranopia | 32.51 | ≥ 10 | pass |
| light | tritanopia | 29.78 | ≥ 10 | pass |
| dark | normal | 33.58 | ≥ 20 | pass |
| dark | protanopia | 28.67 | ≥ 10 | pass |
| dark | deuteranopia | 35.01 | ≥ 10 | pass |
| dark | tritanopia | 30.31 | ≥ 10 | pass |
<!-- /generated:color-vision -->

**COLOR-11 — Series keep their color.** Series MUST take `--color-data-cat-1` to `--color-data-cat-7` in a fixed order of entities (first appearance in the unfiltered data, or the sort order of the category), and an entity MUST keep its color in every chart of the session, whatever filters remove.
- **Good:** "North" is series 1 in every chart, also when a filter hides "East".
- **Bad:** After a filter removes one series, the others are recolored in order. *Why:* the reader's "blue is North" becomes wrong without warning.

**COLOR-12 — At most seven named series.** Beyond seven, the smallest series MUST be grouped into "Other" in `--color-data-other`, or the chart MUST be split into small multiples. A chart MUST NOT reuse or generate a color for an eighth series.
- **Good:** 12 regions: the 7 largest by value, plus "Other (5 regions)".
- **Bad:** The eighth series cycles back to `--color-data-cat-1`. *Why:* two series share a color.

**COLOR-13 — Every series has a second cue, and text stays in text colors.** Series MUST also be told apart by direct labels, marker shape or line dash (§4.6). Legend text, labels and values MUST use text tokens, never a series color.
- **Good:** A line chart with each line's name at its end in `--color-text-primary`, beside a short colored line segment.
- **Bad:** Legend entries written in each series' color. *Why:* most series colors are below 4.5:1 as text (series 1 is 3.11:1 on white in the light theme), and color stays the only cue.

**COLOR-14 — Sequential for magnitude; diverging only around a real midpoint.** The sequential scale MUST be used for values from low to high. The diverging scale MUST be used only when the data has a midpoint that means something (0, a target, an average), and the legend MUST name it. Continuous scales interpolate in CIELAB between adjacent steps.
- **Good:** "Change vs last year" on the diverging scale, with 0% at `--color-data-div-4` and the legend saying "0% = no change".
- **Bad:** Order counts on the diverging scale. *Why:* readers look for a meaningful middle that does not exist.

**COLOR-15 — One highlight at a time.** To emphasize one series or value, it MUST use `--color-data-highlight` and every other series `--color-data-other`. A chart MUST NOT have more than one highlight or highlight with a categorical color.
- **Good:** The answer to the user's question, "Region with the largest drop", in the highlight color; the other regions in "Other" gray.
- **Bad:** The answer in `--color-data-cat-7` among six other colored series. *Why:* it competes with the others instead of standing out.

**COLOR-16 — Labels inside marks use the step's label token.** Text inside a filled mark (a heatmap cell, a label inside a bar) MUST use the label token the scale table names for that step and theme. Labels for categorical marks go outside the mark, in text tokens.
- **Good:** A heatmap cell on `--color-data-seq-6` in the light theme uses `--color-data-label-light`.
- **Bad:** Dark text on every heatmap cell. *Why:* on the darkest steps it falls below 4.5:1 and the value cannot be read.

#### 3.2.7 Code

Default code text is `--color-text-primary`. Operators and punctuation use it too; decorators and class names use the function color.

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-code-keyword` | `#7A3BC4` | `#C4A3FF` | Python keywords: `def`, `for`, `import`, `return`. |
| `--color-code-string` | `#1E6B3A` | `#7DD394` | String literals, including column names in strings. |
| `--color-code-number` | `#A04500` | `#F0A060` | Number literals. |
| `--color-code-comment` | `#5F6873` | `#8E99A6` | Comments. |
| `--color-code-function` | `#0B5C8E` | `#6CB6FF` | Function and method names, decorators, class names. |
| `--color-code-builtin` | `#A3326B` | `#F28DC0` | Built-ins and constants: `len`, `print`, `True`, `None`. |
| `--color-diff-added-bg` | `#E3F3E8` | `#15291C` | Background of an added line in a fix diff. |
| `--color-diff-removed-bg` | `#FBE7E6` | `#33191A` | Background of a removed line in a fix diff. |
| `--color-diff-added-fg` | `#1A7034` | `#5CC983` | The "+" marker and gutter of an added line. |
| `--color-diff-removed-fg` | `#B42318` | `#FF8A80` | The "−" marker and gutter of a removed line. |

**COLOR-17 — Syntax color is a reading aid; diffs carry markers.** Code MUST stay readable without its colors (every syntax color reaches 4.5:1 on the code and diff backgrounds). Every diff line MUST start with a "+" or "−" marker in its diff color, not only a colored background.
- **Good:** `− df = pd.read_csv(path)` on `--color-diff-removed-bg`, with the "−" in `--color-diff-removed-fg`.
- **Bad:** Added and removed lines shown only by green and red backgrounds. *Why:* red and green backgrounds look alike to protanopes and deuteranopes, and disappear in grayscale print.

#### 3.2.8 Contrast

What is required (D-026):

- **Text: 4.5:1 at every size.** We do not use WCAG's 3:1 allowance for large text, so a text token is safe at any size.
- **Non-text: 3:1** for control boundaries (`--color-border-default`), the primary button shape (`--color-accent-fill`), the focus ring against every surface it can sit on, the selection indicator, and categorical, highlight and "other" marks against the chart background.
- **Exempt:** disabled text (WCAG 1.4.3). It is listed for information only.
- **Not required:** decorative borders (dividers, gridlines), the scrim, shadows, and sequential or diverging steps against the background (their values are in labels or tooltips, COLOR-16).

Ratios use the WCAG 2.x relative-luminance formula, computed by `scripts/check_tokens.py`, and are truncated to two decimals: 4.499 is written 4.49 and fails (D-009). Tone colors are checked on every surface where text can sit (base, subtle, code, raised, hover, pressed, selection), so every state color passes on all of them.

<!-- generated:contrast -->
| Foreground | Background | Required | Light | Dark |
|---|---|---|---|---|
| `--color-text-primary` | `--color-surface-base` | 4.5:1 (text) | 16.56:1 | 15.03:1 |
| `--color-text-primary` | `--color-surface-subtle` | 4.5:1 (text) | 15.44:1 | 14.05:1 |
| `--color-text-primary` | `--color-surface-code` | 4.5:1 (text) | 15.15:1 | 13.30:1 |
| `--color-text-primary` | `--color-surface-raised` | 4.5:1 (text) | 16.56:1 | 12.33:1 |
| `--color-text-primary` | `--color-surface-hover` | 4.5:1 (text) | 14.37:1 | 11.55:1 |
| `--color-text-primary` | `--color-surface-pressed` | 4.5:1 (text) | 13.35:1 | 10.17:1 |
| `--color-text-primary` | `--color-selection-bg` | 4.5:1 (text) | 14.28:1 | 11.48:1 |
| `--color-text-primary` | `--color-notice-info-bg` | 4.5:1 (text) | 14.57:1 | 12.83:1 |
| `--color-text-primary` | `--color-notice-success-bg` | 4.5:1 (text) | 14.65:1 | 12.52:1 |
| `--color-text-primary` | `--color-notice-warning-bg` | 4.5:1 (text) | 14.91:1 | 12.67:1 |
| `--color-text-primary` | `--color-notice-error-bg` | 4.5:1 (text) | 14.36:1 | 13.23:1 |
| `--color-text-primary` | `--color-diff-added-bg` | 4.5:1 (text) | 14.39:1 | 12.62:1 |
| `--color-text-primary` | `--color-diff-removed-bg` | 4.5:1 (text) | 13.93:1 | 13.31:1 |
| `--color-text-secondary` | `--color-surface-base` | 4.5:1 (text) | 6.38:1 | 7.88:1 |
| `--color-text-secondary` | `--color-surface-subtle` | 4.5:1 (text) | 5.96:1 | 7.37:1 |
| `--color-text-secondary` | `--color-surface-code` | 4.5:1 (text) | 5.84:1 | 6.98:1 |
| `--color-text-secondary` | `--color-surface-raised` | 4.5:1 (text) | 6.38:1 | 6.47:1 |
| `--color-text-secondary` | `--color-surface-hover` | 4.5:1 (text) | 5.54:1 | 6.06:1 |
| `--color-text-secondary` | `--color-surface-pressed` | 4.5:1 (text) | 5.15:1 | 5.33:1 |
| `--color-text-secondary` | `--color-selection-bg` | 4.5:1 (text) | 5.51:1 | 6.02:1 |
| `--color-text-secondary` | `--color-notice-info-bg` | 4.5:1 (text) | 5.62:1 | 6.73:1 |
| `--color-text-secondary` | `--color-notice-success-bg` | 4.5:1 (text) | 5.65:1 | 6.57:1 |
| `--color-text-secondary` | `--color-notice-warning-bg` | 4.5:1 (text) | 5.75:1 | 6.65:1 |
| `--color-text-secondary` | `--color-notice-error-bg` | 4.5:1 (text) | 5.54:1 | 6.94:1 |
| `--color-accent-text` | `--color-surface-base` | 4.5:1 (text) | 7.32:1 | 8.51:1 |
| `--color-accent-text` | `--color-surface-subtle` | 4.5:1 (text) | 6.83:1 | 7.95:1 |
| `--color-accent-text` | `--color-surface-raised` | 4.5:1 (text) | 7.32:1 | 6.98:1 |
| `--color-accent-text` | `--color-surface-hover` | 4.5:1 (text) | 6.36:1 | 6.54:1 |
| `--color-accent-text` | `--color-selection-bg` | 4.5:1 (text) | 6.32:1 | 6.50:1 |
| `--color-text-on-accent` | `--color-accent-fill` | 4.5:1 (text) | 6.84:1 | 6.57:1 |
| `--color-text-on-accent` | `--color-accent-fill-hover` | 4.5:1 (text) | 8.46:1 | 8.11:1 |
| `--color-text-on-accent` | `--color-accent-fill-pressed` | 4.5:1 (text) | 10.19:1 | 9.58:1 |
| `--color-tone-info-fg` | `--color-surface-base` | 4.5:1 (text) | 6.10:1 | 7.58:1 |
| `--color-tone-info-fg` | `--color-surface-subtle` | 4.5:1 (text) | 5.69:1 | 7.08:1 |
| `--color-tone-info-fg` | `--color-surface-code` | 4.5:1 (text) | 5.58:1 | 6.70:1 |
| `--color-tone-info-fg` | `--color-surface-raised` | 4.5:1 (text) | 6.10:1 | 6.22:1 |
| `--color-tone-info-fg` | `--color-surface-hover` | 4.5:1 (text) | 5.29:1 | 5.82:1 |
| `--color-tone-info-fg` | `--color-surface-pressed` | 4.5:1 (text) | 4.91:1 | 5.13:1 |
| `--color-tone-info-fg` | `--color-selection-bg` | 4.5:1 (text) | 5.26:1 | 5.78:1 |
| `--color-tone-success-fg` | `--color-surface-base` | 4.5:1 (text) | 6.15:1 | 8.83:1 |
| `--color-tone-success-fg` | `--color-surface-subtle` | 4.5:1 (text) | 5.74:1 | 8.26:1 |
| `--color-tone-success-fg` | `--color-surface-code` | 4.5:1 (text) | 5.63:1 | 7.82:1 |
| `--color-tone-success-fg` | `--color-surface-raised` | 4.5:1 (text) | 6.15:1 | 7.25:1 |
| `--color-tone-success-fg` | `--color-surface-hover` | 4.5:1 (text) | 5.34:1 | 6.79:1 |
| `--color-tone-success-fg` | `--color-surface-pressed` | 4.5:1 (text) | 4.96:1 | 5.98:1 |
| `--color-tone-success-fg` | `--color-selection-bg` | 4.5:1 (text) | 5.31:1 | 6.75:1 |
| `--color-tone-fixed-fg` | `--color-surface-base` | 4.5:1 (text) | 6.07:1 | 9.08:1 |
| `--color-tone-fixed-fg` | `--color-surface-subtle` | 4.5:1 (text) | 5.66:1 | 8.49:1 |
| `--color-tone-fixed-fg` | `--color-surface-code` | 4.5:1 (text) | 5.56:1 | 8.04:1 |
| `--color-tone-fixed-fg` | `--color-surface-raised` | 4.5:1 (text) | 6.07:1 | 7.45:1 |
| `--color-tone-fixed-fg` | `--color-surface-hover` | 4.5:1 (text) | 5.27:1 | 6.98:1 |
| `--color-tone-fixed-fg` | `--color-surface-pressed` | 4.5:1 (text) | 4.89:1 | 6.14:1 |
| `--color-tone-fixed-fg` | `--color-selection-bg` | 4.5:1 (text) | 5.24:1 | 6.94:1 |
| `--color-tone-warning-fg` | `--color-surface-base` | 4.5:1 (text) | 6.50:1 | 8.74:1 |
| `--color-tone-warning-fg` | `--color-surface-subtle` | 4.5:1 (text) | 6.06:1 | 8.17:1 |
| `--color-tone-warning-fg` | `--color-surface-code` | 4.5:1 (text) | 5.95:1 | 7.74:1 |
| `--color-tone-warning-fg` | `--color-surface-raised` | 4.5:1 (text) | 6.50:1 | 7.17:1 |
| `--color-tone-warning-fg` | `--color-surface-hover` | 4.5:1 (text) | 5.64:1 | 6.72:1 |
| `--color-tone-warning-fg` | `--color-surface-pressed` | 4.5:1 (text) | 5.24:1 | 5.92:1 |
| `--color-tone-warning-fg` | `--color-selection-bg` | 4.5:1 (text) | 5.61:1 | 6.68:1 |
| `--color-tone-danger-fg` | `--color-surface-base` | 4.5:1 (text) | 6.57:1 | 8.01:1 |
| `--color-tone-danger-fg` | `--color-surface-subtle` | 4.5:1 (text) | 6.13:1 | 7.49:1 |
| `--color-tone-danger-fg` | `--color-surface-code` | 4.5:1 (text) | 6.01:1 | 7.09:1 |
| `--color-tone-danger-fg` | `--color-surface-raised` | 4.5:1 (text) | 6.57:1 | 6.58:1 |
| `--color-tone-danger-fg` | `--color-surface-hover` | 4.5:1 (text) | 5.70:1 | 6.16:1 |
| `--color-tone-danger-fg` | `--color-surface-pressed` | 4.5:1 (text) | 5.29:1 | 5.42:1 |
| `--color-tone-danger-fg` | `--color-selection-bg` | 4.5:1 (text) | 5.67:1 | 6.12:1 |
| `--color-notice-info-fg` | `--color-notice-info-bg` | 4.5:1 (text) | 5.37:1 | 6.47:1 |
| `--color-notice-success-fg` | `--color-notice-success-bg` | 4.5:1 (text) | 5.44:1 | 7.36:1 |
| `--color-notice-warning-fg` | `--color-notice-warning-bg` | 4.5:1 (text) | 5.85:1 | 7.37:1 |
| `--color-notice-error-fg` | `--color-notice-error-bg` | 4.5:1 (text) | 5.70:1 | 7.06:1 |
| `--color-code-keyword` | `--color-surface-code` | 4.5:1 (text) | 5.91:1 | 7.73:1 |
| `--color-code-keyword` | `--color-diff-added-bg` | 4.5:1 (text) | 5.61:1 | 7.34:1 |
| `--color-code-keyword` | `--color-diff-removed-bg` | 4.5:1 (text) | 5.43:1 | 7.74:1 |
| `--color-code-string` | `--color-surface-code` | 4.5:1 (text) | 5.96:1 | 8.96:1 |
| `--color-code-string` | `--color-diff-added-bg` | 4.5:1 (text) | 5.66:1 | 8.50:1 |
| `--color-code-string` | `--color-diff-removed-bg` | 4.5:1 (text) | 5.49:1 | 8.97:1 |
| `--color-code-number` | `--color-surface-code` | 4.5:1 (text) | 5.74:1 | 7.63:1 |
| `--color-code-number` | `--color-diff-added-bg` | 4.5:1 (text) | 5.45:1 | 7.25:1 |
| `--color-code-number` | `--color-diff-removed-bg` | 4.5:1 (text) | 5.28:1 | 7.64:1 |
| `--color-code-comment` | `--color-surface-code` | 4.5:1 (text) | 5.17:1 | 5.59:1 |
| `--color-code-comment` | `--color-diff-added-bg` | 4.5:1 (text) | 4.91:1 | 5.31:1 |
| `--color-code-comment` | `--color-diff-removed-bg` | 4.5:1 (text) | 4.75:1 | 5.60:1 |
| `--color-code-function` | `--color-surface-code` | 4.5:1 (text) | 6.54:1 | 7.53:1 |
| `--color-code-function` | `--color-diff-added-bg` | 4.5:1 (text) | 6.21:1 | 7.15:1 |
| `--color-code-function` | `--color-diff-removed-bg` | 4.5:1 (text) | 6.02:1 | 7.54:1 |
| `--color-code-builtin` | `--color-surface-code` | 4.5:1 (text) | 5.95:1 | 7.21:1 |
| `--color-code-builtin` | `--color-diff-added-bg` | 4.5:1 (text) | 5.65:1 | 6.84:1 |
| `--color-code-builtin` | `--color-diff-removed-bg` | 4.5:1 (text) | 5.47:1 | 7.21:1 |
| `--color-diff-added-fg` | `--color-diff-added-bg` | 4.5:1 (text) | 5.35:1 | 7.42:1 |
| `--color-diff-added-fg` | `--color-surface-code` | 4.5:1 (text) | 5.63:1 | 7.82:1 |
| `--color-diff-removed-fg` | `--color-diff-removed-bg` | 4.5:1 (text) | 5.53:1 | 7.10:1 |
| `--color-diff-removed-fg` | `--color-surface-code` | 4.5:1 (text) | 6.01:1 | 7.09:1 |
| `--color-border-default` | `--color-surface-base` | 3:1 (non-text) | 3.35:1 | 4.21:1 |
| `--color-border-default` | `--color-surface-subtle` | 3:1 (non-text) | 3.13:1 | 3.94:1 |
| `--color-border-default` | `--color-surface-code` | 3:1 (non-text) | 3.07:1 | 3.73:1 |
| `--color-border-default` | `--color-surface-raised` | 3:1 (non-text) | 3.35:1 | 3.46:1 |
| `--color-accent-fill` | `--color-surface-base` | 3:1 (non-text) | 6.84:1 | 6.57:1 |
| `--color-accent-fill` | `--color-surface-subtle` | 3:1 (non-text) | 6.38:1 | 6.14:1 |
| `--color-accent-fill` | `--color-surface-raised` | 3:1 (non-text) | 6.84:1 | 5.39:1 |
| `--color-focus-ring` | `--color-surface-base` | 3:1 (non-text) | 6.84:1 | 8.51:1 |
| `--color-focus-ring` | `--color-surface-subtle` | 3:1 (non-text) | 6.38:1 | 7.95:1 |
| `--color-focus-ring` | `--color-surface-code` | 3:1 (non-text) | 6.26:1 | 7.53:1 |
| `--color-focus-ring` | `--color-surface-raised` | 3:1 (non-text) | 6.84:1 | 6.98:1 |
| `--color-focus-ring` | `--color-surface-hover` | 3:1 (non-text) | 5.94:1 | 6.54:1 |
| `--color-focus-ring` | `--color-surface-pressed` | 3:1 (non-text) | 5.51:1 | 5.75:1 |
| `--color-focus-ring` | `--color-selection-bg` | 3:1 (non-text) | 5.90:1 | 6.50:1 |
| `--color-selection-indicator` | `--color-selection-bg` | 3:1 (non-text) | 5.90:1 | 5.01:1 |
| `--color-selection-indicator` | `--color-surface-subtle` | 3:1 (non-text) | 6.38:1 | 6.14:1 |
| `--color-selection-indicator` | `--color-surface-base` | 3:1 (non-text) | 6.84:1 | 6.57:1 |
| `--color-data-cat-1` | `--color-surface-base` | 3:1 (non-text) | 3.11:1 | 5.62:1 |
| `--color-data-cat-2` | `--color-surface-base` | 3:1 (non-text) | 7.88:1 | 5.48:1 |
| `--color-data-cat-3` | `--color-surface-base` | 3:1 (non-text) | 3.72:1 | 11.78:1 |
| `--color-data-cat-4` | `--color-surface-base` | 3:1 (non-text) | 3.13:1 | 4.61:1 |
| `--color-data-cat-5` | `--color-surface-base` | 3:1 (non-text) | 3.24:1 | 11.26:1 |
| `--color-data-cat-6` | `--color-surface-base` | 3:1 (non-text) | 8.45:1 | 10.44:1 |
| `--color-data-cat-7` | `--color-surface-base` | 3:1 (non-text) | 5.33:1 | 8.54:1 |
| `--color-data-other` | `--color-surface-base` | 3:1 (non-text) | 4.92:1 | 3.84:1 |
| `--color-data-highlight` | `--color-surface-base` | 3:1 (non-text) | 4.66:1 | 7.08:1 |
| `--color-text-disabled` | `--color-surface-base` | none (disabled) | 2.57:1 | 3.15:1 |
| `--color-text-disabled` | `--color-surface-subtle` | none (disabled) | 2.40:1 | 2.95:1 |

Lowest required ratio, light theme: 3.07:1 (`--color-border-default` on `--color-surface-code`).
Lowest required ratio, dark theme: 3.46:1 (`--color-border-default` on `--color-surface-raised`).
<!-- /generated:contrast -->

Every state token, resolved, with its lowest ratio on those seven surfaces:

<!-- generated:states -->
| State token | Resolves to | Lowest ratio on the text surfaces, light | Lowest ratio, dark |
|---|---|---|---|
| `--color-step-pending` | `var(--color-tone-neutral-fg)` | 5.15:1 | 5.33:1 |
| `--color-step-running` | `var(--color-tone-info-fg)` | 4.91:1 | 5.13:1 |
| `--color-step-fixing` | `var(--color-tone-info-fg)` | 4.91:1 | 5.13:1 |
| `--color-step-done` | `var(--color-tone-success-fg)` | 4.96:1 | 5.98:1 |
| `--color-step-fixed` | `var(--color-tone-fixed-fg)` | 4.89:1 | 6.14:1 |
| `--color-step-error` | `var(--color-tone-danger-fg)` | 5.29:1 | 5.42:1 |
| `--color-step-stale` | `var(--color-tone-neutral-fg)` | 5.15:1 | 5.33:1 |
| `--color-step-cancelled` | `var(--color-tone-neutral-fg)` | 5.15:1 | 5.33:1 |
| `--color-session-empty` | `var(--color-tone-neutral-fg)` | 5.15:1 | 5.33:1 |
| `--color-session-reading-file` | `var(--color-tone-info-fg)` | 4.91:1 | 5.13:1 |
| `--color-session-ready` | `var(--color-tone-neutral-fg)` | 5.15:1 | 5.33:1 |
| `--color-session-planning` | `var(--color-tone-info-fg)` | 4.91:1 | 5.13:1 |
| `--color-session-working` | `var(--color-tone-info-fg)` | 4.91:1 | 5.13:1 |
| `--color-session-needs-input` | `var(--color-tone-warning-fg)` | 5.24:1 | 5.92:1 |
| `--color-session-complete` | `var(--color-tone-success-fg)` | 4.96:1 | 5.98:1 |
| `--color-session-stopped` | `var(--color-tone-neutral-fg)` | 5.15:1 | 5.33:1 |
<!-- /generated:states -->

### 3.3 Typography

**Font stacks.** System fonts only (D-005, D-029). The browser falls back per character to other installed fonts, so data in any script renders without a web font.

| Token | Value | Role |
|---|---|---|
| `--font-family-ui` | `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans", "Helvetica Neue", Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji"` | All text except code: UI, prose, table values, chart labels. |
| `--font-family-mono` | `ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas, "Liberation Mono", "DejaVu Sans Mono", monospace` | Code cells, inline code, raw errors and tracebacks. |

Platform fonts are named instead of `system-ui` so that Latin text and figures come from the same family whatever the OS language. Characters the monospace font lacks fall back to a proportional font, so code never relies on column alignment of non-Latin text.

**Weights.**

| Token | Value | Role |
|---|---|---|
| `--font-weight-regular` | `400` | Body, prose, captions, code. |
| `--font-weight-medium` | `500` | Labels: buttons, field labels, column headers, tabs. |
| `--font-weight-semibold` | `600` | Headings and key figures; the only weight for emphasis. |

**Type roles.** A role sets size, line height and weight together (TYPE-02). px values at the default 16 px root.

| Token | Value | Role |
|---|---|---|
| `--type-caption-size` | `0.75rem` | Caption (12 px): timestamps, durations, tick labels, footnotes, row counts. |
| `--type-caption-line-height` | `1rem` | Caption line height (16 px). |
| `--type-caption-weight` | `var(--font-weight-regular)` | Caption weight. |
| `--type-body-size` | `0.875rem` | Body (14 px): default UI text, table values, step titles, conversation messages. |
| `--type-body-line-height` | `1.25rem` | Body line height (20 px). |
| `--type-body-weight` | `var(--font-weight-regular)` | Body weight. |
| `--type-label-size` | `0.875rem` | Label (14 px): buttons, field labels, column headers, tabs. |
| `--type-label-line-height` | `1.25rem` | Label line height (20 px). |
| `--type-label-weight` | `var(--font-weight-medium)` | Label weight. |
| `--type-prose-size` | `0.9375rem` | Prose (15 px): step explanations, report paragraphs, the agent's final answer. |
| `--type-prose-line-height` | `1.5rem` | Prose line height (24 px). |
| `--type-prose-weight` | `var(--font-weight-regular)` | Prose weight. |
| `--type-code-size` | `0.8125rem` | Code (13 px), with `--font-family-mono`. |
| `--type-code-line-height` | `1.25rem` | Code line height (20 px), so code lines align with body lines. |
| `--type-code-weight` | `var(--font-weight-regular)` | Code weight. |
| `--type-section-size` | `1rem` | Section (16 px): section titles in step detail, chart card titles, dialog titles. |
| `--type-section-line-height` | `1.5rem` | Section line height (24 px). |
| `--type-section-weight` | `var(--font-weight-semibold)` | Section weight. |
| `--type-heading-size` | `1.25rem` | Heading (20 px): screen titles, report section headings. |
| `--type-heading-line-height` | `1.75rem` | Heading line height (28 px). |
| `--type-heading-weight` | `var(--font-weight-semibold)` | Heading weight. |
| `--type-title-size` | `1.5rem` | Title (24 px): the report title, the S1 headline. |
| `--type-title-line-height` | `2rem` | Title line height (32 px). |
| `--type-title-weight` | `var(--font-weight-semibold)` | Title weight. |
| `--type-figure-size` | `1.75rem` | Figure (28 px): a key figure, the single-value output of a step. |
| `--type-figure-line-height` | `2.25rem` | Figure line height (36 px). |
| `--type-figure-weight` | `var(--font-weight-semibold)` | Figure weight. |

**TYPE-01 — Two font stacks, no web fonts.** Text MUST use `--font-family-ui`, except code, inline code and raw errors, which MUST use `--font-family-mono`. Pages MUST NOT load fonts.
- **Good:** A traceback in `--font-family-mono` at the code role.
- **Bad:** `@import` of a hosted web font. *Why:* an external request (D-005), and a font that may not cover the scripts in the user's data.

**TYPE-02 — Use a type role whole.** Text MUST take its size, line height and weight from the same role.
- **Good:** A chart card title uses `--type-section-size`, `--type-section-line-height` and `--type-section-weight`.
- **Bad:** A heading size with the body line height. *Why:* when the title wraps, its lines overlap.

**TYPE-03 — Tabular figures where numbers are compared.** Table values, axis ticks, key figures, durations and live timers MUST set `font-variant-numeric: tabular-nums`.
- **Good:** The elapsed time "0:12" becomes "0:13" without the label beside it moving.
- **Bad:** Proportional figures in a numeric column. *Why:* "1,111" is narrower than "8,888", so digits do not line up and magnitudes are misread (P5).

**TYPE-04 — 12 px is the smallest text.** Text MUST NOT be smaller than `--type-caption-size`.
- **Good:** A crowded axis shows every second tick label at caption size.
- **Bad:** Tick labels at 10 px so that every tick fits. *Why:* hard to read at the viewing distances of long sessions; dropping labels loses nothing, since the gridlines remain.

**TYPE-05 — Prose lines stop at 72 characters.** Prose MUST have `max-width: var(--size-measure-prose)`.
- **Good:** A step explanation in a 1600 px wide step detail wraps at 72 characters.
- **Bad:** The same paragraph running the full width. *Why:* lines over 200 characters long make the eye lose its way back to the next line.

**TYPE-06 — Wrap or truncate by kind.** Each kind of text MUST follow its row:

| Kind | Rule |
|---|---|
| Buttons, menu items, tabs | One line, never truncated. Copy keeps them short (§4, stage 3). |
| Step titles, chart titles, column headers | Wrap to at most 2 lines, then truncate at the end with "…". The full text is in a tooltip and the accessible name. |
| Text values in tables | One line, truncated at the end with "…" at the column's maximum width. The full value appears on hover and keyboard focus, and in copy. |
| File names and identifiers | Truncated in the middle, keeping the start and the extension: `quarterly_rev…_v2.csv`. |
| Long unbroken strings in prose (identifiers, URLs) | `overflow-wrap: anywhere`, so they wrap instead of overflowing. |
| Numbers | Never truncated. The column widens, or the table scrolls sideways (P5). |

- **Good:** The header "Total revenue by region and sales channel, Q3 2024 (excluding returns and cancelled orders)" wraps to two lines and ends in "…"; hovering shows the full text.
- **Bad:** "1,234,5…" in a narrow numeric column. *Why:* a truncated number reads as a different number.

**TYPE-07 — Data keeps its own direction.** Data values and column names MUST be set with `dir="auto"`, so right-to-left text displays in the right order. UI copy is English, left to right.
- **Good:** A customer name in a right-to-left script reads correctly in an English table.
- **Bad:** `direction: ltr` forced on every cell. *Why:* right-to-left names and their punctuation display out of order.

**TYPE-08 — No letter spacing, no capitals by style.** Text MUST NOT set `letter-spacing` or `text-transform: uppercase`.
- **Good:** The column header "Order date", as the data names it.
- **Bad:** "ORDER DATE" with added letter spacing. *Why:* capitals remove word shapes, make long headers wider, and change the column name as the user wrote it.

### 3.4 Numbers and data formatting

The UI formats numbers in English (en-US) whatever locale the data came from (D-030). Formatting changes only what is shown: the stored value never changes, and copy gives the raw value (NUM-12). Numbers have no tokens; these rules are the specification.

| Kind of value | Precision | In a table cell | In a key figure or prose |
|---|---|---|---|
| Count | 0 decimals | `12,480` | `12.5K orders` |
| Measure | Per column, by NUM-03 | `1,234.6` | `1,234.6 kg` |
| Currency | The currency's minor unit (ISO 4217): USD 2, EUR 2, JPY 0 | `1,234.50` under "Revenue (USD)" | `$1,234.50`; `$12.4M` |
| Percentage | 1 decimal | `12.3` under "Share (%)" | `12.3%` |
| Relative change | 1 decimal, with sign | `+4.2` under "Change (%)" | `+4.2%` |
| Percentage-point change | 1 decimal, with sign | `+1.2` under "Change (pp)" | `+1.2 pp` |
| Correlation, ratio | 2 decimals | `0.82` | `r = 0.82` |
| p-value | 3 decimals; below 0.001 written `< 0.001` | `0.042` | `p < 0.001` |
| Duration | By NUM-10 | `2.1 s` | `2.1 s` |
| Date and time | By NUM-09 | `2024-03-07` | `Mar 7, 2024` |

**NUM-01 — English separators.** Numbers MUST use "." as the decimal point and "," between thousands for 4 or more integer digits, whatever the source file used.
- **Good:** `1,234,567.89`
- **Bad:** `1.234.567,89`, as written in the source file. *Why:* in an English UI, "1.234" then reads as one point two three four.

**NUM-02 — Identifiers are text.** Years, IDs, codes, postal codes, phone numbers and SKUs MUST be shown as text: no separators, left-aligned, never summed or averaged.
- **Good:** `2024`, `SKU-00042-B`, `00501`.
- **Bad:** `2,024`, and `501` with its leading zeros dropped. *Why:* a code is a name, not a quantity; changing it makes it point at something else.

**NUM-03 — One precision per column, taken from the data.** For a measure column, the number of decimals MUST be the number that shows 3 significant digits of the column's median absolute value, limited to 0–4. Counts, currencies and the other kinds in the table above use their fixed precision. Every value in a column MUST have the same number of decimals.
- **Good:** Median 12.345, so 1 decimal: `12.3`, `4.0`, `118.6`. Median 0.0456, so 4 decimals: `0.0456`.
- **Bad:** `12.345`, `4`, `118.62` in one column. *Why:* mixed decimals break the alignment and suggest the values were measured to different accuracy.

**NUM-04 — Right-align numbers.** Numeric columns and their headers MUST be right-aligned, with tabular figures (TYPE-03). Text columns are aligned to the start.
- **Good:** A "Revenue (USD)" column whose decimal points line up.
- **Bad:** Numbers centered in their cells. *Why:* digits of the same place value no longer line up, so 1,234.5 and 98.7 look the same size.

**NUM-05 — Negatives use the minus sign.** A negative value MUST be shown with "−" (U+2212) directly before the number, and before a currency symbol: `−1,234.5`, `−$1.2M`. Never in parentheses, never by color alone (COLOR-09). Copy gives the ASCII "-".
- **Good:** `−1,234.5`
- **Bad:** `(1,234.5)`, or `1,234.5` in red. *Why:* parentheses read as an aside to anyone who is not an accountant, and red alone is invisible to some readers and means "error" here.

**NUM-06 — Changes carry a sign.** A value that is a change (difference, relative change, percentage points) MUST show "+" when positive and "−" when negative. Zero is `0.0`, with no sign.
- **Good:** `+4.2`, `−0.8`, `0.0`.
- **Bad:** `4.2` and `-0.8`. *Why:* without "+", a rise reads like a level, not a change.

**NUM-07 — Units in the header.** A column header or axis title MUST name the unit once: "Revenue (USD)", "Duration (ms)", "Share (%)", "Revenue (USD M)". Cells and ticks show bare numbers. Key figures and prose carry the unit with the value, with a space before word units ("820 ms", "1.2 pp") and none before "%", K, M, B or after a currency symbol ("12.3%", "$12.4M").
- **Good:** Header "Weight (kg)", cells `12.5`, `8.0`.
- **Bad:** Cells `12.5 kg`, `8 kg` under the header "Weight". *Why:* the repeated unit makes every cell wider and the numbers harder to compare.

**NUM-08 — K, M and B: one notation per table or chart (D-019).**
- Suffixes: K = 10³, M = 10⁶, B = 10⁹. There is no T: values of 1,000B and above are written with separators, `1,250B`.
- **Tables** show full values by default. A table either shows every number in full or scales every column whose largest absolute value is 1,000,000 or more. A scaled column uses the largest suffix that keeps its largest value at 1 or more, names it in the header ("Revenue (USD M)"), and keeps NUM-03 precision.
- **Charts:** an axis whose largest absolute tick is 10,000 or more uses one suffix for every tick, the largest that keeps the largest tick at 1 or more, with the fewest decimals that make every tick label different. Zero is written `0`. Data labels on that chart use the same suffix.
- **Key figures and prose:** values of 10,000 or more use a suffix with 3 significant digits (`$12.4M`, `1.23B`, `45.6K`); smaller values are written in full (`9,876`).
- **Good:** Axis ticks `0`, `0.5M`, `1.0M`, `1.5M`.
- **Bad:** Axis ticks `500K`, `1M`, `1.5M`, or `1,500,000` in one column next to `2M` in another. *Why:* when the suffix or precision changes, readers compare digits instead of magnitudes.

**NUM-09 — Dates and times.** Tables and axes MUST use ISO 8601: `2024-03-07`, `2024-03-07 14:05`, months `2024-03`, quarters `2024 Q1`, ISO weeks `2024-W10`; 24-hour times; seconds only when the data has them; the time zone once, in the header ("Order time (UTC)"). Prose and UI chrome use `Mar 7, 2024` and `Mar 7, 14:05`. Relative times ("5 min ago") are only for UI chrome, with the absolute time on hover.
- **Good:** A date column `2024-03-07`, `2024-03-08`.
- **Bad:** `03/07/2024`. *Why:* read as March 7 in some countries and July 3 in others.

**NUM-10 — Durations.** A finished duration MUST be written: under 0.1 s as `< 0.1 s`; under 10 s with one decimal, `2.1 s`; 10–59 s in whole seconds, `12 s`; from 1 minute as `m:ss`, `1:04`; from 1 hour as `h:mm:ss`, `1:04:09`. A live elapsed timer is always `m:ss` or `h:mm:ss` in tabular figures and updates once per second.
- **Good:** "Done · 2.1 s"; "Running · 0:12".
- **Bad:** "Done · 2134 ms", "Running · 12.000 s". *Why:* milliseconds and spurious decimals make durations hard to compare at a glance.

**NUM-11 — Missing and special values have markers.** In `--color-text-secondary`, aligned like the column's numbers, never shown as 0 or as an empty cell:

| In the data | Shown as | Accessible name |
|---|---|---|
| null, None, NA, NaT, an empty cell; NaN in the uploaded file | `—` (em dash) | "missing" |
| NaN produced by a step's code | `NaN` | "not a number" |
| +infinity, −infinity | `∞`, `−∞` | "infinity", "minus infinity" |
| An empty string in a text column | `(empty)` | "empty text" |

- **Good:** A revenue column `1,234.5`, `—`, `987.0`.
- **Bad:** The same column `1,234.5`, ` `, `987.0`, or with `0` in place of the missing value. *Why:* a blank looks like a rendering failure, and 0 is a value the data does not contain.

**NUM-12 — Rounding never loses the value.** Displayed values MUST be rounded half away from zero (`Intl.NumberFormat`'s default). The exact value MUST appear in the tooltip and be what copy puts on the clipboard: unformatted, ASCII minus, no separators.
- **Good:** Cell `12.3`, tooltip `12.3456`, copy `12.3456`.
- **Bad:** Copy gives `12.3`. *Why:* pasting into another tool silently loses precision.

### 3.5 Spacing and sizes

One density (D-021). Spacing uses a 4 px base (D-031).

| Token | Value | Role |
|---|---|---|
| `--space-1` | `0.25rem` | 4 px: between an icon and its label; between lines of stacked metadata. |
| `--space-2` | `0.5rem` | 8 px: between related controls (a button group); between items in a list. |
| `--space-3` | `0.75rem` | 12 px: horizontal padding inside controls and table cells. |
| `--space-4` | `1rem` | 16 px: padding inside panels, cards, notices and dialogs. |
| `--space-5` | `1.5rem` | 24 px: between sections within a region, such as the outputs of one step. |
| `--space-6` | `2rem` | 32 px: padding of a region at widths of 1280 px and more; between major blocks. |
| `--space-7` | `3rem` | 48 px: top and bottom space on S1 and above report sections. |
| `--size-icon` | `1rem` | 16 px: status icons and icons next to body text. |
| `--size-control` | `2rem` | 32 px: minimum height of single-line controls: buttons, inputs, selects. |
| `--size-target-min` | `24px` | Minimum pointer target in both directions (WCAG 2.5.8), in px so it holds at any root size. |
| `--size-measure-prose` | `72ch` | Maximum line length of prose (TYPE-05). |

Row heights, region widths and the padding of each component: **TODO (stage 3)**.

**SPACE-01 — Only scale steps.** Margins, padding and gaps MUST use `--space-*` tokens.
- **Good:** `gap: var(--space-2);`
- **Bad:** `padding: 10px;` *Why:* 10 px is not on the scale, so neighboring components end up 2 px out of line.

**SPACE-02 — Closer means related.** The space inside a group MUST be at least one scale step smaller than the space around it.
- **Good:** A step title and its duration `--space-1` apart, steps `--space-2` apart, sections `--space-5` apart.
- **Bad:** `--space-4` between everything. *Why:* when every gap is equal, the grouping disappears and the reader has to work it out from the text.

**SPACE-03 — Targets are at least 24 × 24 px.** Anything clickable MUST have a hit area of at least `--size-target-min` in both directions, even when its icon is `--size-icon`.
- **Good:** A 16 px close icon inside a 24 × 24 px button.
- **Bad:** A 16 × 16 px close icon as the whole target. *Why:* it fails WCAG 2.5.8 and is easy to miss with a trackpad.

**SPACE-04 — One density.** Components MUST NOT define compact or comfortable variants.
- **Good:** Every table uses the same row height (stage 3).
- **Bad:** A "compact" result table with its own smaller padding. *Why:* two densities double the states to design and test (D-021).

### 3.6 Radius and borders

| Token | Value | Role |
|---|---|---|
| `--radius-inline` | `4px` | Inline code, tags, small badges. |
| `--radius-control` | `6px` | Buttons, inputs, selects, menu items. |
| `--radius-container` | `8px` | Cards, code cells, chart cards, the outer edge of tables, notices, menus, popovers, toasts, dialogs. |
| `--radius-round` | `9999px` | Circles and pills: status dots, switches, the ends of progress bars. |
| `--border-width-default` | `1px` | Every border and divider. |
| `--border-width-indicator` | `3px` | The selection bar (COLOR-07) and the leading edge of notices. |
| `--outline-width-focus` | `2px` | Focus outline width (COLOR-06). |
| `--outline-offset-focus` | `2px` | Gap between an element and its focus outline. |

**RADIUS-01 — Radius by role.** Corners MUST use the radius of their role. Tables and code inside a container have no inner radius.
- **Good:** A chart card with `--radius-container` and a square-cornered plot inside.
- **Bad:** 16 px corners on cards "to look friendly". *Why:* not a token, and large corners waste space in dense data views.

**RADIUS-02 — Focus is an outline, not a border.** Focus MUST be drawn with `outline`, so it adds nothing to the layout. Borders MUST be `--border-width-default`, except the indicator bars.
- **Good:** A focused input keeps its 1 px border and gains a 2 px outline outside it.
- **Bad:** A focused input's border grows from 1 px to 2 px. *Why:* the content inside shifts by 1 px on every focus change (P4).

### 3.7 Elevation

| Level | Surfaces | Treatment |
|---|---|---|
| 0, flat | Base, subtle and code surfaces; panels, cards, tables, code cells | No shadow. Separated by `--color-border-subtle`. |
| 1, overlay | Menus, popovers, tooltips, toasts | `--color-surface-raised`, `--shadow-overlay`, 1 px `--color-border-subtle` outline. |
| 2, dialog | Dialogs | `--color-surface-raised`, `--shadow-dialog`, 1 px outline, `--color-scrim` behind. |

| Token | Light | Dark | Role |
|---|---|---|---|
| `--shadow-overlay` | `0 4px 12px rgba(17, 20, 24, 0.12), 0 1px 3px rgba(17, 20, 24, 0.08)` | `0 4px 12px rgba(0, 0, 0, 0.5), 0 1px 3px rgba(0, 0, 0, 0.4)` | Shadow of level-1 overlays. |
| `--shadow-dialog` | `0 16px 40px rgba(17, 20, 24, 0.18), 0 2px 6px rgba(17, 20, 24, 0.1)` | `0 16px 40px rgba(0, 0, 0, 0.6), 0 2px 6px rgba(0, 0, 0, 0.45)` | Shadow of dialogs. |

| Token | Value | Role |
|---|---|---|
| `--z-sticky` | `10` | Sticky table headers and sticky region headers. |
| `--z-dialog` | `100` | Dialogs and their scrim. |
| `--z-overlay` | `200` | Menus, popovers and tooltips, also when opened inside a dialog. |
| `--z-toast` | `300` | Toasts and the `needs-input` notification, above everything. |

**ELEV-01 — Only overlays float.** Shadows MUST be used only on level 1 and level 2 surfaces.
- **Good:** Chart cards are flat, outlined in `--color-border-subtle`.
- **Bad:** A shadow on every chart card. *Why:* everything seems to float, so the menus and dialogs that really sit on top lose their signal (P1).

**ELEV-02 — Raised surfaces have an outline.** Every level 1 and level 2 surface MUST have a 1 px `--color-border-subtle` border.
- **Good:** A menu in the dark theme with a 1 px outline and `--shadow-overlay`.
- **Bad:** The same menu with a shadow only. *Why:* shadows barely show on dark backgrounds, so the menu's edge disappears.

**ELEV-03 — Stack with the z tokens.** `z-index` MUST come from `--z-*`.
- **Good:** A menu inside the export dialog uses `--z-overlay` and appears above it.
- **Bad:** `z-index: 9999`. *Why:* the next component needs 10000, and the order stops meaning anything.

### 3.8 Motion

Motion has three jobs only: showing a state change, keeping spatial continuity, and showing progress (P4, D-032).

| Token | Value | Reduced motion | Role |
|---|---|---|---|
| `--motion-duration-feedback` | `100ms` | `0ms` | Hover and pressed color changes. |
| `--motion-duration-state` | `200ms` | `0ms` | A state change of an icon, label or color; a progress bar moving to a new value. |
| `--motion-duration-expand` | `200ms` | `0ms` | Expanding and collapsing a section the user opened (code, logs, details). |
| `--motion-duration-enter` | `200ms` | `0ms` | A menu, popover, toast or dialog appearing. |
| `--motion-duration-exit` | `150ms` | `0ms` | The same leaving; exits are shorter than entrances. |
| `--motion-duration-progress-loop` | `2000ms` | `0ms` | One cycle of the indeterminate progress bar. `0ms` means no loop: show the static substitute (MOTION-04). |
| `--motion-easing-standard` | `cubic-bezier(0.2, 0, 0, 1)` | `cubic-bezier(0.2, 0, 0, 1)` | State changes, progress values, expand and collapse. |
| `--motion-easing-enter` | `cubic-bezier(0, 0, 0, 1)` | `cubic-bezier(0, 0, 0, 1)` | Entrances: start fast, settle slowly. |
| `--motion-easing-exit` | `cubic-bezier(0.3, 0, 1, 1)` | `cubic-bezier(0.3, 0, 1, 1)` | Exits: start slowly, leave fast. |
| `--motion-easing-linear` | `linear` | `linear` | The indeterminate progress loop. |

What may animate:

| Change | Properties | Duration | Easing |
|---|---|---|---|
| Hover, pressed | `background-color`, `color`, `border-color` | feedback | standard |
| Step or session state change | `color`; `opacity` crossfade of icon and label | state | standard |
| Progress value | `transform: scaleX()` of the bar fill | state | standard |
| Expand, collapse (user action only) | `grid-template-rows` from `0fr` to `1fr`, `opacity` | expand | standard |
| Overlay appears | `opacity`; `transform: translateY()` over `--space-1` | enter | enter |
| Overlay leaves | `opacity` | exit | exit |
| Indeterminate progress | `transform: translateX()` of a bar segment, looping | progress-loop | linear |
| Never | Results arriving, numbers counting, charts drawing in, sorting rows, scrolling, the color of data marks | — | — |

**MOTION-01 — Motion values come from tokens.** Every transition and animation MUST take its duration and easing from motion tokens.
- **Good:** `transition: color var(--motion-duration-state) var(--motion-easing-standard);`
- **Bad:** `transition: all 0.3s ease;` *Why:* reduced motion cannot reach it, and `all` animates layout properties too.

**MOTION-02 — Results appear; they do not perform.** Arriving results MUST appear at once in the space reserved for them: no fade-in, no numbers counting up, no bars growing, no charts drawing in. The app MUST NOT scroll with animation.
- **Good:** A finished step's table appears complete in its reserved space.
- **Bad:** Bars grow from 0 over one second. *Why:* readers wait for the numbers to settle, and a count-up shows values that were never true (P5).

**MOTION-03 — Reduced motion removes movement.** Under `prefers-reduced-motion: reduce`, every duration token is `0ms` (`tokens.css` does this), loops do not start, and the 3D character shows its still pose. Components MUST read durations from tokens so this needs no extra code; looping animations MUST check the media query and show their static substitute.
- **Good:** With reduced motion on, a dialog appears at once and the running step shows a still bar.
- **Bad:** A component with its own `animation: spin 1s infinite` that ignores the setting. *Why:* the user asked their system for no motion, and this keeps moving.

**MOTION-04 — Progress is shown in words first.** A running step MUST show its elapsed time (NUM-10) and MAY show an indeterminate bar inside its own row that loops every `--motion-duration-progress-loop`. The bar's static substitute is a full-width bar in `--color-step-running` that does not move. The session MUST show determinate progress ("Running step 3 of 7" and a bar filled 3/7). Full-screen or overlay spinners MUST NOT be used.
- **Good:** "Running · 0:12" with a looping bar inside the row; the rest of the screen still.
- **Bad:** A spinner over step detail while step 4 runs. *Why:* it hides the finished results of steps 1–3, which the user could be reading (P4).

Bar height and position in the step row: **TODO (stage 3, §4.3)**.

**MOTION-05 — Loops can be paused, and stop when unseen.** Every looping animation (the progress bar, the character's idle loop) MUST stop when the user turns motion off with the app's pause control, and MUST stop while the tab is hidden (`document.visibilityState === "hidden"`).
- **Good:** The user presses pause; the progress bar becomes its static substitute and the character holds its still pose.
- **Bad:** A loop that runs for an hour in a background tab. *Why:* motion over 5 s needs a pause (WCAG 2.2.2), and hidden loops waste battery during long sessions.

The pause control's look and place, and whether the live elapsed timer also needs one under WCAG 2.2.2: **TODO (stage 3, §4.0)**.

#### 3.8.1 The 3D agent character

The first version has a 3D agent character (D-020). It has no name yet, and its personality is calm: it never hurries, celebrates or shows alarm. Its limits are recorded in D-033.

| Token | Value | Reduced motion | Role |
|---|---|---|---|
| `--size-character` | `64px` | `64px` | Width and height of the character's box in the agent status region. |
| `--motion-duration-character-blend` | `400ms` | `0ms` | Blend from one clip to the next when the session state changes. |
| `--motion-duration-character-idle` | `6000ms` | `0ms` | Shortest allowed cycle of an idle loop. |
| `--motion-character-fps-max` | `30` | `0` | Highest render rate; `0` means render the still pose once and stop. |

Limits:

| Limit | Value |
|---|---|
| Place | The agent status region only (§1.4). Never over, or animated toward, step detail, tables, charts or the report. |
| Size | A box of `--size-character` × `--size-character`. The model stays inside the box in every frame. |
| Clips | Exactly one clip per session state (§1.6.1), listed below. |
| Idle loops | Only in `reading-file`, `planning` and `working`. A cycle lasts at least `--motion-duration-character-idle`. Movement stays within ±4% of the box (±2.5 px) and ±5° of rotation. No squash, stretch, bounce or jump. |
| One-shot clips | 1.5 s at most, then the state's still pose. |
| Blends | `--motion-duration-character-blend` with `--motion-easing-standard`. A new state interrupts the current clip. |
| Frame rate | At most `--motion-character-fps-max`. Rendering stops while paused, while the tab is hidden and under reduced motion. |
| Pause | The pause control (MOTION-05) holds the still pose of the current state. |
| Static fallback | One still image per session state (8 images), shown under reduced motion, while paused, while the model loads, and where WebGL is not available. |
| Text | The session label (§1.6.1) is always visible next to the character. The character is decorative: `aria-hidden="true"`. |
| Sound and flashing | No sound. No change in brightness more than 3 times per second (WCAG 2.3.1). |

| Session state | Clip | Kind |
|---|---|---|
| `empty` | Rest pose, facing forward. | Still |
| `reading-file` | Looks down at a page, slowly turning it. | Idle loop |
| `ready` | Turns slightly toward the question input, then rests. | One-shot, then still |
| `planning` | Slow thinking tilt of the head. | Idle loop |
| `working` | Steady work motion, such as typing. | Idle loop |
| `needs-input` | Turns toward the user and raises one hand once. | One-shot, then still |
| `complete` | One small nod, then rest. | One-shot, then still |
| `stopped` | Lowers its hands and returns to rest. | One-shot, then still |

The character's form and art direction, its place inside the agent status region, its behavior below 1024 CSS px, and what S1 shows for `empty` and `reading-file` (S1 has no agent status region, §1.4): **TODO (stage 3, §4.10)**.

**MOTION-06 — The character mirrors the session state, and nothing else.** It MUST play the clip of the current session state and MUST NOT react to the pointer, to single steps or to anything else.
- **Good:** The session moves to `needs-input`: the character raises a hand once and holds still next to "Step 5 needs your input".
- **Bad:** The character waves again every few seconds until the user acts. *Why:* repeated motion pulls attention away from the work, which is not calm, and the label already carries the message.

**MOTION-07 — The character stays in its box.** The character MUST stay inside its `--size-character` box in the agent status region.
- **Good:** In `working`, the character types in place inside its box.
- **Bad:** The character walks across the step list to point at the failed step. *Why:* it covers data (P1) and moves where the user is reading (P4).

**MOTION-08 — Still whenever it cannot or should not move.** The character MUST show its state's still image under reduced motion, while paused, while hidden, while loading and without WebGL.
- **Good:** On a computer without WebGL, the `working` still image appears beside "Running step 3 of 7".
- **Bad:** An empty box or a loading spinner where the character would be. *Why:* the region looks broken, and a spinner adds motion the user did not ask for.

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
| 4.2 | Question input | Multi-line input; IME composition in any language (Enter while composing does not send); states while a file is being read or a run is active; suggested questions. |
| 4.3 | Analysis step list | All step states; selected step; "Step n of m"; keyboard navigation (F4); showing which steps will rerun before an edit runs (F3). |
| 4.4 | Code cell | Read-only and editable; syntax colors; line numbers; outputs; switching between attempts; diff of a fix; copy. |
| 4.5 | Result table | Number formats and alignment (§3.4); sticky header; column types; missing values; large tables (row count, virtual scrolling); sort; copy. |
| 4.6 | Chart card | Title and unit; chart drawn in the browser from the agent's data and chart type (D-017); legend or direct labels; marker shapes and line dashes; source step; data-table alternative for screen readers; image export; color plus a second encoding. |
| 4.7 | Error and auto-fix display | `fixing` (attempt n of N); `fixed` (summary and diff); `error` (plain-language message, raw traceback collapsed, next actions). |
| 4.8 | Report export | Formats; what is included; progress; done; warning for steps that are not `done` or `fixed`. |
| 4.9 | Notifications | Levels (info, success, warning, error; `needs-input` uses warning, §3.2.5); inline, toast or persistent; tab title and badge while the user is away; live regions; no focus stealing. |
| 4.10 | Agent presence | Session state in words, always; the 3D agent character that mirrors it (limits in §3.8.1); its form and art direction; its place in the region, on S1 and below 1024 CSS px; the pause control; the eight still images. |

---

## 5. Preview page

> **TODO (stage 4).**

`preview.html`, using `tokens.css`: one self-contained page, with system fonts and no external files, that renders every token (color swatches with their contrast ratios, the type scale with long labels, full-size numbers and samples in several scripts, spacing, radius, elevation, motion) and every component in every state, in the light and the dark theme. Reviewers use it to check this document against something they can see.

---

## 6. Verification

> **TODO (stage 5).**

How the document and the preview are checked against each other. Since stage 2, `scripts/check_tokens.py` recomputes the contrast ratios and color-vision results and compares `tokens.css` with §3; stage 5 adds checks that every state listed in §4 is present in the preview. Findings and fixes are recorded in DECISIONS.md.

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
| Agent presence | How the agent's state is shown: always as text, and by the 3D agent character (§3.8.1). |
| Agent character | The calm, as yet unnamed 3D character in the agent status region that mirrors the session state (D-020). |
| Tone | A family of status colors (neutral, info, success, fixed, warning, danger) that state and notice tokens point to (§3.2.5). |
| Token | A named design value with a role (§3). |
| Role | Where, and for what, a token is used. |

## Appendix B — Screen checklist

Go through this before delivering any screen. Items that point at a TODO section apply once that section is written.

- [ ] Only tokens; no raw values (U2). Only role, state and notice tokens, never `--color-tone-*` (TOKEN-01). Every `DESIGN-GAP` is listed in your reply (U3).
- [ ] Every state in each component's §4 entry is built (U5), each with icon, label and color (P3).
- [ ] The light and the dark theme both work, including agent-generated charts (U6).
- [ ] Contrast: text ≥ 4.5:1 at every size; control boundaries, icons and focus indicators ≥ 3:1 (§3.2.8). Text inside data marks uses the step's label token (COLOR-16).
- [ ] Status colors only for states and notices; never for negative numbers or series (COLOR-09).
- [ ] Charts: at most seven named series plus "Other", in fixed order; a second cue besides color; legend and labels in text colors (COLOR-11 to COLOR-13).
- [ ] Every action works with the keyboard; focus is always visible and never moves without a user action (P4).
- [ ] Anything that moves for more than 5 s can be paused; `prefers-reduced-motion` is respected; nothing flashes more than 3 times per second (P4, MOTION-03, MOTION-05). Durations and easing come from motion tokens (MOTION-01).
- [ ] Numbers: tabular figures, right-aligned, unit in the header, one precision per column, U+2212 minus, one K/M/B notation per table or chart, missing-value markers (P5, NUM-01 to NUM-12).
- [ ] Every output shows the step it came from (P2).
- [ ] Tested with long labels and column names, full-size and negative numbers, codes, units, and data in more than one script (U7).
- [ ] Works at 200% zoom and at 320 CSS px wide (§1.3).
- [ ] If you changed a token: DESIGN.md §3 changed first, and `python3 -I scripts/check_tokens.py` exits 0.
- [ ] Your reply names the rule IDs you followed and any you could not (U9).

## Appendix C — Open questions

| ID | Question | Affects | Needed by | Status |
|---|---|---|---|---|
| Q1 | Is there a brand color or logo to respect, or is the accent free to choose? | §3.2.4 | Stage 2 | Answered 2026-12-17: no brand color or logo; the accent was chosen in stage 2. D-016, D-024 |
| Q2 | How many auto-fix attempts per step before `error` (the N in "attempt 2 of N")? | §1.6.2, §4.3, §4.7 | Stage 3 | Open |
| Q3 | Does the user approve the plan before the run starts, or does it start at once? | F1, §4.2, §4.3 | Stage 3 | Open |
| Q4 | Where are charts drawn: in the browser from data, or as images by the agent's Python code? If by Python, chart tokens must also be readable from Python (a JSON copy). | §3.2.6, D-004 | Stage 2 | Answered 2026-12-17: in the browser, from data and a chart type, with the active theme's tokens; no JSON copy. D-017 |
| Q5 | File limits: maximum size, rows, columns and sheets? | §4.1, §4.5 | Stage 3 | Open |
| Q6 | Large numbers: which notation, and in which UI languages? | §1.3, §3.4 | Stage 2 | Answered 2026-12-17: the UI is English only; K, M and B, one notation per table or chart. D-018, D-019 |
| Q7 | Report export format: HTML, PDF or both? | §4.8 | Stage 3 | Open |
| Q8 | Is a 3D character in the first version? If so, does it have a name or a personality? | §3.8, §4.10 | Stage 2 (motion), stage 3 | Answered 2026-12-17: yes; calm, no name yet, only in the agent status region, mirrors the session states. D-020 |
| Q9 | One density, or a compact and a comfortable mode? | §3.5 | Stage 2 | Answered 2026-12-17: one density. D-021 |
| Q10 | Is the exported report read on phones (assumption A2)? | §4.8 | Stage 3 | Open |
