# DESIGN.md — Data analysis agent design system

Version 1.0 · Stage 5 of 5 (review) · Last updated 2026-12-18

This is the design system for a web app in which an AI agent analyses a user's CSV or Excel file. It is written for two readers: people who design and review the product, and AI tools that build its screens. An AI tool should be able to build a screen from this document alone.

Every section is complete. A section marked **TODO** in a later version is undefined until it is written: do not fill it in (rule U4).

## Document status

| Section | Status | Written in |
|---|---|---|
| 0. How to use this document | Complete | Stage 1 |
| 1. Product context | Complete. Stage 5 made §1.3 and the step transitions exact (D-070, D-071) | Stages 1, 5 |
| 2. Principles | Complete. Stage 5 aligned P3 and P5 with §4.0.1 and NUM-04 (D-070) | Stages 1, 5 |
| 3. Foundations (tokens) | Complete. Stage 3 added the tokens components need (D-045); stage 4 changed `--dash-series-other` and COLOR-06 (D-058, D-060); stage 5 narrowed TYPE-07, darkened the light default border and made the number rules exact (D-066, D-069, D-070) | Stages 2–5 |
| 4. Components | Complete. Stage 4 redrew `icon-info` and changed three §4.6 rows and the focus row of §4.0.1 (D-057, D-059, D-060, D-062); stage 5 gave the §4.0 Component IDs table its States and Variants columns, added the text-only rule to §4.10, and made every component agree with its samples (D-065, D-067, D-072, D-073) | Stages 3–5 |
| 5. Preview page | Complete. Stage 5 added the §5.2 lists of numbers and page properties that the checks read (D-068), closed Q16 and Q17 in §5.6 (D-064, D-065), and described the page's groups, live parts and missing chart cases (D-073) | Stages 4–5 |
| 6. Verification | Complete | Stage 5 |
| A. Glossary | Complete | Stage 1 |
| B. Screen checklist | Complete | Stages 1–5 |
| C. Open questions | Complete: every question is answered; Q14 and Q15 name who owns what is left | Stages 1–5 |

The decisions behind this document, with dates and reasons, are in [DECISIONS.md](DECISIONS.md).

---

## 0. How to use this document

### 0.1 Rule format

- **IDs.** Every rule has an ID so that people and tools can point at it. Prefixes: `U` usage (this section), `P` principles (§2), `TOKEN`, `COLOR`, `TYPE`, `NUM`, `SPACE`, `RADIUS`, `ELEV`, `MOTION`, `TIME` (§3), `STATUS`, `ICON`, `LAYOUT`, `CONTROL` (§4.0), `UPLOAD`, `ASK`, `STEP`, `CODE`, `TABLE`, `CHART`, `FIX`, `EXPORT`, `NOTIFY`, `AGENT` (§4.1–§4.10). IDs are never reused.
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
- **Good:** If §4.6 (chart card) were marked TODO: "I built the result table only. Charts are blocked on §4.6."
- **Bad:** Styling a chart card with a charting library's default theme. *Why:* the invented style becomes a decision nobody made.

**U5 — Use the canonical states.** State names MUST come from §1.6. A component MUST implement every state its §4 entry lists, not only the default one.
- **Good:** A step row that renders all eight step states of §1.6.2.
- **Bad:** A step row with only "loading" and "success". *Why:* those names do not exist here, and `fixed`, `stale` and `cancelled` are missing.

**U6 — Build both themes.** Every screen MUST work in the light and the dark theme, including content the agent generates, such as tables and charts.
- **Good:** Charts are drawn in the browser from the agent's data and take background, text and series colors from the active theme's tokens (§3.2.6).
- **Bad:** A chart drawn with a fixed white background and black axis text. *Why:* a bright block in a dark screen, and when the theme changes nothing in it follows.

**U7 — Test with real content.** Test with long labels, long column names, full-size and negative numbers, codes and units, and data in more than one script.
- **Good:** Test strings such as the header `Total revenue (USD) by region and sales channel, Q3 2024 (excluding returns and cancelled orders)`, the column name `customer_segment_final_v2_after_dedup`, the values `-1,234,567,890.12` and `0.000123`, the code `SKU-00042-B`, the unit header `Revenue (USD M)`, and a few right-to-left and emoji values in a text column.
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
| Viewport | Designed for 1280–1920 CSS px wide. Two breakpoints in `em`, 1024 and 1280 CSS px at the default font size; below the first, the workspace is one column. It MUST still work at 320 CSS px (WCAG 1.4.10 Reflow); tables, code and charts scroll inside their own containers there. *(D-040, which replaces assumption A1)* | Layout and breakpoints in §4.0.3. |
| Session length | 15 minutes to several hours. One step runs from under a second to several minutes. | State readable at a glance when the user comes back to the tab (P3, P4). |
| Themes | Light and dark, both complete. The default follows the OS (`prefers-color-scheme`); the user can override it. | Every color token has two values (§3.2). |
| UI language | English only (D-018). | Copy is English; still no fixed-width text containers, since labels come from the user's data. |
| Data language | Any script, including right-to-left scripts and emoji, in column names and values; codes and units are often Latin. Code is Python with English keywords; column names inside strings can be in any script. Text is typed in through an input method editor (IME) in many languages. | Font stacks fall back per character (§3.3); data keeps its own direction (TYPE-07); inputs respect IME composition (§4.2). |
| Files | CSV (UTF-8, or a legacy regional encoding, which many older systems export) and Excel `.xlsx` with one or more sheets. Limits: 100 MB per file, 20 sheets, and 1,000,000 rows and 500 columns per sheet (D-037). | Upload shows the detected encoding and sheet and lets the user change them (§4.1). |
| Assistive tech | Screen readers (VoiceOver, NVDA) and browser zoom to 200%. The product follows the OS reduced-motion setting. Increased-contrast and forced-colors modes are not designed for in the first version (Q18). | Every §1.6 state has a text name for screen readers; motion limits in P4 and MOTION-03. |
| Report output | One self-contained HTML file, readable on screens from 360 CSS px wide and in grayscale print; PDF comes from the browser's print dialog. *(D-038, D-039)* | Charts and tables do not rely on color (P3); a print stylesheet (§4.8). |

### 1.4 Screens and regions

| ID | Screen | Purpose | Regions |
|---|---|---|---|
| S1 | Start | Begin a session: upload a file, ask the first question, or reopen a recent session. | App bar · agent status · upload area · question input · recent sessions |
| S2 | Analysis workspace | Where most time is spent: watch the plan run, inspect and edit steps, read results. | App bar · conversation · plan (step list) · step detail · agent status |
| S3 | Report | Read and adjust the assembled report before export. | App bar · report outline · report body |
| S4 | Export | Choose and produce the notebook (`.ipynb`) and the report (`.html`). A dialog over S2 or S3. | Dialog |

Regions:

- **App bar:** session name, file name, run controls (run, stop), Theme menu, export (§4.0.3).
- **Conversation:** the user's questions and the agent's messages (plan summary, questions to the user, final answer).
- **Plan (step list):** the steps in order, each with number, title, state and duration. Selecting a step opens it in step detail.
- **Step detail:** for the selected step: explanation, code cell, outputs (tables, charts, text) and the record of attempts and fixes.
- **Agent status:** the session state in words, and the 3D agent character that mirrors it (P4, §3.8.1, §4.10). On S1 and S2 (D-041).

Region sizes and breakpoints: §4.0.3.

### 1.5 Main flows

**F1 — First analysis**
1. The user drops or selects a file on S1.
2. The app reads it and shows a file summary: rows, columns, detected column types, encoding, and the sheet for Excel files.
3. The user asks a question. The session moves to `planning`.
4. The plan appears in the step list; every step is `pending`. The run starts at once; there is no approval step (D-036). The user can stop the run or edit any step at any time (F3).
5. Steps run in order. Each goes `running` → `done`, or into F2.
6. Each step's outputs appear in step detail when it finishes. The conversation gets a final answer that names the steps it is based on.
7. The session moves to `complete`.

**F2 — Auto-fix**
1. A step's code fails.
2. The step moves to `fixing`: the agent reads the error, changes the code and runs it again ("attempt 2 of 3"; a step gets at most three attempts, D-035).
3. If an attempt succeeds, the step moves to `fixed`. Step detail keeps the failed attempt, the error, the code change as a diff and the reason for it.
4. If the agent stops trying, the step moves to `error` and the session to `needs-input`. One notification, which stays until handled, says which step needs the user and what they can do.

**F3 — Edit a middle step**
1. The user opens step *k* and edits its instruction or its code, at any time, also during a run. If step *k* has not run yet, the edit takes effect when the run reaches it and nothing else reruns (D-047); the rest of this flow does not apply.
2. Before anything runs, the UI says what will rerun: step *k* and steps *k*+1 to *n*. Steps 1 to *k*−1 keep their results.
3. The user confirms. A run in progress stops (D-047).
4. Step *k* moves to `pending`. Every later step that has a result moves to `stale`: its old result stays visible, marked outdated. Later steps in `running`, `fixing`, `error` or `cancelled` move to `pending`.
5. Step *k* runs, then the later steps run in order and replace their results.

**F4 — Step-through review**
The user moves through the steps in order with previous and next (buttons and keyboard). Each step shows its explanation, code and outputs. The position, for example "Step 3 of 7", is always visible.

**F5 — Export**
The user opens export from S2 or S3, picks the notebook (`.ipynb`), the report (one self-contained `.html` file, D-038), or both, and downloads the files. A PDF comes from printing the report. If any step is not `done` or `fixed`, the dialog lists those steps before the user exports (§4.8).

### 1.6 States

These names are the only state names in this system. Tokens (§3.2) and components (§4) use them exactly as written. Every state needs a visual and a text label (P3); the visuals are defined in §3 and §4. Session, step and interaction states are separate lists, and no name appears in more than one of them.

#### 1.6.1 Session states

Shown in the agent status region and the app bar.

| State | Meaning | Label |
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
| `running`, `fixing` | `pending` | The user edits this step or an earlier one: the run stops, then the edited step and the steps after it rerun (F3, D-047). |
| `done`, `fixed` | `stale` | An earlier step is edited (F3). |
| `error`, `cancelled` | `pending` | An earlier step is edited (F3). |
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
| `pressed` | Being activated; a toggle button that is on (`aria-pressed="true"`) stays pressed, with the selection look of COLOR-07. | — |
| `selected` | The current choice, such as the open step. | Shown by more than color: the selection background, the indicator bar on the leading edge, and `aria-selected` or `aria-current` (COLOR-07). |
| `disabled` | Cannot be used now. | The reason MUST be shown as text: helper text, or a tooltip on a control that stays focusable. |
| `read-only` | Visible but not editable in place, such as a step's code in the code cell until the user presses Edit (§4.4). | Looks different from `disabled`; text keeps full contrast. |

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
- Loud states. A state is an icon and its label (§4.0.1), not a full-row background color.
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
- Numbers that are compared (table columns, axes, key figures) use tabular (fixed-width) figures and are right-aligned (NUM-04).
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

Sizes in px are CSS px at the browser's default root font size of 16 px. Type, spacing, control, layout and component sizes are in `rem`, so they grow when a user raises their default font size; the prose measure is in `ch` and the breakpoints in `em`. These are in px and do not grow: border and outline widths, radii, shadows, the minimum target size, the chart line, marker and gap sizes, the character's box, and the dash lists.

Values that depend on a component were added in stage 3 with that component (D-045): layout and component sizes (§3.5), chart dashes (§3.2.6) and times (§3.9).

### 3.1 Token structure

**Layers.** There are three layers, and no raw palette: there is no `--blue-500`. Every value sits on a token that has a role (D-022).

| Layer | Examples | Who may reference it |
|---|---|---|
| Role tokens | `--color-surface-base`, `--space-4`, `--motion-duration-state` | Product code and components |
| State and notice tokens | `--color-step-fixed`, `--color-session-needs-input`, `--color-notice-warning-bg` | Product code and components. Each one is an alias of a tone token. |
| Tone tokens | `--color-tone-success-fg` | Only other tokens, inside `tokens.css` (TOKEN-01) |

A value that a component needs is a role token like the others, with its own role and value in this section (D-045). Components take their colors from the role, state and notice tokens; there are no component color tokens.

**Naming.** `--{category}-{group}-{role}[-{variant}]`, lowercase, words joined by hyphens. Categories: `color`, `font`, `type`, `space`, `size`, `radius`, `border-width`, `outline`, `shadow`, `z`, `motion`, `breakpoint`, `dash`, `time`. Examples: `--color-text-secondary`, `--type-body-size`, `--motion-duration-enter`.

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
| `--color-text-secondary` | `#57606A` | `#A3ABB5` | Metadata, captions, chart tick labels (axis titles and legend text are primary, §4.6), placeholders, units, missing-value markers (NUM-11). Also the neutral state color, through `--color-tone-neutral-fg`. |
| `--color-text-disabled` | `#9BA2AA` | `#5F6670` | Labels of disabled controls only. Exempt from contrast requirements (WCAG 1.4.3); never used for readable text. |
| `--color-text-on-accent` | `#FFFFFF` | `#121519` | Text and icons on an accent fill: the primary button, checked checkboxes. |

Icons have no tokens of their own. An icon takes `currentColor`, the color of the text it labels; a state icon takes its state token (§3.2.5).

**COLOR-02 — Text uses text tokens; icons follow their text.** Text MUST use `--color-text-primary` or `--color-text-secondary`, or a state, notice, accent or code token where those sections say so. Icons MUST use `currentColor`.
- **Good:** The caption "Updated 2 min ago" in `--color-text-secondary`, with a clock icon in `currentColor`.
- **Bad:** Placeholder text in `--color-text-disabled`. *Why:* a placeholder is text the user needs to read; the disabled color reaches only 2.40:1 on `--color-surface-subtle`.

#### 3.2.3 Borders

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-border-subtle` | `#E2E5E9` | `#2B3038` | Dividers between regions and rows, table cell lines, chart gridlines, outlines of cards and raised surfaces, progress-bar tracks. Decorative: no contrast requirement. |
| `--color-border-default` | `#808892` | `#727A85` | Boundaries that identify a control: inputs, checkboxes, secondary buttons. Chart axis lines. At least 3:1. |

**COLOR-03 — A border that identifies a control uses the default border.** Inputs, checkboxes, secondary buttons and chart axis lines MUST use `--color-border-default`. Dividers, table lines, gridlines and card outlines MUST use `--color-border-subtle`.
- **Good:** A text input outlined in `--color-border-default` on `--color-surface-base`.
- **Bad:** A text input outlined in `--color-border-subtle`. *Why:* 1.26:1 against white; people with low vision cannot find the field (WCAG 1.4.11).

#### 3.2.4 Interaction

The accent is indigo (D-024). No status color is indigo, so the accent always means "you can act here".

| Token | Light | Dark | Role |
|---|---|---|---|
| `--color-accent-fill` | `#4A44D4` | `#8F90FA` | Background of the primary button and of checked checkboxes. The upload area's border in `drag-over` (§4.1). |
| `--color-accent-fill-hover` | `#3E38BA` | `#A3A4FF` | The same controls on hover. |
| `--color-accent-fill-pressed` | `#342FA0` | `#B4B5FF` | The same controls while pressed. |
| `--color-accent-text` | `#4640CC` | `#A7A9FF` | Links (always underlined), text buttons, icons of accent actions. |
| `--color-selection-bg` | `#EDEDFC` | `#262850` | Background of the selected item: the open step, a selected table row, the current tab. |
| `--color-selection-indicator` | `#4A44D4` | `#8F90FA` | The bar of `--border-width-indicator` beside the selected item. |
| `--color-focus-ring` | `#4A44D4` | `#A7A9FF` | The keyboard focus outline. |

**COLOR-04 — The accent marks what you can act on.** Accent tokens MUST be used only for the primary action, checked controls, selection, focus, links and the upload area's drag-over border (§4.1). A region (§1.4) MUST NOT contain more than one accent-filled button.
- **Good:** The export dialog has one filled "Export" button and an outlined "Cancel" button.
- **Bad:** Accent-colored section headings in the report. *Why:* the accent then appears on things that do nothing, and the real actions stop standing out (P1).

**COLOR-05 — Links are underlined.** Links MUST be underlined in every state, in `--color-accent-text`.
- **Good:** "See step 3", underlined, inside an explanation.
- **Bad:** A link shown by color alone that underlines only on hover. *Why:* color alone separates it from the text around it (WCAG 1.4.1), and keyboard users never see the hover.

**COLOR-06 — Focus is always visible.** Every focusable element MUST show, on `:focus-visible`, `outline: var(--outline-width-focus) solid var(--color-focus-ring)` with `outline-offset: var(--outline-offset-focus)`. Where a scroll container or another box that clips its content would cut the outline off, the element MUST draw it inside its edge instead, with `outline-offset: calc(-1 * var(--outline-width-focus))`: rows in a scrolling list, header sort buttons in a table's scroll container, and a scroll container inside a card that clips (D-060). Nothing may cover the outline, and it may not cross text: around a container with sticky cells it is drawn above them, and a chart's plot shows it around its scroll container, clear of the axis labels (D-074).
- **Good:** A focused step row shows the 2 px indigo outline inside its edges, even while it is also selected.
- **Bad:** `:focus { outline: none; }` with a background change only. *Why:* the hover background is only 1.07:1 against the step list's surface; keyboard users lose their place (WCAG 2.4.7).

**COLOR-07 — Selection shows by more than color.** A selected item MUST have `--color-selection-bg`, the `--color-selection-indicator` bar on its leading edge (in a horizontal tab list, along the edge next to the tab panel, D-050), and `aria-selected="true"` or `aria-current`.
- **Good:** The open step: tinted background, indigo bar on the leading edge, `aria-current="step"`.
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

State icons, labels and accessible names: the status indicator, §4.0.1.

**COLOR-08 — A state wears its state token, and never alone.** A state's icon and label MUST use `--color-step-{state}` or `--color-session-{state}`, and the state MUST show both its icon and its label (P3).
- **Good:** A step row shows the `fixed` icon and the label "Fixed", both in `--color-step-fixed`.
- **Bad:** Done steps get a full-row background in `--color-tone-success-bg`. *Why:* the state takes over the row (P3 asks for an icon and a label, not a loud row), and tone tokens are not for product code (TOKEN-01).

**COLOR-09 — Status colors mean status only.** State, tone and notice tokens MUST NOT be used for anything that is not a state or a notice: not for negative numbers, chart series or decoration.
- **Good:** A fall shows as "−4.2" in a "Change (%)" column, in `--color-text-primary`.
- **Bad:** Negative values in `--color-step-error` red. *Why:* red means "a step failed"; a falling number is not an error, and readers go looking for a problem that does not exist.

**COLOR-10 — A notice has a tone, an icon and its level in words.** A notice MUST use `--color-notice-{level}-bg` for its background, `--color-notice-{level}-fg` for its icon and title, and `--color-text-primary` for its body. Its title MUST say the level ("Warning", "Error"), in visible words or as visually hidden text at its start ("Warning: "). The icon stays hidden from screen readers, like every icon (§4.0.2).
- **Good:** A warning notice: the warning icon, then the title "12 rows have no date" in `--color-notice-warning-fg`, which screen readers hear as "Warning: 12 rows have no date"; body in `--color-text-primary`.
- **Bad:** A pale yellow box with body text and no icon. *Why:* the level is carried by color alone (WCAG 1.4.1).

#### 3.2.6 Data

Charts are drawn in the browser from data, with the active theme's tokens (D-017). Chart chrome uses existing tokens:

| Chart part | Token |
|---|---|
| Plot and card background | `--color-surface-base` |
| Gridlines | `--color-border-subtle` |
| Axis lines | `--color-border-default` |
| Tick labels | `--color-text-secondary`, caption type, tabular figures |
| Axis titles, legend text, direct labels, tooltip values | `--color-text-primary`, caption type (COLOR-13) |
| Tooltip | `--color-surface-raised` with `--shadow-overlay` |

Marker shapes, mark sizes and the legend layout: §4.6. Chart marks sit only on `--color-surface-base`; series swatches also appear in tooltips on `--color-surface-raised`, and both pairs are checked (§3.2.8, D-044).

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

**Line dashes.** Each series also has a dash pattern, in the same order as its color, used for lines (CHART-01). Values are SVG `stroke-dasharray` lists. Every dash and dot is at least 2px long, so at `--size-chart-line` it covers whole pixels and shows its full color; a 1px dot is spread over two pixels at half strength and falls below 3:1 (D-058).

| Token | Value | Role |
|---|---|---|
| `--dash-series-1` | `none` | Line of series 1: solid. |
| `--dash-series-2` | `8px 4px` | Line of series 2: long dashes. |
| `--dash-series-3` | `2px 4px` | Line of series 3: dots. |
| `--dash-series-4` | `8px 4px 2px 4px` | Line of series 4: dash and dot. |
| `--dash-series-5` | `16px 4px` | Line of series 5: very long dashes. |
| `--dash-series-6` | `4px 4px` | Line of series 6: short dashes. |
| `--dash-series-7` | `16px 4px 2px 4px 2px 4px` | Line of series 7: long dash and two dots. |
| `--dash-series-other` | `2px 8px` | Line of the "Other" group: sparse dots, so it reads as background. |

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

Ratios use the WCAG 2.x relative-luminance formula, computed by `scripts/check_tokens.py`, and are truncated to two decimals: 4.499 is written 4.49 and fails (D-009). Tone colors are checked on every surface where text can sit (base, subtle, code, raised, hover, pressed, selection), so every state color passes on all of them. Since stage 3, data colors are also checked on `--color-surface-raised` (tooltip swatches, §4.6), and `--color-accent-fill` on `--color-selection-bg` (the upload area while a file is dragged over it, §4.1). Since stage 5, `--color-border-default` is also checked on the hover, selection and notice backgrounds, where controls sit (the actions of an error notice, §4.7, and the encoding select in an upload error, §4.1), and the focus ring on the notice and diff backgrounds (D-069).

One pair is known to fail and is avoided by a rule instead: `--color-border-default` on `--color-surface-pressed` is 2.89:1 in the light theme and 2.85:1 in the dark theme, so a control with a visible boundary never sits on a pressed background, nor on a hover background that turns pressed when clicked (CONTROL-03).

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
| `--color-border-default` | `--color-surface-base` | 3:1 (non-text) | 3.58:1 | 4.21:1 |
| `--color-border-default` | `--color-surface-subtle` | 3:1 (non-text) | 3.34:1 | 3.94:1 |
| `--color-border-default` | `--color-surface-code` | 3:1 (non-text) | 3.28:1 | 3.73:1 |
| `--color-border-default` | `--color-surface-raised` | 3:1 (non-text) | 3.58:1 | 3.46:1 |
| `--color-border-default` | `--color-surface-hover` | 3:1 (non-text) | 3.11:1 | 3.24:1 |
| `--color-border-default` | `--color-selection-bg` | 3:1 (non-text) | 3.09:1 | 3.22:1 |
| `--color-border-default` | `--color-notice-info-bg` | 3:1 (non-text) | 3.15:1 | 3.60:1 |
| `--color-border-default` | `--color-notice-success-bg` | 3:1 (non-text) | 3.17:1 | 3.51:1 |
| `--color-border-default` | `--color-notice-warning-bg` | 3:1 (non-text) | 3.23:1 | 3.55:1 |
| `--color-border-default` | `--color-notice-error-bg` | 3:1 (non-text) | 3.11:1 | 3.71:1 |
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
| `--color-focus-ring` | `--color-notice-info-bg` | 3:1 (non-text) | 6.02:1 | 7.26:1 |
| `--color-focus-ring` | `--color-notice-success-bg` | 3:1 (non-text) | 6.05:1 | 7.09:1 |
| `--color-focus-ring` | `--color-notice-warning-bg` | 3:1 (non-text) | 6.16:1 | 7.17:1 |
| `--color-focus-ring` | `--color-notice-error-bg` | 3:1 (non-text) | 5.93:1 | 7.49:1 |
| `--color-focus-ring` | `--color-diff-added-bg` | 3:1 (non-text) | 5.94:1 | 7.14:1 |
| `--color-focus-ring` | `--color-diff-removed-bg` | 3:1 (non-text) | 5.75:1 | 7.54:1 |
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
| `--color-data-cat-1` | `--color-surface-raised` | 3:1 (non-text) | 3.11:1 | 4.61:1 |
| `--color-data-cat-2` | `--color-surface-raised` | 3:1 (non-text) | 7.88:1 | 4.50:1 |
| `--color-data-cat-3` | `--color-surface-raised` | 3:1 (non-text) | 3.72:1 | 9.67:1 |
| `--color-data-cat-4` | `--color-surface-raised` | 3:1 (non-text) | 3.13:1 | 3.78:1 |
| `--color-data-cat-5` | `--color-surface-raised` | 3:1 (non-text) | 3.24:1 | 9.24:1 |
| `--color-data-cat-6` | `--color-surface-raised` | 3:1 (non-text) | 8.45:1 | 8.57:1 |
| `--color-data-cat-7` | `--color-surface-raised` | 3:1 (non-text) | 5.33:1 | 7.00:1 |
| `--color-data-other` | `--color-surface-raised` | 3:1 (non-text) | 4.92:1 | 3.15:1 |
| `--color-data-highlight` | `--color-surface-raised` | 3:1 (non-text) | 4.66:1 | 5.81:1 |
| `--color-accent-fill` | `--color-selection-bg` | 3:1 (non-text) | 5.90:1 | 5.01:1 |
| `--color-text-disabled` | `--color-surface-base` | none (disabled) | 2.57:1 | 3.15:1 |
| `--color-text-disabled` | `--color-surface-subtle` | none (disabled) | 2.40:1 | 2.95:1 |

Lowest required ratio, light theme: 3.09:1 (`--color-border-default` on `--color-selection-bg`).
Lowest required ratio, dark theme: 3.15:1 (`--color-data-other` on `--color-surface-raised`).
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

**TYPE-02 — Use a type role whole.** Text MUST take its size, line height and weight from the same role. Inline code inside other text is the one exception: it takes `--font-family-mono` and `--type-code-size`, and keeps the line height of the text around it, so the lines stay evenly spaced.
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
| Buttons, menu items, tabs | One line, never truncated. Copy keeps them short (§4). |
| Step titles, chart titles, column headers | Wrap to at most 2 lines, then truncate at the end with "…". The full text is in a tooltip and the accessible name. |
| Text values in tables | One line, truncated at the end with "…" at the column's maximum width. The full value appears on hover and keyboard focus, and in copy. |
| File names and identifiers | Truncated in the middle, keeping the start and the extension: `quarterly_rev…_v2.csv`. |
| Long unbroken strings in prose (identifiers, URLs) | `overflow-wrap: anywhere`, so they wrap instead of overflowing. |
| Numbers | Never truncated. The column widens, or the table scrolls sideways (P5). |

- **Good:** The header "Total revenue (USD) by region and sales channel, Q3 2024 (excluding returns and cancelled orders)" wraps to two lines and ends in "…"; hovering shows the full text. The unit comes early, so truncation never hides it (NUM-07).
- **Bad:** "1,234,5…" in a narrow numeric column. *Why:* a truncated number reads as a different number.

**TYPE-07 — Data keeps its own direction.** Column names and data values that are text, such as names, categories and identifiers (NUM-02), MUST be set with `dir="auto"` on their cell or on an element inside it, so right-to-left text displays in the right order. A numeric column's header takes it on an element inside the cell, so the header stays right-aligned (NUM-04). SVG ignores `dir`, so chart text with `dir="auto"` also takes `unicode-bidi: plaintext`. Numbers formatted by §3.4 keep the UI's direction and MUST NOT take `dir="auto"`, so their alignment and minus sign never move (NUM-05). UI copy is English, left to right (D-066).
- **Good:** A customer name in a right-to-left script reads correctly in an English table, and the revenue beside it stays right-aligned with its minus sign in front.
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
| Duration | By NUM-10 | `2.1` under "Duration (s)" | `2.1 s` |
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

**NUM-04 — Right-align numbers.** Numeric columns and their headers MUST be right-aligned, with tabular figures (TYPE-03). Date and time columns are aligned like numbers: right-aligned, in tabular figures. Text columns, booleans and identifiers (NUM-02) are text and are aligned to the start.
- **Good:** A "Revenue (USD)" column whose decimal points line up.
- **Bad:** Numbers centered in their cells. *Why:* digits of the same place value no longer line up, so 1,234.5 and 98.7 look the same size.

**NUM-05 — Negatives use the minus sign.** A negative value MUST be shown with "−" (U+2212) directly before the number, and before a currency symbol: `−1,234.5`, `−$1.2M`. Never in parentheses, never by color alone (COLOR-09). Copy gives the ASCII "-".
- **Good:** `−1,234.5`
- **Bad:** `(1,234.5)`, or `1,234.5` in red. *Why:* parentheses read as an aside to anyone who is not an accountant, and red alone is invisible to some readers and means "error" here.

**NUM-06 — Changes carry a sign.** A value that is a change (difference, relative change, percentage points) MUST show "+" when positive and "−" when negative. Zero is `0.0`, with no sign.
- **Good:** `+4.2`, `−0.8`, `0.0`.
- **Bad:** `4.2` and `-0.8`. *Why:* without "+", a rise reads like a level, not a change.

**NUM-07 — Units in the header.** A column header or axis title MUST name the unit once: "Revenue (USD)", "Duration (s)", "Share (%)", "Revenue (USD M)". Cells and ticks show bare numbers. Key figures and prose carry the unit with the value, with a space before word units ("2.1 s", "1.2 pp") and none before "%", K, M, B or after a currency symbol ("12.3%", "$12.4M").
- **Good:** Header "Weight (kg)", cells `12.5`, `8.0`.
- **Bad:** Cells `12.5 kg`, `8 kg` under the header "Weight". *Why:* the repeated unit makes every cell wider and the numbers harder to compare.

**NUM-08 — K, M and B: one notation per table or chart (D-019).**
- Suffixes: K = 10³, M = 10⁶, B = 10⁹. There is no T: values of 1,000B and above are written with separators, `1,250B`.
- **Tables** show full values by default. A table either shows every number in full or scales every column whose largest absolute value is 1,000,000 or more. A scaled column uses the largest suffix that keeps its largest value at 1 or more, names it in the header ("Revenue (USD M)"), and keeps NUM-03 precision.
- **Charts:** an axis whose largest absolute tick is 10,000 or more uses one suffix for every tick, the largest that keeps the largest tick at 1 or more, with the fewest decimals that make every tick label different. Zero is written `0`. Data labels on that chart use the same suffix.
- **Key figures and prose:** values of 10,000 or more use a suffix with up to 3 significant digits, and trailing zeros after the decimal point are dropped (`$12.4M`, `−$1.2M`, `1.23B`, `45.6K`); smaller values are written in full (`9,876`). An exact count that a provenance line or a sentence states as a count is written in full, because the exact number is the point: "12,480 rows", "12,466 of 12,480 orders have a date".
- **Good:** Axis ticks `0`, `0.5M`, `1.0M`, `1.5M`.
- **Bad:** Axis ticks `500K`, `1M`, `1.5M`, or `1,500,000` in one column next to `2M` in another. *Why:* when the suffix or precision changes, readers compare digits instead of magnitudes.

**NUM-09 — Dates and times.** Tables and axes MUST use ISO 8601: `2024-03-07`, `2024-03-07 14:05`, months `2024-03`, quarters `2024 Q1`, ISO weeks `2024-W10`; 24-hour times; seconds only when the data has them; the time zone once, in the header ("Order time (UTC)"). Prose and UI chrome use `Mar 7, 2024` and `Mar 7, 14:05`. Relative times ("5 min ago") are only for UI chrome, with the absolute time on hover.
- **Good:** A date column `2024-03-07`, `2024-03-08`.
- **Bad:** `03/07/2024`. *Why:* read as March 7 in some countries and July 3 in others.

**NUM-10 — Durations.** A finished duration MUST be written: under 0.1 s as `< 0.1 s`; under 10 s with one decimal, `2.1 s`; 10–59 s in whole seconds, `12 s`; from 1 minute as `m:ss`, `1:04`; from 1 hour as `h:mm:ss`, `1:04:09`. A live elapsed timer is always `m:ss` or `h:mm:ss` in tabular figures and updates once per second. While motion is paused (AGENT-02, D-043), a live timer shows whole minutes, rounded up so it never reads `0 min` (`0:12` is `1 min`, `1:04` is `2 min`), and updates once a minute.
- **Good:** "Done · 2.1 s"; "Running · 0:12".
- **Bad:** "Done · 2134 ms", "Running · 12.000 s". *Why:* milliseconds and spurious decimals make durations hard to compare at a glance.

**NUM-11 — Missing and special values have markers.** In `--color-text-secondary`, aligned like the column's numbers, never shown as 0 or as an empty cell:

| In the data | Shown as | Accessible name |
|---|---|---|
| null, None, NA, NaT, an empty cell; NaN in the uploaded file | `—` (em dash) | "missing" |
| NaN produced by a step's code | `NaN` | "not a number" |
| +infinity, −infinity | `∞`, `−∞` | "infinity", "minus infinity" |
| An empty string in a text column | `(empty)` | "empty text" |

The glyph is hidden from screen readers (`aria-hidden="true"`), and the accessible name is visually hidden text beside it, because `aria-label` does not name a plain element such as a `<span>`.

- **Good:** A "Revenue (USD)" column `1,234.50`, `—`, `987.00`.
- **Bad:** The same column `1,234.50`, ` `, `987.00`, or with `0` in place of the missing value. *Why:* a blank looks like a rendering failure, and 0 is a value the data does not contain.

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

Layout and component sizes (D-040, D-045). px values at the default 16 px root.

| Token | Value | Role |
|---|---|---|
| `--size-app-bar` | `3rem` | Height of the app bar (48 px). |
| `--size-region-side` | `20rem` | Width of the left column of S2: agent status and conversation, and the plan as a tab below `--breakpoint-three-column` (320 px). |
| `--size-region-steps` | `17.5rem` | Width of the step list column of S2 from `--breakpoint-three-column` (280 px). |
| `--size-region-outline` | `15rem` | Width of the report outline in S3 from `--breakpoint-two-column` (240 px). |
| `--size-region-detail-min` | `40rem` | Smallest width step detail may have at either breakpoint (LAYOUT-01); not set on an element (640 px). |
| `--size-report-body` | `60rem` | Maximum width of the report body in S3 and in the exported report, and of the S1 column (960 px). |
| `--size-dialog` | `32rem` | Width of dialogs (512 px); never wider than the viewport less `--space-4` on each side. |
| `--size-toast` | `22.5rem` | Maximum width of a toast (360 px). |
| `--size-tooltip` | `20rem` | Maximum width of a tooltip (320 px). |
| `--size-table-column-max` | `20rem` | Width at which a text column stops growing and its values truncate (TYPE-06) (320 px). |
| `--size-progress` | `0.25rem` | Height of every progress bar (4 px). |
| `--size-chart-plot` | `18rem` | Height of a chart's plot area, and the height reserved for it while its step runs (288 px). |
| `--size-chart-line` | `2px` | Width of series lines in charts; the thinnest a data mark may be. |
| `--size-chart-marker` | `8px` | Width and height of data markers and of legend markers. |
| `--size-chart-gap` | `2px` | Gap, in the plot's background color, between adjacent filled marks: bars, stacked segments, heatmap cells; also the ring around overlapping markers. |

Breakpoints (D-040). CSS media queries cannot read custom properties, so a media query repeats the value: `@media (min-width: 64em)`. Scripts read the tokens.

| Token | Value | Role |
|---|---|---|
| `--breakpoint-two-column` | `64em` | From this viewport width, S2 has two columns and S3 shows its outline beside the body (1024 px at the default font size). Below it, one column. |
| `--breakpoint-three-column` | `80em` | From this viewport width, S2 has three columns (1280 px at the default font size). |

Row heights and component padding come from type and space tokens in each §4 entry.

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
- **Good:** Every table uses the same row height, from the cell padding and body type of §4.5.
- **Bad:** A "compact" result table with its own smaller padding. *Why:* two densities double the states to design and test (D-021).

### 3.6 Radius and borders

| Token | Value | Role |
|---|---|---|
| `--radius-inline` | `4px` | Inline code, tags, small badges. |
| `--radius-control` | `6px` | Buttons, inputs, selects, menu items, tooltips. |
| `--radius-container` | `8px` | Cards, code cells, chart cards, the outer edge of tables, notices, menus, popovers, toasts, dialogs. |
| `--radius-round` | `9999px` | Pills and round ends: suggested questions (§4.2), the ends of progress bars. |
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
| `--motion-duration-feedback` | `100ms` | `0ms` | Hover, pressed and selected color changes. |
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
| Hover, pressed, selected | `background-color`, `color`, `border-color` | feedback | standard |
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

The bar is `--size-progress` high, at the bottom edge of the step row (§4.3).

**MOTION-05 — Loops can be paused, and stop when unseen.** Every looping animation (the progress bar, the character's idle loop) MUST stop when the user turns motion off with the app's pause control, and MUST stop while the tab is hidden (`document.visibilityState === "hidden"`).
- **Good:** The user presses pause; the progress bar becomes its static substitute and the character holds its still pose.
- **Bad:** A loop that runs for an hour in a background tab. *Why:* motion over 5 s needs a pause (WCAG 2.2.2), and hidden loops waste battery during long sessions.

The pause control is an icon button in the agent status region (§4.10). While it is pressed, elapsed-time counters show whole minutes and update once a minute, which meets WCAG 2.2.2 for auto-updating content (D-043).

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
| Static fallback | One still image per session state (8 images), shown under reduced motion, while paused, while the model loads, and where WebGL is not available. Until the still images exist, the product shows the text alone (§4.10, D-065). |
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

Its place in the agent status region on S1 and S2, that it is not shown below `--breakpoint-two-column`, and what its asset must provide: §4.10. Its form and art direction are made in the data agent project, to that specification (D-048).

**MOTION-06 — The character mirrors the session state, and nothing else.** It MUST play the clip of the current session state and MUST NOT react to the pointer, to single steps or to anything else.
- **Good:** The session moves to `needs-input`: the character raises a hand once and holds still next to "Step 5 needs your input".
- **Bad:** The character waves again every few seconds until the user acts. *Why:* repeated motion pulls attention away from the work, which is not calm, and the label already carries the message.

**MOTION-07 — The character stays in its box.** The character MUST stay inside its `--size-character` box in the agent status region.
- **Good:** In `working`, the character types in place inside its box.
- **Bad:** The character walks across the step list to point at the failed step. *Why:* it covers data (P1) and moves where the user is reading (P4).

**MOTION-08 — Still whenever it cannot or should not move.** The character MUST show its state's still image under reduced motion, while paused, while hidden, while loading and without WebGL.
- **Good:** On a computer without WebGL, the `working` still image appears beside "Running step 3 of 7".
- **Bad:** An empty box or a loading spinner where the character would be. *Why:* the region looks broken, and a spinner adds motion the user did not ask for.

### 3.9 Timing

How long things wait or stay. These are not motion: reduced motion does not change them (D-045).

| Token | Value | Role |
|---|---|---|
| `--time-tooltip-delay` | `500ms` | Pointer rest time before a tooltip opens. Keyboard focus opens it at once. |
| `--time-toast` | `6000ms` | How long a toast stays open, counted only while it is neither hovered nor focused (NOTIFY-02). |
| `--time-confirmation` | `2000ms` | How long an inline confirmation replaces a control's icon and label, such as `icon-check` and "Copied" on a copy button. |

**TIME-01 — Nothing that must be read disappears on a timer.** Only content that is also available elsewhere MAY close itself, and its timer MUST stop while it is hovered or focused.
- **Good:** A "Report exported" toast closes after `--time-toast`; the browser's download list shows the same file.
- **Bad:** An upload error shown as a toast that closes after `--time-toast`. *Why:* a user who looked away never learns why the upload failed (WCAG 2.2.1).

---

## 4. Components

Each component entry follows the template in §4.0. It uses only tokens from §3; every token named in this section exists in `tokens.css`. Every state in a States table exists in §1.6, or is a component state that belongs to that entry alone (§1.6.4). `scripts/check_tokens.py` checks all three (D-049).

### 4.0 Shared parts

**Component spec template.** Every entry in §4.1 to §4.10 has these parts, in this order, each starting with its bold label:

1. **Purpose:** what it is for and where it appears (screen, region).
2. **Anatomy:** named parts, as a text diagram.
3. **Tokens:** every token it uses, by part.
4. **Variants:** only variants with a stated use.
5. **States:** lifecycle states (§1.6), interaction states and component states, each with its visual and its text. The Kind column says which list a state comes from: `session`, `step`, `interaction` or `component`.
6. **Behavior:** what happens on each user action and each state change.
7. **Content:** copy rules, number formats, truncation.
8. **Accessibility:** roles, keyboard map, screen-reader text and live regions, contrast pairs, target size (at least `--size-target-min` in both directions, WCAG 2.5.8).
9. **Don'ts.**
10. **Rules and examples:** the component's rules, with IDs from §0.1, each with a Good and a Bad example.

**Component IDs.** Each component has an ID. The preview (§5) marks every rendered state with `data-component` set to the ID and `data-state` set to the state's name, and each variant with `data-variant` (D-056, D-061).

| § | Component | ID | States | Variants |
|---|---|---|---|---|
| 4.0.1 | Status indicator | `status-indicator` | §1.6.1, §1.6.2 | `notice-info`, `notice-success`, `notice-warning`, `notice-error` |
| 4.0.4 | Controls (interaction states) | `control` | §1.6.3 | `button`, `field`, `checkbox`, `tabs`, `tooltip`, `menu`, `dialog` |
| 4.1 | File upload | `file-upload` | States table | — |
| 4.2 | Question input | `question-input` | States table | `start`, `conversation` |
| 4.3 | Analysis step list | `step-list` | States table | — |
| 4.4 | Code cell | `code-cell` | States table | — |
| 4.5 | Result table | `result-table` | States table | `preview`, `full`, `report` |
| 4.6 | Chart card | `chart-card` | States table | `bar`, `grouped-bar`, `stacked-bar`, `line`, `scatter`, `histogram`, `heatmap` |
| 4.7 | Error and fix display | `fix-display` | States table | — |
| 4.8 | Export dialog and report | `export-dialog` | States table | `dialog`, `report`; not in the preview: `exported`, `printed` |
| 4.9 | Notifications | `notification` | States table | `info`, `success`, `warning`, `error`, `toast` |
| 4.10 | Agent presence | `agent-status` | States table | `character`, `compact` |

The States column names the states a component's samples must cover: lists from §1.6, or the component's own States table. The Variants column gives each variant's ID for `data-variant`, as its Variants part names it; a variant after "not in the preview" is not drawn on the sample sheet (§5.6). A difference that is a state, such as the code cell's editor, is a state, not a variant (D-067). `scripts/check_tokens.py` checks the preview against this table (§6).

#### 4.0.1 Status indicator

The status indicator shows a lifecycle state everywhere it appears: the step list, step detail, the code cell, notifications and agent status. It is an icon and a label, both in the state's color token, optionally followed by a detail in `--color-text-secondary`:

```text
[icon] Label · detail
```

| Part | Tokens |
|---|---|
| Icon | `--size-icon`; color from the state token, through `currentColor` |
| Gap between icon and label | `--space-1` |
| Label | The state token; the type role of the line it sits on (caption in a step row's status line, label in agent status) |
| Detail | `--color-text-secondary`; same type role; tabular figures (TYPE-03) |
| State change | Crossfade of icon and label over `--motion-duration-state`, `--motion-easing-standard` |

Every lifecycle state, with its icon, label, color token, tone (§3.2.5) and the accessible name screen readers get. "Detail" is filled in with real values, formatted by §3.4.

| State | List | Icon | Label | Detail | Color token | Tone | Accessible name |
|---|---|---|---|---|---|---|---|
| `pending` | step | `icon-pending` | Pending | — | `--color-step-pending` | neutral | "Pending" |
| `running` | step | `icon-running` | Running | elapsed time, "0:12" | `--color-step-running` | info | "Running, 12 seconds" |
| `fixing` | step | `icon-fixing` | Fixing | "attempt 2 of 3 · 0:31" | `--color-step-fixing` | info | "Fixing, attempt 2 of 3" |
| `done` | step | `icon-done` | Done | duration, "1.2 s" | `--color-step-done` | success | "Done, 1.2 seconds" |
| `fixed` | step | `icon-fixed` | Fixed | "after 1 retry · 4.8 s" | `--color-step-fixed` | fixed | "Fixed by the agent after 1 retry; code changed" |
| `error` | step | `icon-error` | Error | "3 attempts" | `--color-step-error` | danger | "Error after 3 attempts; needs your input" |
| `stale` | step | `icon-stale` | Outdated | "will rerun" | `--color-step-stale` | neutral | "Outdated; will rerun" |
| `cancelled` | step | `icon-cancelled` | Cancelled | "partial output" when there is some | `--color-step-cancelled` | neutral | "Cancelled" |
| `empty` | session | `icon-empty` | Add a file to start | — | `--color-session-empty` | neutral | "Add a file to start" |
| `reading-file` | session | `icon-reading-file` | Reading file… | "45%" | `--color-session-reading-file` | info | "Reading file, 45 percent" |
| `ready` | session | `icon-ready` | Ready | "12,480 rows · 24 columns" | `--color-session-ready` | neutral | "Ready for a question" |
| `planning` | session | `icon-planning` | Planning… | elapsed time | `--color-session-planning` | info | "Planning" |
| `working` | session | `icon-running` | Running step 3 of 7 | step title · elapsed time | `--color-session-working` | info | "Running step 3 of 7" |
| `needs-input` | session | `icon-needs-input` | Step 5 needs your input | — | `--color-session-needs-input` | warning | "Step 5 needs your input" |
| `complete` | session | `icon-done` | Done | "7 steps · 2:41" | `--color-session-complete` | success | "Done, 7 steps" |
| `stopped` | session | `icon-cancelled` | Stopped at step 4 | — | `--color-session-stopped` | neutral | "Stopped at step 4" |
| `info` | notice | `icon-info` | Info | — | `--color-notice-info-fg` | info | "Info" |
| `success` | notice | `icon-done` | Success | — | `--color-notice-success-fg` | success | "Success" |
| `warning` | notice | `icon-needs-input` | Warning | — | `--color-notice-warning-fg` | warning | "Warning" |
| `error` | notice | `icon-error` | Error | — | `--color-notice-error-fg` | danger | "Error" |

Notice rows are the four notice levels (§3.2.5), not lifecycle states. Their icon stays hidden from screen readers (§4.0.2); the notice title says the level, in visible words or as visually hidden text at its start, such as "Warning: " (COLOR-10). In the preview (§5) each notice row is a variant of the status indicator: `notice-info`, `notice-success`, `notice-warning` and `notice-error`.

Interaction states have no icon. They change the control itself:

| State | Treatment | Tokens |
|---|---|---|
| `default` | At rest. | The component's own tokens |
| `hover` | Rows, list items, menu items and secondary, text and icon buttons take the hover background; the primary button takes its hover fill. Never the only way to reveal an action. | `--color-surface-hover`, `--color-accent-fill-hover` |
| `focus-visible` | Focus outline outside the element, or inside its edge where a scroll container or a box that clips would cut it off (COLOR-06). | `--color-focus-ring`, `--outline-width-focus`, `--outline-offset-focus` |
| `pressed` | Pressed background or fill while activated. | `--color-surface-pressed`, `--color-accent-fill-pressed` |
| `selected` | Selection background, the indicator bar on the leading edge, and `aria-selected` or `aria-current` (COLOR-07). | `--color-selection-bg`, `--color-selection-indicator`, `--border-width-indicator` |
| `disabled` | Label in the disabled color, boundary in the subtle border; the reason shown as text next to it. | `--color-text-disabled`, `--color-border-subtle` |
| `read-only` | Text keeps full contrast; a "Read-only" label says why it cannot be changed, such as the file once a question is asked: "Read-only · The file is fixed once you ask a question. Start a new session for another file." (§4.1). | `--color-text-primary`, `--color-text-secondary` |

Hover, pressed and selected backgrounds change over `--motion-duration-feedback` with `--motion-easing-standard`.

**STATUS-01 — Icon and label together, in the state token.** A lifecycle state MUST be shown with its icon and its label from the table above, both in its state token. Where space allows only the icon (§4 says where), the label MUST be visually hidden text beside the hidden icon (§4.0.2) and appear in a tooltip.
- **Good:** A step row's status line: `icon-fixed` and "Fixed", both in `--color-step-fixed`, then "after 1 retry · 4.8 s" in `--color-text-secondary`.
- **Bad:** A green dot beside done steps and nothing beside pending ones. *Why:* color alone carries the state (P3), and "nothing" is not a state.

**STATUS-02 — Labels word for word.** Labels MUST be the ones in the table, with only the numbers and names filled in.
- **Good:** "Fixing · attempt 2 of 3 · 0:31".
- **Bad:** "Retrying…" in the step list and "Auto-fixing" in step detail. *Why:* two words for one state make users wonder whether they are two states (P3).

**STATUS-03 — State changes are announced once, politely.** Each screen MUST have one visually hidden `role="status"` live region that announces each step or session state change once, such as "Step 3 done." Status indicators themselves MUST NOT be live regions. The only exception is `needs-input`, announced once by its notification (NOTIFY-01).
- **Good:** When step 3 finishes, a screen reader says "Step 3 done." once.
- **Bad:** `aria-live="polite"` on the whole step list. *Why:* every elapsed-time tick is announced, about once a second, for minutes.

#### 4.0.2 Icons

All icons are inline SVG from one sprite, included once per page. Drawing rules (D-042):

- **Grid:** `viewBox="0 0 16 16"`, drawn at `--size-icon`. The live area is 1 to 15 units; nothing is drawn in the outer unit.
- **Elements:** only `<path>` and `<circle>`, no transforms. Color only through `currentColor`; `fill` and `stroke` are `currentColor` or `none`.
- **Strokes:** 1.5 units, round caps and joins.
- **Filled shapes:** a filled shape with cut-outs is one path with `fill-rule="evenodd"`. A cut-out mark (check, cross, exclamation mark, letter i) is at least 2 units wide, so it stays open at 16 px.
- **Families:** outline icons mean "not finished": `pending`, `running`, `fixing`, `stale`, `cancelled` and the session states before results exist. Filled icons mean "finished" or "needs you": `done`, `fixed`, `error`, `needs-input` and the notice icons.
- **Distinct in grayscale:** two different status icons differ in their outer shape or in their inner mark, never in color or stroke weight alone. Icons that often sit side by side differ in their outer shape: the notice icons are a disc (`icon-done`), a rounded square (`icon-info`), a triangle (`icon-needs-input`) and an octagon (`icon-error`) (D-057). Measured: any two status icons differ in at least 15% of their combined ink at 16 px; the check script rasterizes them.
- **Shared icons:** `working` uses `icon-running`, `complete` uses `icon-done` and `stopped` uses `icon-cancelled`, because they mean the same thing as those step states; their labels differ. Notice levels use `icon-info`, `icon-done`, `icon-needs-input` and `icon-error`.
- **Use:** `<svg class="icon" aria-hidden="true" focusable="false"><use href="#icon-done"/></svg>`, sized by `--size-icon`. Icons are always hidden from screen readers; the label or the control's accessible name carries the meaning.
- **Chart markers:** the `marker-*` symbols are the series markers of §4.6, drawn at `--size-chart-marker` in the series color. They are filled shapes only, follow the same grid and element rules, and any two differ in at least 15% of their ink, measured at the size they are drawn.

Measured by `scripts/check_tokens.py`, which rasterizes each symbol at the size it is drawn:

<!-- generated:icons -->
| Set | Symbols | Drawn at | Smallest ink difference | Between | Required | Result |
|---|---|---|---|---|---|---|
| Status icons | 14 | `--size-icon` (16 px) | 15.6% | `icon-pending`, `icon-stale` | ≥ 15% | pass |
| Chart markers | 8 | `--size-chart-marker` (8 px) | 17.9% | `marker-circle`, `marker-square` | ≥ 15% | pass |
<!-- /generated:icons -->

The sprite. Status icons first, then action icons, then chart markers:

<!-- icon-sprite -->
```html
<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="display: none">
  <symbol id="icon-pending" viewBox="0 0 16 16"><circle cx="8" cy="8" r="6.25" fill="none" stroke="currentColor" stroke-width="1.5"/></symbol>
  <symbol id="icon-running" viewBox="0 0 16 16"><circle cx="8" cy="8" r="6.25" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M8 4A4 4 0 0 1 8 12Z" fill="currentColor"/></symbol>
  <symbol id="icon-fixing" viewBox="0 0 16 16"><path d="M12.33 5.5A5 5 0 1 1 8 3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.25 3L7.75 1V5Z" fill="currentColor"/></symbol>
  <symbol id="icon-done" viewBox="0 0 16 16"><path d="M8 1A7 7 0 1 0 8 15A7 7 0 1 0 8 1ZM3.79 8.41L7 11.61L12.21 6.41L10.79 4.99L7 8.79L5.21 6.99Z" fill="currentColor" fill-rule="evenodd"/></symbol>
  <symbol id="icon-fixed" viewBox="0 0 16 16"><path d="M8 1L14 3.25V8C14 11.5 11.5 14 8 15C4.5 14 2 11.5 2 8V3.25ZM3.79 8.41L7 11.61L12.21 6.41L10.79 4.99L7 8.79L5.21 6.99Z" fill="currentColor" fill-rule="evenodd"/></symbol>
  <symbol id="icon-error" viewBox="0 0 16 16"><path d="M5.1 1H10.9L15 5.1V10.9L10.9 15H5.1L1 10.9V5.1ZM8 6.59L10.29 4.29L11.71 5.71L9.41 8L11.71 10.29L10.29 11.71L8 9.41L5.71 11.71L4.29 10.29L6.59 8L4.29 5.71L5.71 4.29Z" fill="currentColor" fill-rule="evenodd"/></symbol>
  <symbol id="icon-stale" viewBox="0 0 16 16"><circle cx="8" cy="8" r="6.25" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M8 4.75V8H10.75" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-cancelled" viewBox="0 0 16 16"><circle cx="8" cy="8" r="6.25" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M5.75 5.75H10.25V10.25H5.75Z" fill="currentColor"/></symbol>
  <symbol id="icon-empty" viewBox="0 0 16 16"><path d="M3.75 1.75H9.25L12.25 4.75V14.25H3.75Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 7.5V12M5.75 9.75H10.25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-reading-file" viewBox="0 0 16 16"><path d="M3.75 1.75H9.25L12.25 4.75V14.25H3.75Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.25 7.5H9.75M6.25 10H9.75M6.25 12.5H8.25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-ready" viewBox="0 0 16 16"><path d="M2.75 3.25H13.25V10.75H7.25L4.25 13.25V10.75H2.75Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-planning" viewBox="0 0 16 16"><circle cx="2.75" cy="4" r="1.25" fill="currentColor"/><circle cx="2.75" cy="8" r="1.25" fill="currentColor"/><circle cx="2.75" cy="12" r="1.25" fill="currentColor"/><path d="M6 4H13.5M6 8H13.5M6 12H11" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-needs-input" viewBox="0 0 16 16"><path d="M8 1.5L15 14H1ZM7 5.5H9V9.75H7ZM7 11H9V12.75H7Z" fill="currentColor" fill-rule="evenodd"/></symbol>
  <symbol id="icon-info" viewBox="0 0 16 16"><path d="M4 1H12A3 3 0 0 1 15 4V12A3 3 0 0 1 12 15H4A3 3 0 0 1 1 12V4A3 3 0 0 1 4 1ZM7 7H9V11.75H7ZM8 3.5A1.25 1.25 0 1 0 8 6A1.25 1.25 0 1 0 8 3.5Z" fill="currentColor" fill-rule="evenodd"/></symbol>
  <symbol id="icon-close" viewBox="0 0 16 16"><path d="M4 4L12 12M12 4L4 12" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-chevron-right" viewBox="0 0 16 16"><path d="M6 3.5L10.5 8L6 12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-chevron-down" viewBox="0 0 16 16"><path d="M3.5 6L8 10.5L12.5 6" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-chevron-left" viewBox="0 0 16 16"><path d="M10 3.5L5.5 8L10 12.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-sort-ascending" viewBox="0 0 16 16"><path d="M8 13V3M4 7L8 3L12 7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-sort-descending" viewBox="0 0 16 16"><path d="M8 3V13M4 9L8 13L12 9" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-upload" viewBox="0 0 16 16"><path d="M8 11V2.75M4.5 6.25L8 2.75L11.5 6.25M2.75 14.25H13.25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-download" viewBox="0 0 16 16"><path d="M8 2V10.25M4.5 6.75L8 10.25L11.5 6.75M2.75 14.25H13.25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-play" viewBox="0 0 16 16"><path d="M4.5 2.5L13 8L4.5 13.5Z" fill="currentColor"/></symbol>
  <symbol id="icon-stop" viewBox="0 0 16 16"><path d="M3.5 3.5H12.5V12.5H3.5Z" fill="currentColor"/></symbol>
  <symbol id="icon-pause" viewBox="0 0 16 16"><path d="M4 3H7V13H4ZM9 3H12V13H9Z" fill="currentColor" fill-rule="evenodd"/></symbol>
  <symbol id="icon-copy" viewBox="0 0 16 16"><path d="M5.75 5.75H13.25V13.25H5.75ZM10.25 2.75H2.75V10.25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-edit" viewBox="0 0 16 16"><path d="M10.5 2.5L13.5 5.5L5.75 13.25H2.75V10.25ZM8.75 4.25L11.75 7.25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="icon-more" viewBox="0 0 16 16"><circle cx="3.5" cy="8" r="1.25" fill="currentColor"/><circle cx="8" cy="8" r="1.25" fill="currentColor"/><circle cx="12.5" cy="8" r="1.25" fill="currentColor"/></symbol>
  <symbol id="icon-check" viewBox="0 0 16 16"><path d="M3.5 8.5L6.5 11.5L12.5 4.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="marker-circle" viewBox="0 0 16 16"><circle cx="8" cy="8" r="7" fill="currentColor"/></symbol>
  <symbol id="marker-square" viewBox="0 0 16 16"><path d="M2 2H14V14H2Z" fill="currentColor"/></symbol>
  <symbol id="marker-triangle-up" viewBox="0 0 16 16"><path d="M8 1.5L15 14H1Z" fill="currentColor"/></symbol>
  <symbol id="marker-diamond" viewBox="0 0 16 16"><path d="M8 1L15 8L8 15L1 8Z" fill="currentColor"/></symbol>
  <symbol id="marker-triangle-down" viewBox="0 0 16 16"><path d="M1 2H15L8 14.5Z" fill="currentColor"/></symbol>
  <symbol id="marker-plus" viewBox="0 0 16 16"><path d="M6 1H10V6H15V10H10V15H6V10H1V6H6Z" fill="currentColor"/></symbol>
  <symbol id="marker-cross" viewBox="0 0 16 16"><path d="M1 3.83L3.83 1L8 5.17L12.17 1L15 3.83L10.83 8L15 12.17L12.17 15L8 10.83L3.83 15L1 12.17L5.17 8Z" fill="currentColor"/></symbol>
  <symbol id="marker-ring" viewBox="0 0 16 16"><path d="M8 1A7 7 0 1 0 8 15A7 7 0 1 0 8 1ZM8 4.5A3.5 3.5 0 1 0 8 11.5A3.5 3.5 0 1 0 8 4.5Z" fill="currentColor" fill-rule="evenodd"/></symbol>
</svg>
```

| Icon | Used for |
|---|---|
| `icon-pending` to `icon-info` | Status icons, by the table in §4.0.1. |
| `icon-close` | Closing dialogs, toasts and notices. |
| `icon-chevron-right`, `icon-chevron-down` | Collapsed and expanded sections; "Next" step. |
| `icon-chevron-left` | "Previous" step. |
| `icon-sort-ascending`, `icon-sort-descending` | The sorted column of a result table. |
| `icon-upload` | The upload area. |
| `icon-download` | Export. |
| `icon-play` | Run from a step, retry. |
| `icon-stop` | Stop the run. |
| `icon-pause` | Pause motion (agent status). The same button shows `icon-play` while motion is paused. |
| `icon-copy` | Copy code or a table. |
| `icon-check` | The inline "Copied" confirmation. |
| `icon-edit` | Edit a step. |
| `icon-more` | A menu of further actions. |
| `marker-circle` to `marker-ring` | Series markers in charts, legends and tooltips (§4.6). |

**ICON-01 — Icons come from the sprite.** Every icon MUST be a `<use>` of a symbol in the sprite above. New icons MUST follow the drawing rules and be added to the sprite in this document first.
- **Good:** The close button of a dialog uses `icon-close`.
- **Bad:** A close button using a glyph from an icon font loaded from a CDN. *Why:* an external request (D-005), and a shape the check script cannot measure.

**ICON-02 — One meaning per icon.** Status icons MUST appear only for their states or notice levels; action icons MUST NOT stand for a state.
- **Good:** After copying, the copy button shows `icon-check` and "Copied".
- **Bad:** After copying, the copy button shows `icon-done`. *Why:* `icon-done` means "a step finished"; seeing it on a button makes users look for a step that finished.

#### 4.0.3 Workspace layout

Regions are sized by tokens (§3.5) and laid out by two breakpoints (D-040). Region surfaces follow COLOR-01; regions are separated by `--border-width-default` dividers in `--color-border-subtle`.

| Region | Size | Surface |
|---|---|---|
| App bar | Height `--size-app-bar`; full width | `--color-surface-subtle` |
| Left column (S2): agent status, then the conversation with the question input at its bottom | Width `--size-region-side` | `--color-surface-subtle` |
| Step list (S2) | Width `--size-region-steps` | `--color-surface-subtle` |
| Step detail (S2) | The remaining width | `--color-surface-base` |
| S1 column: agent status, upload area, question input, recent sessions | Up to `--size-report-body`, centered | `--color-surface-base` |
| Report outline (S3) | Width `--size-region-outline` | `--color-surface-subtle` |
| Report body (S3) | Up to `--size-report-body` | `--color-surface-base` |
| Export dialog (S4) | `--size-dialog` | `--color-surface-raised` |

S2 by viewport width:

```text
From --breakpoint-three-column:
┌──────────────────────────── App bar ─────────────────────────────┐
├─ Left column ──────┬─ Step list ─────┬─ Step detail ─────────────┤
│ Agent status       │ Plan · 7 steps  │ Step 3 of 7               │
│ Conversation       │ 1 …             │ explanation, code,        │
│ …                  │ 2 …             │ outputs                   │
│ Question input     │ 3 …             │                           │
└────────────────────┴─────────────────┴───────────────────────────┘

From --breakpoint-two-column to --breakpoint-three-column:
┌──────────────────────────── App bar ─────────────────────────────┐
├─ Left column ──────┬─ Step detail ───────────────────────────────┤
│ Agent status       │                                             │
│ [Plan][Conversation] tabs                                        │
│ (the selected tab) │                                             │
└────────────────────┴─────────────────────────────────────────────┘

Below --breakpoint-two-column:
┌ App bar ──────────────────┐
│ Agent status (no character)│
│ [Conversation][Plan][Step] │
│ (the selected tab)         │
└────────────────────────────┘
```

Behavior by width:

- **From `--breakpoint-three-column`:** each region scrolls on its own; the app bar stays in place.
- **From `--breakpoint-two-column`:** the left column's tabs are "Plan" and "Conversation"; "Plan" is selected when a run starts. The question input stays below whichever tab is shown.
- **Below `--breakpoint-two-column`:** one column that scrolls as a whole; nothing is sticky except table headers inside their own scroll containers. Tabs: "Conversation", "Plan" and "Step"; selecting a step opens the "Step" tab, which has a "Back to plan" text button. The agent status region shows no character (§4.10). The app bar keeps the session name, the run control and a "More" menu with the Theme menu and Export.
- **At 320 CSS px:** as above; the page never scrolls sideways; tables, code and charts scroll inside their own containers (LAYOUT-03); file and session names truncate in the middle (TYPE-06).
- **S1:** one centered column at every width, with `--space-4` padding below `--breakpoint-two-column` and `--space-6` from it.
- **S3:** the outline sits beside the body from `--breakpoint-two-column`; below it, the outline becomes a "Contents" disclosure above the body.

The app bar, from start to end:

- **Session name** in section type, then the file name in caption type and `--color-text-secondary`, truncated in the middle (TYPE-06).
- **Run control**, a secondary button: "Stop" with `icon-stop` during `planning` and `working`; "Run from step 4" with `icon-play` in `stopped`; nothing in other states. Stop needs no confirmation: finished steps keep their results, the running step becomes `cancelled`, and the run can go on from there.
- **Theme menu**, a text button "Theme: System" whose menu offers System, Light and Dark; the choice sets `data-theme` on the root element and is kept on the device.
- **Export**, a secondary button with `icon-download`, on S2 and S3 (§4.8).

Below `--breakpoint-two-column`, the theme menu and Export move into a "More" menu, an icon button with `icon-more`.

**LAYOUT-01 — Side regions keep their width; step detail flexes.** Regions MUST use the size tokens above. Step detail takes the remaining width, which is at least `--size-region-detail-min` at both breakpoints (the check script verifies the arithmetic).
- **Good:** At 1440 px, the left column is `--size-region-side`, the step list `--size-region-steps`, and step detail gets the rest.
- **Bad:** The step list set to a third of the window. *Why:* at 1920 px it wastes space on titles, and at 1280 px it squeezes step detail, where the data is (P1).

**LAYOUT-02 — Only the two breakpoints.** Media queries MUST use the values of `--breakpoint-two-column` and `--breakpoint-three-column`, written in `em`, and no other widths.
- **Good:** `@media (min-width: 64em)` for the two-column layout.
- **Bad:** `@media (max-width: 900px)` for a component that "looked cramped". *Why:* a third layout that this document does not describe, in `px`, so it ignores the user's font size.

**LAYOUT-03 — Wide content scrolls in its own container.** The page MUST NOT scroll sideways at any width. A table, code block or chart wider than its region MUST scroll inside its own container, which is focusable (`tabindex="0"`) and named after its content (`aria-labelledby` its title).
- **Good:** At 320 px, a 12-column table scrolls sideways inside its card; the step's explanation above it wraps normally.
- **Bad:** The whole page scrolls sideways because one table is wide. *Why:* every line of text then needs sideways scrolling too (WCAG 1.4.10).

**LAYOUT-04 — Space is reserved before results arrive.** While a step runs, step detail MUST reserve space for each output it will show: a chart reserves `--size-chart-plot`; a table preview reserves its header and ten rows. The reserved space is an empty frame: a `--border-width-default` dashed outline in `--color-border-subtle` with `--radius-container`, or, for a table, its header row and ten empty rows with their row lines. It shows the step's status indicator in its middle.
- **Good:** Step 4's chart area shows "Running · 0:12" at the chart's full height; when the chart arrives, nothing below it moves.
- **Bad:** Outputs appear in a zero-height area that grows as they arrive. *Why:* the text the user is reading below jumps down (P4).

#### 4.0.4 Controls

Shared controls used by every component. In the preview (§5) the rows are variants: `button` for the four kinds of button, `field` for text inputs and selects, then `checkbox`, `tabs`, `tooltip`, `menu` and `dialog`.

| Control | Rest | Hover | Pressed | Disabled | Shape and size |
|---|---|---|---|---|---|
| Primary button | Fill `--color-accent-fill`, label `--color-text-on-accent` | `--color-accent-fill-hover` | `--color-accent-fill-pressed` | Fill `--color-surface-pressed`, label `--color-text-disabled` | Height `--size-control`; padding `--space-3` inline; `--radius-control`; label type |
| Secondary button | No fill; `--border-width-default` border in `--color-border-default`; label `--color-text-primary` | `--color-surface-hover` | `--color-surface-pressed` | Border `--color-border-subtle`, label `--color-text-disabled` | As primary |
| Text button | No fill, no border; label `--color-accent-text` | `--color-surface-hover` | `--color-surface-pressed` | Label `--color-text-disabled` | Height `--size-control`; padding `--space-2` inline |
| Icon button | Icon `--color-text-secondary` | `--color-surface-hover`, icon `--color-text-primary` | `--color-surface-pressed` | Icon `--color-text-disabled` | Hit area at least `--size-target-min` square around a `--size-icon` icon; `--radius-control` |
| Text input, select | Fill `--color-surface-base`; border `--color-border-default`; text `--color-text-primary`; placeholder `--color-text-secondary` | — | — | Border `--color-border-subtle`, text `--color-text-disabled` | Height at least `--size-control`; padding `--space-2` block, `--space-3` inline; `--radius-control` |
| Checkbox | `--size-icon` box, border `--color-border-default` on `--color-surface-base` | — | — | Border `--color-border-subtle`, label `--color-text-disabled` | Checked: fill `--color-accent-fill` with `icon-check` in `--color-text-on-accent`; hit area `--size-target-min` |
| Tabs | Label `--color-text-secondary`, label type | `--color-surface-hover` | `--color-surface-pressed` | — | Height `--size-control`; padding `--space-3` inline. Selected: `--color-selection-bg`, label `--color-text-primary`, an indicator bar of `--border-width-indicator` in `--color-selection-indicator` along the edge next to the tab panel (COLOR-07, D-050) |
| Tooltip | `--color-surface-raised`, `--shadow-overlay`, `--border-width-default` border in `--color-border-subtle`; caption type, `--color-text-primary` | — | — | — | Up to `--size-tooltip` wide; padding `--space-1` block, `--space-2` inline; `--radius-control`; `--z-overlay` |
| Menu | As tooltip | Items: `--color-surface-hover` | Items: `--color-surface-pressed` | Items: label `--color-text-disabled` | Items at least `--size-control` high; `--radius-container`; `--z-overlay` |
| Dialog | `--color-surface-raised`, `--shadow-dialog`, border in `--color-border-subtle`, `--color-scrim` behind | — | — | — | `--size-dialog` wide; padding `--space-4`; `--radius-container`; `--z-dialog` |

Overlays enter over `--motion-duration-enter` with `--motion-easing-enter` and leave over `--motion-duration-exit` with `--motion-easing-exit` (§3.8). Tooltips open after `--time-tooltip-delay` on pointer hover and at once on keyboard focus, stay open while hovered, and close with Escape (WCAG 1.4.13). Dialogs trap focus, close with Escape, and return focus to the control that opened them.

Menus open from a menu button with `aria-haspopup="menu"` and `aria-expanded`. The menu is `role="menu"`; its items are `menuitem`, or `menuitemradio` with `aria-checked` for a choice such as the theme. Up and Down move between items, Home and End go to the first and last item, Enter and Space choose, and Escape closes the menu and returns focus to its button.

**CONTROL-01 — Four button kinds, one primary per region.** Buttons MUST be primary, secondary, text or icon buttons as above, and a region (§1.4) MUST NOT show more than one primary button at a time (COLOR-04).
- **Good:** The step detail of a step in `error` has one primary button, the agent's suggested fix, plus secondary "Edit step" and "Retry" buttons.
- **Bad:** "Edit step", "Retry" and "Choose a date format" all as primary buttons. *Why:* three equal calls to action, so none of them is the obvious next step.

**CONTROL-02 — Every control has a name you can see or hear.** A control MUST have a visible text label, or, for icon buttons, an `aria-label` that a tooltip also shows on hover and focus.
- **Good:** The copy button has `aria-label="Copy code"` and shows the tooltip "Copy code".
- **Bad:** An icon button with only a `title` attribute. *Why:* `title` does not appear on keyboard focus or touch, and screen readers do not announce it reliably.

**CONTROL-03 — No hover background behind a bordered control.** A control whose boundary uses `--color-border-default` MUST NOT sit on `--color-surface-hover` or `--color-surface-pressed`. Containers that hold such controls do not change background on hover or when pressed, because a hovered container turns pressed when clicked.
- **Good:** The rows of checkboxes in the export dialog keep `--color-surface-raised` on hover; the checkbox itself shows the hover state.
- **Bad:** A table row that turns `--color-surface-hover` on hover while it contains a checkbox. *Why:* when the row is pressed, the checkbox boundary drops to 2.89:1 against the pressed background, below 3:1 (WCAG 1.4.11).

**CONTROL-04 — Disabled controls say why.** A disabled control MUST show the reason as text next to it, or stay focusable with `aria-disabled="true"` and give the reason in its description. A disabled icon button cannot take focus, so it cannot show its tooltip: its reason is visible text beside it.
- **Good:** The disabled "Export" button with "Choose at least one file" below it.
- **Bad:** A gray "Export" button with no explanation. *Why:* the user cannot tell what to change to make it work.

### 4.1 File upload

**Purpose.** Starts a session on S1: the user drops or chooses one CSV or Excel file, sees it being read, and checks what was read before asking a question (F1). A session has one file; a different file means a new session.

**Anatomy.**

```text
Before a file:
┌ Upload area ─────────────────────────────────────────────┐
│ [icon-upload] Drop a CSV or Excel file here               │
│               or [Choose file]                            │
│ Up to 100 MB · 20 sheets · 1,000,000 rows and 500 columns │
│ per sheet                                                 │
└───────────────────────────────────────────────────────────┘
While reading:
┌ Upload area ─────────────────────────────────────────────┐
│ quarterly_rev…_v2.csv · 12.4 MB                 [Cancel] │
│ [icon-reading-file] Reading file… · 45%                   │
│ ▬▬▬▬▬▬▬▬▬▬▬░░░░░░░░░░░░ progress bar                     │
└───────────────────────────────────────────────────────────┘
After reading (file summary):
┌ File summary ────────────────────────────────────────────┐
│ quarterly_rev…_v2.csv · 12.4 MB                 [Replace] │
│ Encoding: Windows-1252 (detected) [Change]                │
│ Sheet: [Orders · 12,480 rows · 24 columns ▾]  (Excel only)│
│ Columns: 15 number · 7 text · 2 date        [Show columns]│
└───────────────────────────────────────────────────────────┘
```

**Tokens.**

| Part | Tokens |
|---|---|
| Upload area | `--color-surface-base`; dashed `--border-width-default` border in `--color-border-default`; `--radius-container`; padding `--space-7` block, `--space-4` inline |
| Prompt and limits | Prompt: body type, `--color-text-primary`; limits: caption type, `--color-text-secondary`; `icon-upload` at `--size-icon` |
| Drag-over | Border `--color-accent-fill`; fill `--color-selection-bg`; text `--color-text-primary` |
| Progress bar | Height `--size-progress`; track `--color-border-subtle`; fill `--color-session-reading-file`; `--radius-round` |
| File summary | `--color-surface-base`; `--border-width-default` border in `--color-border-subtle`; `--radius-container`; padding `--space-4`; file name in label type; facts in caption type, `--color-text-secondary` |
| Error | Notice error colors inside the area: `--color-notice-error-bg`, `--color-notice-error-fg`, body `--color-text-primary` (COLOR-10) |
| Buttons | "Choose file": secondary; "Replace", "Change", "Show columns", "Cancel": text buttons (§4.0.4) |

**Variants.** None.

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `empty` | session | Dashed area with prompt, button and limits | "Drop a CSV or Excel file here", then "or" and the "Choose file" button |
| `drag-over` | component | Accent border and selection fill while a file is held over the area | "Drop to upload" |
| `reading-file` | session | File name, status indicator, progress bar, Cancel | "Reading file… · 45%" |
| `upload-error` | component | The empty area again, with an error notice at its top | The message names the limit or problem and the file's value (UPLOAD-01) |
| `ready` | session | File summary card | "Ready" in agent status; the summary's facts |
| `hover` | interaction | On "Choose file" and the text buttons only; the area itself does not change | — |
| `focus-visible` | interaction | Focus outline on the focused button | — |
| `disabled` | interaction | "Replace" is disabled once the first question is asked | "The file is fixed once you ask a question. Start a new session for another file." |

**Behavior.**
- Accepts one `.csv` or `.xlsx` file, by drop or by "Choose file". A drop of several files is refused with "Drop one file at a time."
- **Before reading:** if the file is larger than 100 MB (1,000,000 bytes per MB, D-037), it is refused at once; nothing is read.
- **While reading:** the area shows progress. The sheet count is checked as soon as the workbook is open; rows and columns of each sheet as they are read. Reading stops at the first limit exceeded.
- Cancel stops reading and returns to `empty`.
- **After reading:** the file summary shows the detected encoding (CSV), the sheets (Excel) with rows and columns for each, and the count of columns by detected type. "Change" next to the encoding offers the encodings the reader supports and reads the file again. "Show columns" lists each column's name and detected type.
- The sheet select chooses which sheet's facts the summary shows; the agent can use every sheet.
- The analysis starts only when the user asks a question (§4.2). Until then, "Replace" returns to `empty`.
- **After the first question:** the file is fixed. "Replace" is disabled, and the file's name, wherever a field shows it, is read-only (§4.0.1). Both give one reason: "The file is fixed once you ask a question. Start a new session for another file."

**Content.**
- File names truncate in the middle, keeping the extension (TYPE-06).
- Sizes in MB with one decimal; counts with thousands separators (NUM-01).
- Error messages, each naming the limit and the file's value:
  - "This file is 142.3 MB. The limit is 100 MB."
  - "This workbook has 27 sheets. The limit is 20."
  - "Sheet "Orders" has 1,204,332 rows. The limit is 1,000,000 rows per sheet."
  - "Sheet "Orders" has 612 columns. The limit is 500 columns per sheet."
  - "This file is a .pdf. Choose a .csv or .xlsx file."
  - "This file could not be read as UTF-8. Choose its encoding:" followed by the encoding select, inside the notice.

**Accessibility.**
- **Roles:** the area is a `region` named "Upload a file". "Choose file" is a `<label>` for a visually hidden `<input type="file" accept=".csv,.xlsx">`, so it works with the keyboard and screen readers. The progress bar is a `progressbar` with `aria-valuenow`.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Tab | Moves to "Choose file", then the limits' text is read as its description |
  | Enter, Space | Opens the file picker |
  | Escape | While reading: same as Cancel |

- **Screen reader:** the limits are the description of "Choose file" (`aria-describedby`). Reading start and end are announced through the status live region (STATUS-03): "Reading file", then "File read: 12,480 rows, 24 columns." Upload errors use `role="alert"`, because they answer the user's own action.
- **Contrast:** dashed border `--color-border-default` on `--color-surface-base` (3:1 pair in §3.2.8); drag-over border `--color-accent-fill` on `--color-selection-bg` (checked pair); text on both surfaces; notice error pair.
- **Target size:** buttons are at least `--size-control` high; text buttons have a hit area of at least `--size-target-min`.

**Don'ts.**
- Don't start the analysis on upload; wait for a question.
- Don't hide the limits until something fails.
- Don't make the whole page a drop target without showing where to drop.
- Don't show garbled column names without offering the encoding choice.

**Rules and examples.**

**UPLOAD-01 — Limits are shown before upload and named in errors.** The upload area MUST show all four limits before a file is chosen. An error MUST name the limit and the file's value.
- **Good:** "Sheet "Orders" has 1,204,332 rows. The limit is 1,000,000 rows per sheet."
- **Bad:** "Upload failed. The file is too large." *Why:* the user cannot tell which limit was hit or by how much, so they cannot fix the file.

**UPLOAD-02 — Fail as early as possible.** The size MUST be checked before reading starts; sheets, rows and columns MUST be checked while reading, stopping at the first limit exceeded.
- **Good:** A 142.3 MB file is refused at once, before any progress bar appears.
- **Bad:** The 142.3 MB file reads to 100%, then fails. *Why:* minutes of waiting for an answer the app knew at the start.

**UPLOAD-03 — Show what was read, and let the user correct it.** The file summary MUST show the detected encoding (CSV), each sheet's rows and columns (Excel) and the column types, and MUST let the user change the encoding.
- **Good:** "Encoding: Windows-1252 (detected) [Change]" above column names that read correctly.
- **Bad:** Column names with replacement characters and no way to change the encoding. *Why:* the agent would analyze garbled text, and every later step inherits the problem.

**UPLOAD-04 — Dropping is never the only way.** A visible "Choose file" button MUST open the system file picker.
- **Good:** Keyboard users press Tab, then Enter on "Choose file".
- **Bad:** A drop zone with no button. *Why:* keyboard and screen-reader users cannot drag files (WCAG 2.1.1).

### 4.2 Question input

**Purpose.** Where the user asks questions and answers the agent: on S1 for the first question, and at the bottom of the conversation in S2 for follow-ups and answers. Each question adds steps to the plan.

**Anatomy.**

```text
┌ Question input ───────────────────────────────────────────┐
│ Ask a question about your data                  (label)   │
│ ┌───────────────────────────────────────────────────────┐ │
│ │ Which region grew fastest last quarter?               │ │
│ │ (grows from 3 to 10 lines, then scrolls)              │ │
│ └───────────────────────────────────────────────────────┘ │
│ Enter to ask · Shift+Enter for a new line        [Ask]    │
└───────────────────────────────────────────────────────────┘
S1, state ready only — suggested questions:
[Which region grew fastest?] [Are there missing values?] [Show monthly totals]
S2, during a run — queued question:
Queued: "Break this down by channel" · planned when the run finishes [Cancel]
```

**Tokens.**

| Part | Tokens |
|---|---|
| Label | Label type, `--color-text-primary` |
| Field | Text input in §4.0.4: `--color-surface-base`, border `--color-border-default`, `--radius-control`; text in body type; placeholder `--color-text-secondary`. Height from 3 to 10 lines of `--type-body-line-height`, plus `--space-2` above and below |
| Hint | Caption type, `--color-text-secondary` |
| Ask button | Primary button: the region's one primary (CONTROL-01) |
| Suggested questions | Secondary buttons with `--radius-round`, gap `--space-2` |
| Queued question | Caption type, `--color-text-secondary`; "Cancel" text button |

**Variants.** Start (`start`; S1: visible label, suggested questions) and conversation (`conversation`; S2: no visible label, `aria-label`, queued question line). They differ only in these parts.

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `empty` | session | Field disabled | Helper text: "Add a file to ask a question" |
| `reading-file` | session | Field disabled | Helper text: "You can ask once the file is read" |
| `ready` | session | Field enabled; suggested questions on S1 | Placeholder: "Ask a question about your data" |
| `planning`, `working` | session | Field enabled; the button reads "Queue" | Placeholder: "Ask a follow-up question"; hint: "Your question will be planned when this run finishes" |
| `needs-input` | session | Field enabled; focus does not move to it | Placeholder: "Answer the agent's question, or ask something else" |
| `complete`, `stopped` | session | Field enabled | Placeholder: "Ask a follow-up question" |
| `composing` | component | No visual change; Enter confirms the input method's candidate instead of sending | — |
| `queued` | component | The queued question line under the field | "Queued: … · planned when the run finishes" |
| `focus-visible` | interaction | Focus outline around the field | — |
| `disabled` | interaction | Field and button disabled, helper text visible | The helper text above |

**Behavior.**
- **Sending:** Enter sends when the field has text and no input method composition is active. Shift+Enter adds a new line. While composing (`isComposing`), Enter is left to the input method.
- **After sending:** once the question is accepted, the field clears, the question appears in the conversation, and focus stays in the field. Until then the text stays in the field (ASK-02).
- **During `planning` or `working`:** sending queues the question (D-047). Only one question can be queued; while one is queued, the button reads "Replace queued question". The queued question is planned when the run finishes or stops; its steps are added after the current plan.
- **When sending fails** (connection lost), the text stays in the field and an inline error under the field says "Not sent. Check your connection, then press Enter again."
- **Suggested questions:** up to three, made from the file's columns, on S1 in `ready` only. Choosing one fills the field and does not send.
- Pasted text arrives as plain text.

**Content.**
- Labels and placeholders as in the States table; the button says "Ask", "Queue" during a run, or "Replace queued question" while a question is queued.
- A placeholder is never the only label: S1 shows the label "Ask a question about your data"; S2 uses `aria-label="Message to the agent"`.

**Accessibility.**
- **Roles:** a `<textarea>` with a label; the hint is its description (`aria-describedby`). The conversation above it is a `log` region.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Enter | Sends, or queues during a run; confirms the candidate while composing |
  | Shift+Enter | New line |
  | Tab | Moves to the Ask button, then out |

- **Screen reader:** the conversation `log` announces each complete agent message once; streaming text is added to the log when the message is complete, not word by word. "Question queued" is announced through the status live region.
- **Contrast:** text and placeholder on `--color-surface-base`; field border `--color-border-default` on `--color-surface-base` and `--color-surface-subtle` (both in §3.2.8); primary button pair.
- **Target size:** the Ask button is `--size-control` high; suggestions are at least `--size-target-min` high.

**Don'ts.**
- Don't send on Enter during input method composition.
- Don't clear or disable the field while the user is typing in it because the state changed.
- Don't move focus into the field when the agent asks something.
- Don't send a suggested question without the user pressing Ask.

**Rules and examples.**

**ASK-01 — Enter sends, except during composition.** Enter MUST NOT send while an input method composition is active.
- **Good:** A user typing through an input method presses Enter to confirm a candidate; the text stays in the field, and the next Enter sends it.
- **Bad:** Enter sends half-composed text. *Why:* users of input methods lose their question and send a fragment to the agent.

**ASK-02 — Never lose what the user typed.** Text in the field MUST survive a failed send and every session state change.
- **Good:** The connection drops; the question stays in the field with "Not sent. Check your connection, then press Enter again."
- **Bad:** The field clears on send before the server accepts the message. *Why:* a long question is lost on a network error.

**ASK-03 — Questions during a run are queued.** During `planning` or `working`, sending MUST queue the question, show it as queued with a Cancel button, and MUST NOT stop the run.
- **Good:** "Queued: "Break this down by channel" · planned when the run finishes [Cancel]".
- **Bad:** The Ask button is disabled during the run with no reason. *Why:* the user has to remember the question for minutes, and the disabled button does not say why (CONTROL-04).

**ASK-04 — Suggestions fill, never send.** Choosing a suggested question MUST put its text in the field and leave sending to the user.
- **Good:** "Which region grew fastest?" appears in the field; the user adds "in 2024" and presses Enter.
- **Bad:** Clicking a suggestion starts planning at once. *Why:* the user cannot adjust the question, and a misclick starts a run.

### 4.3 Analysis step list

**Purpose.** The plan, in the step list region of S2: numbered steps with title, state and time. Selecting a step opens it in step detail; previous and next move through the steps (F4). Before an edit reruns anything, the list shows which steps will rerun (F3).

**Anatomy.**

```text
┌ Step list ────────────────────────────────────────────────┐
│ Plan · 8 steps                    [Follow the run]        │
├───────────────────────────────────────────────────────────┤
│  1  Load and check the file                               │
│     [icon-done] Done · 1.2 s                              │
├───────────────────────────────────────────────────────────┤
│▌ 3  Compute revenue by region                 (selected)  │
│     [icon-running] Running · 0:12                         │
│ ▬▬▬▬▬▬▬▬▬▬▬▬ looping bar at the bottom edge               │
├───────────────────────────────────────────────────────────┤
│  4  Compare with last year                                │
│     [icon-pending] Pending                                │
├── Question 2: Break this down by channel ─────────────────┤
│  8  Split revenue by channel                              │
│     [icon-pending] Pending                                │
└───────────────────────────────────────────────────────────┘
Step detail header: [‹ Previous]  Step 3 of 8  [Next ›]
```

**Tokens.**

| Part | Tokens |
|---|---|
| List | `--color-surface-subtle`; rows separated by `--border-width-default` lines in `--color-border-subtle` |
| Header | "Plan · 8 steps" in section type, counting every step in the list; "Follow the run", a text button that toggles: pressed, it takes `--color-selection-bg` and a `--border-width-indicator` bar in `--color-selection-indicator` on its leading edge (COLOR-07) |
| Row | Padding `--space-2` block, `--space-3` inline; gap `--space-1` between title and status line |
| Step number | Body type, `--color-text-secondary`, tabular figures |
| Title | Body type, `--color-text-primary`; up to 2 lines, then "…" (TYPE-06) |
| Status line | Status indicator (§4.0.1) in caption type: `--color-step-{state}`, detail `--color-text-secondary` |
| Row hover, pressed | `--color-surface-hover`, `--color-surface-pressed` |
| Selected row | `--color-selection-bg`; bar of `--border-width-indicator` in `--color-selection-indicator` on the leading edge |
| Focus | `--color-focus-ring`, `--outline-width-focus`, drawn inside the row (COLOR-06) |
| Progress bar | Height `--size-progress` at the row's bottom edge; fill `--color-step-running`; loop `--motion-duration-progress-loop`, `--motion-easing-linear` (MOTION-04) |
| Question divider | Caption type, `--color-text-secondary` |
| Rerun preview | "will rerun" added to the status line after its detail, in caption type, `--color-text-secondary`: "Done · 1.2 s · will rerun" |

**Variants.** None.

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `pending` | step | `icon-pending` | "Pending" |
| `running` | step | `icon-running`; looping bar in the row | "Running · 0:12" |
| `fixing` | step | `icon-fixing`; looping bar in the row | "Fixing · attempt 2 of 3 · 0:31" |
| `done` | step | `icon-done` | "Done · 1.2 s" |
| `fixed` | step | `icon-fixed` | "Fixed · after 1 retry · 4.8 s" |
| `error` | step | `icon-error` | "Error · 3 attempts" |
| `stale` | step | `icon-stale` | "Outdated · will rerun" |
| `cancelled` | step | `icon-cancelled` | "Cancelled" |
| `rerun-preview` | component | While an edit waits for confirmation, each affected row's status line keeps its detail and adds "will rerun" | "Done · 1.2 s · will rerun" |
| `following` | component | "Follow the run" is pressed (`aria-pressed="true"`), with the selection background and bar; the selection moves to the running step | Button: "Follow the run" |
| `hover` | interaction | Hover background | — |
| `focus-visible` | interaction | Focus outline inside the row | — |
| `pressed` | interaction | Pressed background | — |
| `selected` | interaction | Selection background and bar; `aria-current="step"` | — |

**Behavior.**
- Selecting a row opens that step in step detail. Previous and Next in step detail move the selection by one step; the header shows "Step 3 of 7".
- **Following the run (D-047):** when a run starts, following is on, and the selection moves to each step as it starts. When the user selects a step themselves, following turns off and the selection stays. "Follow the run" turns it back on and jumps to the running step. It is a toggle button with a fixed label: pressed while following is on, not pressed while it is off.
- **State changes:** a row's status line changes in place (§4.0.1). Rows never move or reorder.
- **Editing (F3):** after the user edits step *k* and presses "Save and rerun" in step detail, every step that will rerun adds "will rerun" to its status line, after its detail ("Done · 1.2 s · will rerun"), and step detail asks "Rerun steps 3 to 7?". Confirming stops the run if one is active, sets step *k* to `pending` and later steps with results to `stale`, then runs from step *k*. Cancelling removes the preview.
- **Follow-up questions:** their steps are added after a divider naming the question. Numbering continues, and the header's count includes them.
- The list scrolls inside its region; the user's scroll position is kept while rows update.

**Content.**
- Number, title, and the status line from §4.0.1. Durations and elapsed times follow NUM-10.
- Titles truncate after 2 lines with the full title in a tooltip and in the accessible name (TYPE-06).

**Accessibility.**
- **Roles:** an ordered list (`<ol>`) named "Plan, 8 steps", where the count is every step in the list, follow-up steps included. Each row is a `<button>` inside its `<li>`; the open step has `aria-current="step"`. The divider before a follow-up question's steps is a list item without a button that reads "Question 2: Break this down by channel" (the word "Question" may be visually hidden text); it is not a step and is not counted. "Follow the run" has `aria-pressed`; its label never changes.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Tab | Enters the list at the selected row; Tab again leaves it |
  | Up, Down | Moves focus to the previous or next row |
  | Home, End | Moves focus to the first or last row |
  | Enter, Space | Opens the focused step |

- **Screen reader:** each row's name is "Step 3: Compute revenue by region. Running, 12 seconds."; in the rerun preview it ends "Done, 1.2 seconds; will rerun." State changes are announced once through the status live region (STATUS-03), never by the rows.
- **Contrast:** step state colors and `--color-text-secondary` on `--color-surface-subtle`, `--color-surface-hover`, `--color-surface-pressed` and `--color-selection-bg` (all checked); selection indicator and focus ring on `--color-selection-bg` (checked).
- **Target size:** every row is a full-width button, far above `--size-target-min`.

**Don'ts.**
- Don't move the selection or scroll the list while the user is not following the run.
- Don't reorder or remove rows when states change.
- Don't use a spinner for `running`.
- Don't hide the attempt count of `fixing`, `fixed` and `error` steps.

**Rules and examples.**

**STEP-01 — Every row shows number, title, state and time.** A row MUST show its number, title, status indicator and, where the state has one, its duration or elapsed time. The rerun preview adds "will rerun" after the time and never replaces it.
- **Good:** "3 · Compute revenue by region · Running · 0:12".
- **Bad:** A row showing only the title, with a colored left border for its state. *Why:* the state is carried by color alone, and the user cannot see how long the step has run (P3, P4).

**STEP-02 — The selection follows the run only while the user follows it.** The selection MUST move with the running step only while following is on, and following MUST turn off when the user selects a step.
- **Good:** The user opens step 2 to read its table while step 5 runs; step 2 stays open when step 6 starts.
- **Bad:** Step detail jumps to each new step as the run goes on. *Why:* the user's reading is interrupted every few seconds (P4).

**STEP-03 — Show what will rerun before it reruns.** Before an edit reruns anything, the list MUST mark every step that will rerun, and step detail MUST ask for confirmation with the step range.
- **Good:** Steps 3 to 7 keep their status lines and add "will rerun", such as "Done · 1.2 s · will rerun", and the button says "Rerun steps 3 to 7".
- **Bad:** Saving an edit to step 3 silently reruns steps 3 to 7. *Why:* results the user was reading turn `stale` without warning (F3).

**STEP-04 — Outdated results stay visible and marked.** A `stale` step MUST keep its old result visible until the rerun replaces it. The step list MUST show "Outdated · will rerun" in the step's status line, and step detail MUST show the outdated notice (§4.9) above each old output.
- **Good:** Step 5's chart stays, with the outdated notice above it in step detail: "Outdated: step 2 changed. This chart will be replaced when step 5 reruns."
- **Bad:** Stale results disappear as soon as an earlier step is edited. *Why:* the user loses the numbers they were comparing against while the rerun runs.

### 4.4 Code cell

**Purpose.** Shows a step's Python code in step detail, with line numbers, syntax colors and the step's text output below it. Lets the user copy the code, edit it, and switch between attempts when the agent fixed it.

**Anatomy.**

```text
┌ Code cell ─────────────────────────────────────────────────────┐
│ Python   [Attempt 1 · failed] [Attempt 2 · succeeded]  [⧉] [✎] │
├────────────────────────────────────────────────────────────────┤
│  1  import pandas as pd                                        │
│  2  df = pd.read_csv(path, encoding="cp1252")                  │
│ …   (first 12 lines)            [Show all 48 lines]            │
├────────────────────────────────────────────────────────────────┤
│ Output                                                         │
│ Rows after cleaning: 12,466                                    │
└────────────────────────────────────────────────────────────────┘
Editing:
│ (editable code)                                                │
│ Tab indents · Escape, then Tab, leaves the editor              │
│                               [Cancel] [Save and rerun]        │
```

**Tokens.**

| Part | Tokens |
|---|---|
| Cell | `--color-surface-code`; `--border-width-default` border in `--color-border-subtle`; `--radius-container` |
| Header | Padding `--space-2` block, `--space-3` inline; "Python" in caption type, `--color-text-secondary`; attempt tabs as Tabs (§4.0.4); copy and edit as icon buttons with `icon-copy` and `icon-edit` |
| Code | `--font-family-mono`; `--type-code-size`, `--type-code-line-height`, `--type-code-weight`; default text `--color-text-primary`; syntax `--color-code-keyword`, `--color-code-string`, `--color-code-number`, `--color-code-comment`, `--color-code-function`, `--color-code-builtin` |
| Line numbers | `--color-text-secondary`, right-aligned, tabular figures; gutter as wide as the last number's digits plus `--space-3` |
| Show all | Text button |
| Output | Label "Output" in caption type, `--color-text-secondary`; text output in code type on `--color-surface-code`; tables and charts use §4.5 and §4.6 |
| Copied | `icon-check` and "Copied" replace the copy button's icon for `--time-confirmation` |
| Editor | Field border `--color-border-default`; focus `--color-focus-ring`; hint in caption type, `--color-text-secondary`; "Save and rerun" primary, "Cancel" secondary |
| Expand | Height change over `--motion-duration-expand`, `--motion-easing-standard` |

**Variants.** None. The read-only view and the editor are the states `read-only` and `editing` below (D-067).

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `read-only` | interaction | The default view: code as run, edit button available | — |
| `running` | step | Code as running; the output area reserves its space and shows the status indicator | "Running · 0:12" |
| `fixing` | step | Attempt tabs appear; the current attempt's tab is selected | "Attempt 2 · running" |
| `fixed` | step | Attempt tabs; the succeeding attempt is selected | "Attempt 1 · failed", "Attempt 2 · succeeded" |
| `error` | step | Attempt tabs; the last attempt is selected | "Attempt 3 · failed" |
| `editing` | component | The code becomes editable, with the hint and Save and Cancel | "Editing step 2" |
| `copied` | component | `icon-check` and "Copied" on the copy button | "Copied" |
| `hover` | interaction | On buttons and tabs only | — |
| `focus-visible` | interaction | On buttons, tabs, the scroll container and the editor | — |
| `selected` | interaction | The shown attempt's tab | — |

**Behavior.**
- **Code display:** the code is shown exactly as it ran in the shown attempt: never reformatted, never wrapped. Long lines scroll sideways inside the cell.
- **Long code:** code longer than 20 lines shows its first 12 lines and "Show all 48 lines"; the choice is kept per step.
- **Attempts:** tabs appear when a step has more than one attempt. Each tab shows that attempt's code and output; the fix itself is in §4.7.
- **Copy:** copies the shown attempt's code, unformatted.
- **Edit:** opens the editor with the latest attempt's code; it is available in every state (D-036). The code on screen does not change under the user while a run goes on: editing works on a copy. "Save and rerun" leads to the rerun preview (STEP-03); "Cancel" discards the copy.
- **Text output:** standard output appears under "Output" in code type. More than 40 lines are collapsed to the last 10 with "Show full output".

**Content.**
- The language label "Python". Attempt labels "Attempt 2 · succeeded", "Attempt 1 · failed", "Attempt 3 · running".
- Numbers in text output are shown as the code printed them; they are output, not formatted values.

**Accessibility.**
- **Roles:** the cell is a `region` named "Code for step 2". Code is `<pre><code>` in a scroll container with `tabindex="0"`. Attempt tabs use `tablist`, `tab` and `tabpanel`. The editor is a labeled `<textarea>`, or an editor with the same keyboard contract.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Left, Right | Move between attempt tabs |
  | Tab (in the editor) | Inserts an indent |
  | Escape, then Tab | Leaves the editor (the hint says so) |
  | Ctrl+Enter or Cmd+Enter | Same as "Save and rerun" |

- **Screen reader:** "Code copied" is announced through the status live region. Syntax color adds nothing a screen reader needs.
- **Contrast:** every syntax color, `--color-text-primary` and `--color-text-secondary` on `--color-surface-code` (all checked, COLOR-17).
- **Target size:** icon buttons have a hit area of at least `--size-target-min`.

**Don'ts.**
- Don't reformat, wrap or re-highlight code differently from how it ran.
- Don't hide failed attempts once a step is fixed.
- Don't trap keyboard focus in the editor.
- Don't change the code on screen while the user is editing it.

**Rules and examples.**

**CODE-01 — Code is shown as it ran.** The cell MUST show the shown attempt's code byte for byte: no reformatting, no wrapping, no hidden lines without a "Show all" control.
- **Good:** A 140-character line scrolls sideways inside the cell.
- **Bad:** Long lines wrap onto the next line. *Why:* in Python, a wrapped line looks like a new statement at the wrong indentation, and the code reads differently from how it ran.

**CODE-02 — Long code collapses; it never truncates silently.** Code over 20 lines MUST show its first 12 lines and a "Show all" button with the total line count.
- **Good:** "Show all 48 lines" under line 12.
- **Bad:** The cell cuts off at a fixed height with no control. *Why:* the user cannot tell that 36 lines are hidden (P2).

**CODE-03 — The editor never traps focus.** In the editor, Tab MAY insert an indent, but Escape followed by Tab MUST move focus out, and a visible hint MUST say so.
- **Good:** The hint "Tab indents · Escape, then Tab, leaves the editor" under the code.
- **Bad:** Tab always indents, with no way out by keyboard. *Why:* keyboard users are stuck in the editor (WCAG 2.1.2).

**CODE-04 — Edits work on a copy.** Editing MUST NOT change the code on screen for the running attempt, and the code shown MUST NOT change under the user while they edit.
- **Good:** While step 3 runs, the user opens the editor, which replaces the read-only view with a copy of the latest attempt's code. The run goes on with the code as it was, and the editor keeps the user's text until they save or cancel.
- **Bad:** A new attempt by the agent replaces the editor's content while the user types. *Why:* the user's edit is lost without warning (ASK-02 applies to code too).

### 4.5 Result table

**Purpose.** Shows a table output in step detail, and in the report. The preview in step detail shows the first rows; the full table opens in place.

**Anatomy.**

```text
┌ Result table ──────────────────────────────────────────────────┐
│ Revenue by region                                 [⧉] [⋯]      │
│ Step 3 · 12 rows × 4 columns                                   │
│ ┌────────────┬───────────────┬────────────┬────────────┐       │
│ │ Region ▲   │ Revenue (USD) │ Change (%) │     Orders │ ← sticky header
│ ├────────────┼───────────────┼────────────┼────────────┤       │
│ │ North      │      1,234.50 │       +4.2 │     12,480 │       │
│ │ East       │        987.00 │       −0.8 │          — │       │
│ │ …          │               │            │            │       │
│ └────────────┴───────────────┴────────────┴────────────┘       │
│ Showing 10 of 12 rows · [Show all rows]                        │
└────────────────────────────────────────────────────────────────┘
```

**Tokens.**

| Part | Tokens |
|---|---|
| Card | `--color-surface-base`; `--border-width-default` border in `--color-border-subtle`; `--radius-container`; no inner radius (RADIUS-01) |
| Title | Section type, `--color-text-primary` |
| Provenance | Caption type, `--color-text-secondary`; "Step 3" as a link in `--color-accent-text` (COLOR-05) |
| Header row | `--color-surface-subtle`; label type, `--color-text-primary`; headers wrap to 2 lines, then "…" (TYPE-06), which stays visible in a right-aligned header too; sticky at `--z-sticky` inside the scroll container |
| Sort indicator | `icon-sort-ascending` or `icon-sort-descending` at `--size-icon`, `--color-text-secondary` |
| Header sort button | Covers the header cell; hover `--color-surface-hover`, pressed `--color-surface-pressed`, changing over `--motion-duration-feedback` with `--motion-easing-standard`; never the accent color; focus outline inside the cell (COLOR-06) |
| Cells | Body type, `--color-text-primary`; padding `--space-2` block, `--space-3` inline; numbers right-aligned in tabular figures |
| Row lines | `--border-width-default` in `--color-border-subtle` |
| Text columns | Grow up to `--size-table-column-max`, then truncate with "…" |
| Sticky first column | A text first column stays at the inline start while the table scrolls sideways, on the row's own background: `--color-surface-base`, and `--color-surface-subtle` in the header |
| Missing and special values | `--color-text-secondary` (NUM-11) |
| Row count line | Caption type, `--color-text-secondary`; "Show all rows" text button |
| Outdated notice | Notice info colors above the table: `--color-notice-info-bg`, `--color-notice-info-fg` |

**Variants.**
- **Preview** (`preview`): in step detail; the first 10 rows, sorted as the result came.
- **Full** (`full`): after "Show all rows", in place. Tables over 1,000 rows render only the rows in view while scrolling (virtual scrolling); the row count stays visible.
- **Report** (`report`): static; up to 50 rows, then "Showing 50 of 1,204 rows. The full table is in the notebook."

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `running` | step | Reserved space for the header and ten rows, with the status indicator in its middle (LAYOUT-04) | "Running · 0:12" |
| `stale` | step | The table stays; an outdated notice above it | "Outdated: step 2 changed. This table will be replaced when step 3 reruns." |
| `sorted` | component | The sorted header shows its sort icon; `aria-sort` | "Sorted by Region, ascending" |
| `no-rows` | component | The header row and one line in place of rows | "The result has no rows." |
| `focus-visible` | interaction | On the scroll container, above its sticky cells (COLOR-06); on header sort buttons and truncated cells | — |
| `hover` | interaction | Header sort buttons only; rows do not change on hover (CONTROL-03) | — |

**Behavior.**
- **Column types** come from the data: number, text, date, boolean and identifier. They set alignment, precision and format (§3.4). Identifiers are text (NUM-02).
- **Sorting:** pressing a header sorts the whole result, not only the rows shown: ascending, descending, then the original order. Text sorts by locale-aware collation (`Intl.Collator` with the UI language, English), so "Łódź" sorts between "Ljubljana" and "Málaga"; numbers sort by value and dates in time order. Missing values sort last either way.
- **Copy** puts the whole result on the clipboard as tab-separated text with raw values (NUM-12).
- **Show all rows:** the preview opens as the full table in place; there, "Show first 10 rows" returns to the preview.
- **Outdated results:** the notice above a `stale` table is an inline notice of level info (§4.9), not the status indicator, so it uses `icon-info`; the step list shows the `stale` state.
- **Truncated text values** show in full in a tooltip on hover and keyboard focus. The full text is always in the DOM; truncation is CSS only.
- The index of the result is shown as the first column only when it has a name. A positional index is not shown.
- Wide tables scroll sideways inside the card (LAYOUT-03). The first column stays in place while scrolling sideways when it is text.

**Content.**
- The title says what the table is; the provenance line says the step and the size, "Step 3 · 12 rows × 4 columns".
- Units in headers (NUM-07); one K/M/B notation per table (NUM-08); markers for missing and special values (NUM-11).

**Accessibility.**
- **Roles:** a native `<table>` with `<caption>` (the title) and `<th scope="col">` headers. The scroll container is a `region` labelled by the caption, with `tabindex="0"`. The sorted header has `aria-sort`. Sort controls are `<button>` elements inside the headers.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Tab | Focuses the scroll container, then each header's sort button, then each truncated cell and each rounded cell that has a tooltip (NUM-12) |
  | Left, Right, Up, Down | Scroll the focused container |
  | Enter, Space | On a header: change the sort |

- **Screen reader:** each marker is hidden from screen readers and followed by its name as visually hidden text, "missing" and so on (NUM-11). Sorting announces "Sorted by Region, ascending" and copying announces "Table copied" through the status live region. Truncation is visual only, so screen readers read full values.
- **Contrast:** text on `--color-surface-base`, and on `--color-surface-subtle`, `--color-surface-hover` and `--color-surface-pressed` (header); markers `--color-text-secondary`; notice info pair.
- **Target size:** sort buttons cover the whole header cell.

**Don'ts.**
- Don't stripe rows or color headers with the accent.
- Don't color numbers by sign (COLOR-09).
- Don't truncate numbers (TYPE-06).
- Don't sort only the preview's rows.

**Rules and examples.**

**TABLE-01 — Truncation is visual only.** A truncated value MUST stay whole in the DOM, in copy and in its tooltip.
- **Good:** A 60-character customer name shows as "Northwind Traders International Holdi…", and copying the table gives the full name.
- **Bad:** The table receives values cut to 30 characters. *Why:* screen readers and copy get the wrong value, and two different names can become identical.

**TABLE-02 — Sort the whole result.** Sorting MUST apply to every row of the result, and the preview MUST then show the first rows of the sorted result.
- **Good:** Sorting a 12,480-row result by revenue shows the 10 largest regions overall in the preview.
- **Bad:** Sorting reorders only the 10 preview rows. *Why:* the user reads the "top 10" as the largest values when they are not.

**TABLE-03 — Say how much is shown.** Whenever a table shows fewer rows than the result has, it MUST say "Showing *n* of *N* rows".
- **Good:** "Showing 10 of 12,480 rows · Show all rows".
- **Bad:** A 10-row table with no count. *Why:* the user may take 10 rows for the whole result.

**TABLE-04 — The header stays in view.** The header row MUST stay visible while the table scrolls vertically inside its container.
- **Good:** Scrolling 200 rows down still shows "Revenue (USD)" above the numbers.
- **Bad:** The header scrolls away. *Why:* columns of numbers without their header and unit cannot be read (P5).

### 4.6 Chart card

**Purpose.** Shows a chart output in step detail and in the report. Charts are drawn in the browser as SVG from the data and a chart type, with the active theme's tokens (D-017). Every chart has its data as a table below it.

**Anatomy.**

```text
┌ Chart card ────────────────────────────────────────────────────┐
│ Monthly revenue by region                         [⧉] [⋯]      │
│ Step 4 · 3 series and Other · 2023-01 to 2024-12               │
│ Legend: ●── North   ■- - East   ▲··· South   ○ · · Other       │
│ Revenue (USD M)                                                │
│ 4 ┤                                         ●── North          │
│ 2 ┤         ■ - - - - - - - - - - - - - - - ■ - East           │
│   │                                         ▲··· South         │
│ 0 ┼──────────────────────────────────────── ○ · · Other        │
│    2023-01        2023-07        2024-01        2024-07        │
│ ▸ Show data (24 rows)                                          │
└────────────────────────────────────────────────────────────────┘
Tooltip on hover or focus:
┌ 2024-03 ───────────────┐
│ ● North     $3.42M     │
│ ■ East      $2.10M     │
│ ▲ South     $0.87M     │
│ ○ Other     $0.47M     │
└────────────────────────┘
```

**Tokens.**

| Part | Tokens |
|---|---|
| Card | `--color-surface-base`; `--border-width-default` border in `--color-border-subtle`; `--radius-container`; padding `--space-4` |
| Title, provenance | Title in section type, `--color-text-primary`; provenance in caption type, `--color-text-secondary`, "Step 4" as a link in `--color-accent-text` |
| Plot area | Height `--size-chart-plot`; background `--color-surface-base` (the only background chart marks sit on) |
| Gridlines | `--border-width-default` in `--color-border-subtle`; at the value ticks only, across the plot: horizontal, or vertical when the value axis is horizontal (horizontal bars); a scatter plot draws them at its vertical axis's ticks (D-059) |
| Axis lines | `--border-width-default` in `--color-border-default`; the value axis line only at zero |
| Tick labels | Caption type, `--color-text-secondary`, tabular figures |
| Axis titles, legend text, direct labels | Caption type, `--color-text-primary` (COLOR-13) |
| Series colors | `--color-data-cat-1` to `--color-data-cat-7`, `--color-data-other`, `--color-data-highlight`; sequential and diverging steps for magnitude (COLOR-14) |
| Lines | Width `--size-chart-line`; dash `--dash-series-1` to `--dash-series-7`, `--dash-series-other`; round joins |
| Markers | `--size-chart-marker` square box; shapes from the sprite (`marker-*`, §4.0.2); a ring of `--size-chart-gap` in `--color-surface-base` around each marker |
| Filled marks | Bars, stacked segments and heatmap cells separated by `--size-chart-gap` in `--color-surface-base`; square corners |
| Labels inside marks | `--color-data-label-dark` or `--color-data-label-light` by step (COLOR-16) |
| Crosshair | `--border-width-default` in `--color-border-default` |
| Tooltip | `--color-surface-raised`; `--shadow-overlay`; `--border-width-default` border in `--color-border-subtle`; `--radius-control`, as every tooltip (§4.0.4); up to `--size-tooltip` wide; padding `--space-2`; caption type; values in `--color-text-primary`, tabular figures; swatches are the series marker at `--size-chart-marker`; `--z-overlay` |
| Show data | Text button that opens a result table (§4.5) |

**Variants.** By chart type. The agent picks the type from what the question asks; no other types are drawn (D-044).

| Type | Used for | Second cue besides color | Limits |
|---|---|---|---|
| Bar (`bar`) | One measure across categories. Horizontal when category names are text; vertical for ordered categories. | Category labels on the axis | Starts at zero; at most 30 bars, the rest grouped into "Other" |
| Grouped bar (`grouped-bar`) | One measure across categories, split by up to 3 series | Bars in legend order within each group; the series marker above each bar | Up to 3 series |
| Stacked bar (`stacked-bar`) | Parts of a total across categories | Segments in legend order from the baseline; each segment's name as a direct label beside the last bar, outside the marks, in stack order (COLOR-16, D-062). Labels that do not fit beside their segment move apart; none is ever dropped, "Other" included | Up to 5 segments; totals labeled at the end |
| Line (`line`) | A measure over time | Dash pattern, a marker at the last point of each line, direct labels at line ends | Up to 7 series plus "Other" |
| Scatter (`scatter`) | Two measures against each other | Marker shape per series | Up to 5,000 points; above that, a heatmap of binned points |
| Histogram (`histogram`) | The distribution of one measure | Bin edges on the axis | One series; bins of equal width |
| Heatmap (`heatmap`) | A measure across two categories, or binned points | The value printed in each cell when the cell is wide enough for it; the scale legend | Sequential steps, or diverging around a named midpoint |

Series markers and dashes, in series order:

| Series | Color | Marker | Dash |
|---|---|---|---|
| 1 | `--color-data-cat-1` | `marker-circle` | `--dash-series-1` |
| 2 | `--color-data-cat-2` | `marker-square` | `--dash-series-2` |
| 3 | `--color-data-cat-3` | `marker-triangle-up` | `--dash-series-3` |
| 4 | `--color-data-cat-4` | `marker-diamond` | `--dash-series-4` |
| 5 | `--color-data-cat-5` | `marker-triangle-down` | `--dash-series-5` |
| 6 | `--color-data-cat-6` | `marker-plus` | `--dash-series-6` |
| 7 | `--color-data-cat-7` | `marker-cross` | `--dash-series-7` |
| Other | `--color-data-other` | `marker-ring` | `--dash-series-other` |

A highlighted series (COLOR-15) keeps its marker and dash and takes `--color-data-highlight`; every other series takes `--color-data-other` and keeps its own marker and dash.

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `running` | step | Reserved space of `--size-chart-plot` with the status indicator in its middle (LAYOUT-04) | "Running · 0:12" |
| `stale` | step | The chart stays; the outdated notice (§4.9) above it | "Outdated: step 2 changed. This chart will be replaced when step 4 reruns." |
| `point-active` | component | Crosshair (line) or the active mark's ring in `--color-text-primary` (bar, scatter, heatmap); on a stacked bar the whole bar is active and the ring goes around all its segments; tooltip | The tooltip's values; on a stacked bar, every segment and the total |
| `data-open` | component | "Show data" expanded into a result table below the plot | "Hide data (24 rows)": the row count stays |
| `no-points` | component | Axes without marks and one line in the plot's middle | "Nothing to plot: the result has no rows." |
| `focus-visible` | interaction | Focus outline around the plot's scroll container, clear of the axis labels (COLOR-06); the active point as in `point-active` | — |
| `hover` | interaction | `point-active` follows the pointer | — |

**Behavior.**
- **Series order:** series take colors, markers and dashes in the fixed order of COLOR-11; a filter never repaints the remaining series.
- **More than seven series:** the smallest go into "Other", or the chart becomes small multiples (COLOR-12).
- **Legend:** a legend above the plot whenever there are two or more series. Each entry is the series marker, for lines also a short segment of its dash, and the name.
- **Direct labels:** lines with four series or fewer also get their names at their ends, when the labels do not overlap; the legend stays.
- **Axes:** the value axis has 3 to 6 ticks at round values (1, 2 or 5 times a power of ten; when a step gives more than 6 ticks, the next larger step), one K, M or B notation (NUM-08), and its unit in the axis title (NUM-07). Bars start at zero. A line or scatter axis that does not start at zero says so in its lowest tick label.
- **Units:** the unit is the one the axis title names (NUM-07). Ticks and the data table's cells stay bare; the table names the unit in each value column's header ("North (USD M)", "Share (%)"). The tooltip, the announcement and the summary write each value with its unit, as prose does: "$3.42M", "38.4%", "768 orders".
- **Hover and focus:** a line chart's crosshair snaps to the nearest x value and the tooltip lists every series at it, in legend order. On a bar, one bar of a grouped bar, a scatter point or a heatmap cell, the tooltip shows that one mark. On a stacked bar the whole bar is active: the ring goes around all its segments, and the tooltip lists every segment in legend order, then the total. Tooltip values are exact (NUM-12).
- **Keyboard:** the plot is the chart's focus target, with the keys in Accessibility. It keeps the active mark in view: when the plot scrolls sideways (Width below), moving to a mark outside the visible part scrolls that mark into view. The tooltip follows the active mark.
- **Active mark:** moving it, by pointer or by key, changes only the crosshair, the ring and the tooltip. The plot is never redrawn or replaced for it, so focus and the screen reader's place stay where they are.
- **Copy:** "Copy" puts the chart's data on the clipboard as tab-separated text: the data table's header row, units included, then one line per row with the raw values, unformatted, with an ASCII minus and no K, M or B rounding (NUM-12). The "More" menu offers "Download SVG".
- **Width:** the plot fills the card's width. When the card is narrower than the chart's minimum layout (every tick label on one line), the plot scrolls sideways inside its card; the title, provenance, legend and data stay outside the scroll (LAYOUT-03).
- **Arrival:** a chart appears complete in its reserved space; nothing grows or draws in (MOTION-02).

**Content.**
- The title states what the chart shows. Where the chart answers the question, the title can state the answer: "North grew fastest in 2024".
- The provenance line: "Step 4 · 3 series and Other · 2023-01 to 2024-12". "Other" is a group, not a series: it is named, never counted.
- Axis titles carry units; dates follow NUM-09; tick values follow §3.4.

**Accessibility.**
- **Roles:** the SVG has `role="img"`, `aria-labelledby` the title and `aria-describedby` a text summary. The summary is generated in sentence case, with values and their units as in Units above, by one pattern per type:
  - **Line, grouped bar, stacked bar:** type, measure, x and its range, the series count, then the highest and lowest values: "Line chart of revenue (USD M) by month, 2023-01 to 2024-12, 3 series and Other. Highest: North, 2024-11, $4.21M. Lowest: South, 2023-02, $0.30M." A stacked bar gives its highest and lowest totals: "Highest total: 2024 Q4, $22.49M."
  - **Bar:** type, measure, the categories and their count, then the highest and lowest bar: "Bar chart of share of revenue (%) by channel, 5 bars. Highest: Online store, 38.4%. Lowest: Other, 6.6%." Categories without an order get no range; ordered ones, on a vertical bar chart, add it.
  - **Histogram:** type, measure, the bins and their range, then the highest and lowest bin: "Histogram of orders by order value (USD), 8 bins of 50 from 0 to 400. Highest: 100–150, 3,412 orders. Lowest: 350–400, 268 orders."
  - **Scatter:** both measures, the series and point counts, then each measure's range: "Scatter plot of order value (USD) against delivery time (days), 2 series, 44 points. Order value from $48.26 to $371.03; delivery time from 1 to 14 days."
  - **Heatmap:** measure, both categories and the cell count, then the highest and lowest cell: "Heatmap of orders by weekday and hour (UTC), 7 by 6 cells. Highest: Friday, 12–15, 768 orders. Lowest: Tuesday, 0–3, 38 orders."

  The data table under "Show data" is the full text equivalent.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Tab | Moves to "Copy", "More", the plot, then "Show data" |
  | Left, Right | Previous or next point along x. Scatter: the previous or next point of the active series, in x order. Heatmap: the previous or next cell in the row, without wrapping |
  | Up, Down | Previous or next series at the same x (line, grouped bar). Scatter: the point of the previous or next series nearest in x. Heatmap: the cell in the row above or below. Horizontal bar: the previous or next bar. Stacked bar, vertical bar and histogram: nothing |
  | Home, End | First or last point. Heatmap: first or last cell of the row |
  | Escape | Closes the tooltip |

  Arrow keys, Home and End never scroll the page while the plot has focus.
- **Screen reader:** a live region that belongs to the plot speaks only while the plot has focus. When the active mark changes, it reads the tooltip's heading, then the active series first, with each value and its unit:
  - Line, grouped bar: the x value and the active series: "2024-03, North $3.42M". Up and Down reach the other series.
  - Bar, histogram: the category or bin and the value: "Online store, 38.4%".
  - Stacked bar, where the whole bar is active: the category, every segment in legend order, then the total: "2024 Q1, North $9.87M, East $6.26M, South $2.41M, Other $1.37M, Total $19.91M".
  - Scatter: the series, then both values: "Online store, Delivery time 10 days, Order value $134.39".
  - Heatmap: the row and the column, then the value: "Friday, 12–15, 768 orders".
- **Contrast:** every series color, "Other" and the highlight reach 3:1 on `--color-surface-base` and on `--color-surface-raised` (tooltip swatches) in both themes, checked in §3.2.8. Series 1 and series 4 are close to 3:1 in the light theme (3.11:1 and 3.13:1), so their marks never go below `--size-chart-line` and `--size-chart-marker`, and their marker and dash are always drawn (CHART-01, CHART-02). Text uses text tokens only.
- **Target size:** a bar, a stacked bar or a heatmap cell is active anywhere on its rectangle, and a mark narrower or shorter than `--size-target-min` still has a hit area of at least `--size-target-min` in each direction, centered on it. A scatter point's hit area is at least `--size-target-min` across, larger than its marker. On a line chart the whole plot is the hit area, and the crosshair snaps to the nearest x value.

**Don'ts.**
- Don't draw pie, donut, 3D, area-only or dual-axis charts.
- Don't round bar ends.
- Don't put a value label on every point.
- Don't color legend text or labels with the series color.
- Don't animate marks in, or between filter states.
- Don't put chart marks on any surface other than `--color-surface-base`.

**Rules and examples.**

**CHART-01 — Every series keeps its second cue, always.** Every series MUST be drawn with the second cue that the Variants table gives its chart type, in every state, not only on hover. Where that cue is a marker (line, grouped bar, scatter), it MUST be the series' marker from the series table, and a line MUST also have its dash. Bar, stacked bar, histogram and heatmap charts carry their cue in labels, stack order, bin edges or printed values, as the Variants table says, and need no marker.
- **Good:** Three lines: series 1 solid with circles, series 2 long dashes with squares, series 3 dots with upward triangles, each named at its end.
- **Bad:** Three solid lines that differ only in color, with markers shown on hover. *Why:* in grayscale print and for color-blind readers the lines cannot be told apart, and light-theme series 1 and 4 are close to 3:1 against white (P3).

**CHART-02 — Marks are never thinner or smaller than the tokens.** Lines MUST be at least `--size-chart-line` wide and markers at least `--size-chart-marker`. Filled marks MUST be separated by `--size-chart-gap`.
- **Good:** A dense line chart with lines at `--size-chart-line` and markers at `--size-chart-marker`.
- **Bad:** 1 px lines to fit 7 series. *Why:* a 1 px line in a color at 3.11:1 is hard to see and its color hard to tell apart.

**CHART-03 — One value axis, and bars start at zero.** A chart MUST have one value axis. Bar charts MUST start at zero.
- **Good:** Revenue and order counts as two charts, one above the other, with aligned x axes.
- **Bad:** Revenue on a left axis and orders on a right axis. *Why:* where the two lines cross depends only on how the axes were scaled, and readers take it as meaningful.

**CHART-04 — Every chart has its data as a table.** Every chart MUST have a "Show data" control that shows its data as a result table (§4.5), and a generated text summary as its description.
- **Good:** "Show data (24 rows)" under a line chart of 3 series and Other opens a table of month, North, East, South and Other, each value column headed with its unit.
- **Bad:** A chart image with alt text "Chart". *Why:* screen-reader users get no data, and nobody can read exact values.

**CHART-05 — Only the listed chart types.** Charts MUST be one of the seven types in the Variants table, within its limits.
- **Good:** Share of revenue by channel as a horizontal bar chart sorted by value.
- **Bad:** The same shares as a pie chart. *Why:* people compare angles and areas far less accurately than lengths on a common baseline.

### 4.7 Error and fix display

**Purpose.** In step detail, shows what went wrong in a step, what the agent changed to fix it, and how it ended. For a step in `error`, it is where the user decides what to do. It is P2 (the agent's work is visible) for failures.

**Anatomy.**

```text
┌ Fix display ───────────────────────────────────────────────────┐
│ [icon-fixed] Fixed · after 1 retry · 4.8 s                     │
│ Column "order_date" had text values like "n/a", so it could    │
│ not be read as dates. The agent now skips them: 14 rows.       │
│ ▾ What changed (attempt 1 → attempt 2)                         │
│ ┌ diff ──────────────────────────────────────────────────────┐ │
│ │ − df["order_date"] = pd.to_datetime(df["order_date"])      │ │
│ │ + df["order_date"] = pd.to_datetime(df["order_date"],      │ │
│ │ +                                   errors="coerce")       │ │
│ └────────────────────────────────────────────────────────────┘ │
│ ▸ Error from attempt 1 (ValueError)                            │
└────────────────────────────────────────────────────────────────┘
State error:
┌ Fix display (error notice) ────────────────────────────────────┐
│ [icon-error] Error · 3 attempts                                │
│ The file has no column "region". Columns with similar names:   │
│ "Region_Name", "sales_region".                                 │
│ [Use "Region_Name"]  [Edit step]  [Retry]                      │
│ ▸ What changed (attempt 2 → attempt 3)                         │
│ ▸ Error from attempt 3 (KeyError)                              │
└────────────────────────────────────────────────────────────────┘
```

**Tokens.**

| Part | Tokens |
|---|---|
| Panel (`fixing`, `fixed`) | `--color-surface-base`; `--border-width-default` border in `--color-border-subtle`; `--radius-container`; padding `--space-4` |
| Panel (`error`) | Error notice: `--color-notice-error-bg`, title and icon `--color-notice-error-fg`, body `--color-text-primary` (COLOR-10) |
| Header | Status indicator (§4.0.1) in label type: `--color-step-fixing`, `--color-step-fixed` or `--color-step-error`; detail `--color-text-secondary` |
| Cause | Prose type, `--color-text-primary`; up to `--size-measure-prose` |
| Diff | `--color-surface-code`; code type; added lines `--color-diff-added-bg` with "+" in `--color-diff-added-fg`; removed lines `--color-diff-removed-bg` with "−" in `--color-diff-removed-fg`; syntax colors as in §4.4 |
| Disclosures | Text buttons with `icon-chevron-right` or `icon-chevron-down`; expand over `--motion-duration-expand` |
| Raw error | `--font-family-mono`, code type, `--color-text-primary` on `--color-surface-code`; scrolls in its own container |
| Actions | One primary (the agent's suggestion, when there is one), secondary "Edit step" and "Retry" (CONTROL-01) |

**Variants.** None. The display differs by step state, `fixing`, `fixed` and `error`, which are its states below (D-067). A step that never failed has no fix display.

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `fixing` | step | Panel with the fixing indicator; the cause of the last failure; the diff once the new attempt's code exists | "Fixing · attempt 2 of 3 · 0:31" |
| `fixed` | step | Panel with the fixed indicator; cause; "What changed" collapsed | "Fixed · after 1 retry · 4.8 s" |
| `error` | step | Error notice with the header, the cause and the actions shown; "What changed (attempt 2 → attempt 3)" and the raw error collapsed | "Error · 3 attempts" |
| `stale` | step | The panel of the earlier run stays, under the outdated notice (§4.9) | "Outdated: step 1 changed. This fix will be replaced when step 2 reruns." |
| `diff-open` | component | "What changed" expanded | "Hide what changed" |
| `trace-open` | component | The raw error expanded | "Hide error" |
| `hover` | interaction | On buttons and disclosures | — |
| `focus-visible` | interaction | On buttons, disclosures and the raw error's scroll container | — |

**Behavior.**
- **Attempts:** a step gets at most three attempts (D-035). Each failed attempt adds its cause; "What changed" compares the shown attempt with the one before it: "attempt 1 → attempt 2" for a step fixed on its second attempt, "attempt 2 → attempt 3" for a step in `error` after three. The attempt tabs of the code cell (§4.4) show each attempt in full.
- **`fixed`:** the cause and "What changed" stay available for as long as the step exists, also in the notebook (§4.8). The panel never disappears.
- **`error`:** the session moves to `needs-input` (§1.6.1) and the user gets the `needs-input` notification (NOTIFY-01). The panel offers:
  - **The agent's suggestion**, as the primary button, when the agent has one, such as "Use "Region_Name"". It edits the step and reruns it after the rerun preview (STEP-03).
  - **"Edit step"**, which opens the code cell's editor (§4.4).
  - **"Retry"**, which runs the step again with a new count of three attempts.
  - The question input, where the user can also answer in words.
- **Raw error:** the exception type is in the disclosure's label. The full traceback is inside, collapsed by default, never cut.

**Content.**
- **The header** is the status indicator, word for word (STATUS-02): "Fixing · attempt 2 of 3 · 0:31", "Fixed · after 1 retry · 4.8 s", "Error · 3 attempts". Anything longer, such as who made the fix, belongs in the cause below it.
- **The cause** comes first, below the header, in plain language: what failed, in which column or value, and what the agent did. It names columns and values in quotes.
- **The raw error** comes second, unchanged.
- **Never blame the user or the file:** "Column "order_date" has text values like "n/a"", not "Your file is broken".
- Counts follow §3.4: "14 rows".

**Accessibility.**
- **Roles:** the `fixing` and `fixed` panel is a `region` named by its header. The header's status indicator has the accessible name of §4.0.1, word for word: "Fixing, attempt 2 of 3", "Fixed by the agent after 1 retry; code changed", "Error after 3 attempts; needs your input". The `error` panel is a notice; it is announced by the `needs-input` notification, not by itself. Disclosures are `<button aria-expanded>`. The diff is a table of lines whose first cell is the "+" or "−" marker, with a visually hidden "added" or "removed".
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Tab | Moves through actions, disclosures and the raw error's container |
  | Enter, Space | Activates the focused action or disclosure |

- **Screen reader:** "Step 2 fixed by the agent after 1 retry" is announced once through the status live region (STATUS-03). Diff lines are read with "added" or "removed" before the code.
- **Contrast:** step state colors on `--color-surface-base`; `--color-notice-error-fg`, `--color-text-primary` and the header's detail in `--color-text-secondary` on `--color-notice-error-bg`; diff markers and syntax colors on both diff backgrounds (COLOR-17); all checked in §3.2.8.
- **Target size:** buttons at least `--size-control` high.

**Don'ts.**
- Don't hide a fix once a step is `fixed`.
- Don't show the raw traceback first or as the only explanation.
- Don't show a diff by color alone.
- Don't offer more than one primary action.

**Rules and examples.**

**FIX-01 — A fix is always visible.** A `fixed` step MUST show that it was fixed, the cause, and what changed, in step detail and in the notebook. The step list shows the fixed state (§4.3).
- **Good:** "Fixed · after 1 retry · 4.8 s" above the outputs, the cause below it, and "What changed" one click away.
- **Bad:** A fixed step shown as `done`, with only the final code. *Why:* the user cannot tell that the agent changed how data was handled, here by skipping 14 rows (P2).

**FIX-02 — Plain cause first, raw error second.** The display MUST start with the cause in plain language and keep the raw error, unchanged, in a disclosure.
- **Good:** "Column "region" does not exist. Columns with similar names: "Region_Name", "sales_region"." with "Error from attempt 3 (KeyError)" collapsed below.
- **Bad:** A 40-line traceback as the first thing in step detail. *Why:* most users cannot read it, and the cause is buried in its last line.

**FIX-03 — Show the attempt count.** The fixing, fixed and error displays MUST say which attempt and of how many, in the status indicator's detail (§4.0.1): "attempt 2 of 3", "after 1 retry", "3 attempts".
- **Good:** "Fixing · attempt 3 of 3 · 0:08".
- **Bad:** "Retrying…" with no count. *Why:* the user cannot tell whether to wait or step in.

**FIX-04 — An error offers a way forward.** An `error` display MUST offer "Edit step" and "Retry", and the agent's suggestion as the primary action when it has one.
- **Good:** "Use "Region_Name"" as the primary button, "Edit step" and "Retry" beside it.
- **Bad:** "Step failed." with no actions. *Why:* the run is blocked and the user has to guess what to do next.

### 4.8 Export dialog and report

**Purpose.** The export dialog (S4) produces the notebook (`.ipynb`) and the report (`.html`). The report is one self-contained HTML file for people who do not use the app (D-038); S3 shows the same report inside the app.

**Anatomy.**

```text
┌ Export (dialog) ───────────────────────────────────────────────┐
│ Export                                                  [×]    │
│ [✓] Notebook (.ipynb)                                          │
│     Code, outputs and explanations. Opens in Jupyter.          │
│ [✓] Report (.html)                                             │
│     One file to share. Print it from the browser for a PDF.    │
│ File name: [Quarterly revenue analysis        ]                │
│ ┌ Warning ───────────────────────────────────────────────────┐ │
│ │ 2 steps are not finished: step 5 (Error), step 6           │ │
│ │ (Cancelled). The report leaves them out; the notebook      │ │
│ │ marks them.                                                │ │
│ └────────────────────────────────────────────────────────────┘ │
│                                      [Cancel] [Export]         │
└────────────────────────────────────────────────────────────────┘
Report (S3 and the exported file):
┌ Report ────────────────────────────────────────────────────────┐
│ Contents │ Quarterly revenue analysis          (title)         │
│ (outline)│ sales_2024.csv · 12,480 rows · Dec 17, 2026         │
│          │ Answer: North grew fastest in 2024 (+42.3%).        │
│          │ 1. Which region grew fastest? (heading)             │
│          │    explanation · chart · ▸ Data                     │
│          │ Method: steps, states and fixes                     │
└────────────────────────────────────────────────────────────────┘
```

**Tokens.**

| Part | Tokens |
|---|---|
| Dialog | Dialog in §4.0.4: `--color-surface-raised`, `--shadow-dialog`, `--color-scrim`, `--size-dialog`, `--radius-container`, `--z-dialog`; title in section type |
| Options | Checkboxes (§4.0.4); option label in label type; description in caption type, `--color-text-secondary`; gap `--space-4` between options |
| File name | Text input (§4.0.4) |
| Unfinished steps | Warning notice: `--color-notice-warning-bg`, `--color-notice-warning-fg`, `--color-text-primary` |
| Report page | `--color-surface-base`; body up to `--size-report-body`; outline `--size-region-outline` on `--color-surface-subtle` from `--breakpoint-two-column` |
| Report text | Title in title type; question headings in heading type; section titles in section type; paragraphs in prose type up to `--size-measure-prose`; the answer's key figure in figure type |
| Report space | `--space-7` above each question; `--space-5` between outputs |
| Report figures | Charts as static chart cards (§4.6): the SVG with its title, provenance, legend, generated summary and "Show data" table, with no Copy, More, tooltip or keyboard navigation, the same in S3 as in the file, which has no script. Result tables (§4.5) in their `report` variant |

**Variants.**
- **Dialog** (`dialog`), over S2 or S3.
- **Report in the app** (`report`; S3), with the outline.
- **Exported report** (`exported`), the same page as one file. It embeds `tokens.css`, follows the reader's light or dark preference, and has no scripts. Each chart is a static SVG with its summary, and its data is in a `<details>` element (D-038).
- **Printed report** (`printed`): the print stylesheet forces the light theme, keeps figures and table rows from splitting across pages, and repeats table headers.

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `exporting` | component | The Export button shows "Exporting…" and is disabled; the dialog stays open | "Exporting…" |
| `export-error` | component | Error notice at the top of the dialog; choices kept | "The report could not be created: …. Try again." |
| `disabled` | interaction | Export disabled when no file type is checked | "Choose at least one file" |
| `focus-visible` | interaction | On checkboxes, input and buttons | — |
| `working` | session | Export is available during a run; running and pending steps are listed as not finished | "3 steps are not finished: step 5 (Running), …" |

**Behavior.**
- **Opening:** export opens from the app bar's "Export" button on S2 and S3. Both file types are checked the first time; the dialog remembers the last choice.
- **File name:** prefilled with the session name; characters that file systems do not allow are replaced with "-". The extension is added per file.
- **Unfinished steps:** when any step is not `done` or `fixed`, the dialog lists them in a warning notice before the user exports (F5). Export still works.
- **Export:** creates the chosen files and starts the downloads. The dialog closes when the files are ready, and a toast confirms "Exported 2 files" (§4.9). On failure the dialog stays open with an error notice (`export-error`).
- **The notebook:** one Markdown cell with the step's explanation and one code cell per step, with outputs. A fixed step has its final code, and its fix in the Markdown cell. A step that did not finish has a Markdown note: "This step did not finish: Error after 3 attempts."
- **The report:** a title, a line with the file, its size and the date, the answer to each question with its key figure, then per question its explanations, charts and tables in step order. A "Method" section lists every step with its state, and every fix in one sentence. Steps that did not finish appear only in "Method".
- **Narrow screens:** below `--breakpoint-two-column` the outline becomes a "Contents" disclosure above the body. From 360 CSS px everything reflows except charts and tables, which scroll sideways inside their figures (EXPORT-04).
- **PDF:** the dialog says to print the report from the browser; there is no separate PDF export (D-038).

**Content.**
- Option descriptions as in the anatomy.
- The report's title is the session name. Its date is the export date, written as in NUM-09 prose: "Dec 17, 2026".
- Numbers, units and markers follow §3.4 exactly as in the app.

**Accessibility.**
- **Roles:** the dialog is `role="dialog"` with `aria-modal="true"`, labelled by its title. It traps focus, closes with Escape, and returns focus to the Export button. The report uses `<main>`, one `<h1>`, `<h2>` per question and `<h3>` per section; the outline is a `<nav>` named "Contents"; charts and tables as in §4.5 and §4.6.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Tab, Shift+Tab | Move through the dialog's controls; focus stays inside the dialog |
  | Space | Toggles the focused checkbox |
  | Enter | Exports, when the focus is not on Cancel |
  | Escape | Closes the dialog without exporting |

- **Screen reader:** "Exporting" and "Exported 2 files" are announced through the status live region. The exported report has `lang="en"` and a `<title>`.
- **Contrast:** dialog text on `--color-surface-raised`; warning notice pair; checkbox boundary `--color-border-default` on `--color-surface-raised` and checked fill (both checked in §3.2.8). The rows of options do not change background on hover (CONTROL-03).
- **Target size:** each checkbox's hit area includes its label.

**Don'ts.**
- Don't block export because steps are unfinished.
- Don't link to external files, fonts or scripts from the report.
- Don't use raster images for charts in the report.
- Don't add a separate PDF export.

**Rules and examples.**

**EXPORT-01 — Unfinished steps are listed before export.** When any step is not `done` or `fixed`, the dialog MUST list each one with its state before the user exports.
- **Good:** "2 steps are not finished: step 5 (Error), step 6 (Cancelled). The report leaves them out; the notebook marks them."
- **Bad:** The report exports silently without step 5's chart. *Why:* the user shares a report that is missing a result they expect.

**EXPORT-02 — The report needs nothing else.** The exported HTML file MUST contain every style, chart and table it shows, and MUST NOT load files, fonts or scripts.
- **Good:** The file opens offline from an email attachment and shows every chart.
- **Bad:** Charts loaded from a link to the app. *Why:* the report breaks when the session is deleted or the reader is offline.

**EXPORT-03 — Grayscale print keeps every series apart.** Printed charts MUST keep their markers, dashes and direct labels (CHART-01), and the print stylesheet MUST force the light theme.
- **Good:** A printed line chart on a grayscale printer: three lines told apart by dash, marker and end label.
- **Bad:** The dark theme printed, or lines told apart only by color. *Why:* a dark background wastes ink, and colors become similar grays.

**EXPORT-04 — Readable from 360 CSS px.** At 360 CSS px, the report's text MUST reflow into one column; charts and tables MAY scroll sideways inside their figures, and their titles and summaries MUST stay outside the scroll.
- **Good:** On a phone, the answer and explanations read top to bottom; a wide table scrolls inside its frame.
- **Bad:** The whole report is a fixed 960 px page that the phone shrinks. *Why:* text becomes too small to read without zooming (WCAG 1.4.10).

### 4.9 Notifications

**Purpose.** Tells the user about something that needs them or that happened. Four kinds, from most to least lasting (D-046):

| Kind | Where | Lasts | Used for |
|---|---|---|---|
| Inline notice | In the region it concerns | Until the cause is gone | Facts about that region: an outdated result, unfinished steps, an upload error |
| `needs-input` notification | Agent status region, under the session label | Until the session leaves `needs-input` | A step that needs the user (the only interrupting notification) |
| Toast | Bottom corner of the window | `--time-toast`, paused while hovered or focused | Confirming the user's own action, such as an export |
| Tab title | The browser tab | While the tab is hidden | `needs-input` and a finished run, for a user who is in another tab |

**Anatomy.**

```text
Inline notice:
┌─────────────────────────────────────────────────────────────┐
│ [icon] Level word ("Warning: "), then the title              │
│        Body text.                         [Action] [×]       │
└─────────────────────────────────────────────────────────────┘
needs-input notification (agent status region):
┌─────────────────────────────────────────────────────────────┐
│ [icon-needs-input] Step 5 needs your input                   │
│ Column "date" has two formats. Choose one to continue.       │
│ [Go to step 5]                                               │
└─────────────────────────────────────────────────────────────┘
Toast:                         ┌──────────────────────────────┐
                               │ [icon-done] Exported 2 files │
                               │                         [×]  │
                               └──────────────────────────────┘
Tab title: "Needs input · Quarterly revenue analysis"
```

**Tokens.**

| Part | Tokens |
|---|---|
| Inline notice | `--color-notice-{level}-bg`; icon and title `--color-notice-{level}-fg`; body `--color-text-primary`; `--radius-container`; padding `--space-3` block, `--space-4` inline; gap `--space-2` between icon and text |
| `needs-input` notification | Warning notice tokens: `--color-notice-warning-bg`, `--color-notice-warning-fg`, `--color-text-primary`; "Go to step" secondary button |
| Toast | `--color-surface-raised`; `--shadow-overlay`; `--border-width-default` border in `--color-border-subtle`; `--radius-container`; up to `--size-toast` wide; padding `--space-3`; `--z-toast`; `--space-4` from the window's bottom and inline-end edges; icon in the level's `--color-notice-{level}-fg` |
| Motion | Toasts enter over `--motion-duration-enter`, `--motion-easing-enter`, and leave over `--motion-duration-exit`, `--motion-easing-exit` |
| Timing | `--time-toast` |

**Variants.** Inline notices by level: `info`, `success`, `warning` and `error`, with the icons and words in §4.0.1. Toasts (`toast`) are info or success only.

**States.**

| State | Kind | Visual | Text |
|---|---|---|---|
| `needs-input` | session | The `needs-input` notification in agent status; the tab title while hidden | "Step 5 needs your input" |
| `complete` | session | Tab title while hidden | "Done · Quarterly revenue analysis" |
| `toast-held` | component | A hovered or focused toast stays; its timer stops | — |
| `dismissed` | component | A notice the user closed; it returns only if its cause comes back | — |
| `hover` | interaction | On close buttons and actions | — |
| `focus-visible` | interaction | On close buttons and actions | — |

**Behavior.**
- **Inline notices** appear and disappear with their cause. Only info and success notices have a close button; warning and error notices stay until fixed.
- **The outdated notice** is the one notice for a `stale` step (STEP-04), defined here for every component. It is an inline info notice in step detail, directly above each output that the rerun will replace: a table, a chart or a fix display. Its title follows one pattern, naming the step that changed, the output and the step that will rerun: "Outdated: step 2 changed. This chart will be replaced when step 4 reruns." It has no close button and goes when the rerun replaces the output. The step list shows the same state as "Outdated · will rerun" in the step's status line (§4.3).
- **The `needs-input` notification** appears when the session enters `needs-input` and disappears when it leaves. "Go to step 5" opens that step and moves focus to its fix display. It does not move focus by itself.
- **Toasts:** at most three at once; the newest at the bottom; when a fourth arrives, the oldest closes. A toast closes after `--time-toast`, counted only while it is neither hovered nor focused, or with its close button. Below `--breakpoint-two-column`, toasts span the window less `--space-4` on each side.
- **Tab title:** while the tab is hidden, the title becomes "Needs input · {session}" or "Done · {session}"; it returns to the session name when the tab is shown.
- **Not in the first version:** browser system notifications and sound (D-046).

**Content.**
- Titles say what happened, in one line: "Report exported", "Step 5 needs your input".
- **The level word** starts every notice title (COLOR-10): as visible words when the title begins with them, such as the fix display's "Error · 3 attempts", and otherwise as visually hidden text, "Warning: " before "2 steps are not finished". The icon stays hidden from screen readers. After the level word, the title begins with the problem.
- Bodies say what to do next when there is something to do.

**Accessibility.**
- **Roles:**
  - **Inline error notice** caused by the user's own action: `role="alert"`.
  - **Other inline notices:** static content; one that appears without a user action is announced through the status live region.
  - **The `needs-input` notification:** `role="alert"`, announced once when it appears.
  - **Toasts:** a container with `role="status"`. They never take focus.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Tab | Reaches each notice's actions and close button in reading order; toasts come last in the page's tab order |
  | Escape | When focus is in a toast: closes it |
  | Enter, Space | Activates the focused action |

- **Screen reader:** each notification is announced once. Toast text never appears only in the toast: the result it confirms is visible elsewhere (TIME-01).
- **Contrast:** each `--color-notice-{level}-fg` and `--color-text-primary` on its `--color-notice-{level}-bg`; toast text on `--color-surface-raised`; all checked in §3.2.8.
- **Target size:** close buttons are icon buttons with a hit area of at least `--size-target-min`.

**Don'ts.**
- Don't toast per step or per state change.
- Don't put actions only in toasts.
- Don't stack notices over data.
- Don't use a warning or error color for anything that is not a warning or error (COLOR-09).

**Rules and examples.**

**NOTIFY-01 — `needs-input` is the one interruption.** Only the `needs-input` notification MUST be announced as an alert and persist until handled. Everything else MUST be inline or a toast.
- **Good:** Step 5 fails three times: the warning notification appears in agent status, is announced once, and stays until the user acts.
- **Bad:** A modal dialog "Step 5 failed" over step detail. *Why:* it blocks the results the user needs to decide what to do.

**NOTIFY-02 — Toasts confirm; they never inform alone.** A toast MUST only confirm a user's own action whose result is visible elsewhere, and its timer MUST stop while it is hovered or focused.
- **Good:** "Exported 2 files" after Export; the files are in the browser's downloads.
- **Bad:** A toast "Step 4 was fixed by the agent". *Why:* a fix is a fact about the step that belongs in the step (FIX-01), and the toast disappears before a slow reader sees it.

**NOTIFY-03 — Tell a user who is away, quietly.** While the tab is hidden, the tab title MUST show "Needs input" or "Done" before the session name, and MUST return to the session name when the tab is shown.
- **Good:** The user in another tab sees "Needs input · Quarterly revenue analysis" in the tab strip.
- **Bad:** A blinking tab title. *Why:* repeated change draws the eye away from the user's other work, and flashing is limited by WCAG 2.3.1.

### 4.10 Agent presence

**Purpose.** The agent status region on S1 and S2 (§1.4, D-041). It always shows the session state in words, with progress during a run, and the 3D agent character that mirrors the state. The character follows §3.8.1 exactly; this entry adds its place, its clips and what its asset must provide.

**Anatomy.**

```text
From --breakpoint-two-column:
┌ Agent status ──────────────────────────────────────────┐
│ ┌────────┐ [icon-running] Running step 3 of 7          │
│ │ char-  │ Compute revenue by region · 0:12            │
│ │ acter  │ ▬▬▬▬▬▬▬▬▬▬▬░░░░░░░░░░░ 3 of 7               │
│ └────────┘                                   [❚❚]      │
└────────────────────────────────────────────────────────┘
Below --breakpoint-two-column (no character):
┌ Agent status ──────────────────────────────────────────┐
│ [icon-running] Running step 3 of 7 · 0:12       [❚❚]   │
│ ▬▬▬▬▬▬▬▬▬▬▬░░░░░░░░░░░                                 │
└────────────────────────────────────────────────────────┘
```

**Tokens.**

| Part | Tokens |
|---|---|
| Region | `--color-surface-subtle`; padding `--space-4`; divider below in `--color-border-subtle` |
| Character box | `--size-character` square; gap `--space-3` to the text |
| Session label | Status indicator (§4.0.1) in label type, `--color-session-{state}` |
| Caption | Caption type, `--color-text-secondary`, tabular figures |
| Progress bar | Height `--size-progress`; track `--color-border-subtle`; fill `--color-session-reading-file` while reading, `--color-session-working` during a run; value change over `--motion-duration-state`, `--motion-easing-standard` |
| Pause control | Icon button (§4.0.4) with `icon-pause`, or `icon-play` while paused. While on, the selection look of COLOR-07: `--color-selection-bg` and a `--border-width-indicator` bar in `--color-selection-indicator` on its leading edge |
| Character motion | `--motion-duration-character-blend`, `--motion-easing-standard`, `--motion-duration-character-idle`, `--motion-character-fps-max` |

**Variants.** With the character (`character`, from `--breakpoint-two-column`) and compact (`compact`, below it, without the character).

**States.** Each session state, with its label, caption and clip. The clips' movement is in §3.8.1.

| State | Kind | Visual | Text |
|---|---|---|---|
| `empty` | session | Clip `empty` (still); no caption | "Add a file to start" |
| `reading-file` | session | Clip `reading-file` (loop); progress bar of the file read | "Reading file… · 45%" |
| `ready` | session | Clip `ready` (one-shot); caption with the file's size | "Ready" · "12,480 rows · 24 columns" |
| `planning` | session | Clip `planning` (loop) | "Planning… · 0:04" |
| `working` | session | Clip `working` (loop); caption with the step title and elapsed time; progress bar of steps | "Running step 3 of 7" · "Compute revenue by region · 0:12" |
| `needs-input` | session | Clip `needs-input` (one-shot); the `needs-input` notification below (§4.9) | "Step 5 needs your input" |
| `complete` | session | Clip `complete` (one-shot); caption with steps and total time | "Done" · "7 steps · 2:41" |
| `stopped` | session | Clip `stopped` (one-shot) | "Stopped at step 4" |
| `motion-paused` | component | The still image of the state; step progress bars static; elapsed times in whole minutes (D-043); the pause button pressed | "Running step 3 of 7" · "Compute revenue by region · 2 min" |
| `hover` | interaction | On the pause button | — |
| `focus-visible` | interaction | On the pause button | — |
| `pressed` | interaction | The pause button while motion is paused: `aria-pressed="true"` and the selection look (§1.6.3, COLOR-07), kept until it is pressed again | — |

**Behavior.**
- **Label:** the session label's icon and words crossfade to the new state over `--motion-duration-state`, `--motion-easing-standard`, as every status indicator does (§4.0.1); the character blends to the new clip over `--motion-duration-character-blend`, interrupting the current clip.
- **Loading the character:**
  - The still image of the current state shows first.
  - The model loads after the page is usable and replaces the still image once ready.
  - If loading fails or WebGL is not available, the still image stays. Nothing tells the user, because nothing is lost.
- **Pause control:** one button pauses all motion in the app (MOTION-05):
  - the character holds its state's still image;
  - step progress bars show their static substitute;
  - elapsed-time counters change to whole minutes, updated once a minute (D-043).

  The choice is kept on the device for later sessions.
- **When the character stops:** rendering stops while the tab is hidden, while paused and under reduced motion (§3.8.1).
- **Below `--breakpoint-two-column`:** the character is not loaded or rendered. The compact row keeps the label, the caption and the progress bar, and in `needs-input` the `needs-input` notification with "Go to step 5" below it (§4.9). The caption moves onto the label's line after " · " and leaves out the step title, which the step list shows:
  - `empty`, `needs-input`, `stopped`: the label alone.
  - `reading-file`: "Reading file… · 45%", with the progress bar.
  - `ready`: "Ready · 12,480 rows · 24 columns".
  - `planning`: "Planning… · 0:04".
  - `working`: "Running step 3 of 7 · 0:12", with the progress bar; "Running step 3 of 7 · 2 min" while motion is paused.
  - `complete`: "Done · 7 steps · 2:41".
- **Until the asset exists:** the product shows the text alone, with the label, caption and progress and no character box, placeholder or empty space. MOTION-08 applies from the day the still images are delivered (D-065).

**Content.** Labels and captions as in §4.0.1 and the table above. The character never shows text, numbers or a speech bubble.

**Character asset.** Built in the data agent project to this specification (D-048). The asset is delivered as one model file and 24 still images.

| Item | Requirement |
|---|---|
| Format | glTF 2.0 binary (`.glb`), one file, named `agent.glb`. No extensions that need a decoder (no Draco or meshopt compression, no KTX2 textures). |
| Budget | At most 1 MB, 10,000 triangles, 1 material, 1 texture of at most 512 × 512 px, 32 joints. |
| Clips | Eight animations named exactly `empty`, `reading-file`, `ready`, `planning`, `working`, `needs-input`, `complete`, `stopped`, as in the clip table below. Sampled at the render cap, `--motion-character-fps-max` frames per second. |
| Camera | A camera named `status-camera` with a square view. In every frame of every clip, the model stays inside that view, including the movement allowed by §3.8.1 (±4% of the box, ±5° of rotation). |
| Movement | Within §3.8.1: no squash, stretch, bounce or jump; no change in brightness more than 3 times per second; no emissive flashing. |
| Look | Reads against `--color-surface-subtle` in both themes. No text, numbers, logos or brand marks. |
| Still images | For each state, the poster pose as PNG with a transparent background, square, at 1×, 2× and 3× the `--size-character` box, named `agent-{state}-{size}.png` with the size in pixels, such as `agent-working-128.png` for 2×. |

| Clip | Kind | Length | Poster pose |
|---|---|---|---|
| `empty` | Still | One frame | That frame |
| `reading-file` | Loop | At least `--motion-duration-character-idle`; first and last frame identical | First frame |
| `ready` | One-shot | At most 1.5 s | Last frame |
| `planning` | Loop | At least `--motion-duration-character-idle`; first and last frame identical | First frame |
| `working` | Loop | At least `--motion-duration-character-idle`; first and last frame identical | First frame |
| `needs-input` | One-shot | At most 1.5 s | Last frame |
| `complete` | One-shot | At most 1.5 s | Last frame |
| `stopped` | One-shot | At most 1.5 s | Last frame |

A delivery that breaks any item is not shipped: the app shows the still images until a corrected file arrives.

**Accessibility.**
- **Roles:** the region is a `region` named "Agent status". The character's canvas and still image are `aria-hidden="true"` (§3.8.1). The progress bar is a `progressbar` with `aria-valuenow` and `aria-valuemax` set to the step count, and `aria-valuetext` such as "Step 3 of 7". The pause button has `aria-label="Pause motion"` and `aria-pressed`.
- **Keyboard:**

  | Key | Action |
  |---|---|
  | Tab | Reaches the pause button and, in `needs-input`, "Go to step" |
  | Enter, Space | Toggles the pause button |

- **Screen reader:** the label and caption are plain text, not a live region; state changes are announced once by the status live region (STATUS-03). The label's accessible name is the one in §4.0.1, word for word, such as "Reading file, 45 percent" or "Ready for a question"; a caption that only repeats it, such as "45%", is hidden from screen readers.
- **Contrast:** session state colors and `--color-text-secondary` on `--color-surface-subtle`, which also covers the progress fill (state colors reach 4.5:1 on that surface, §3.2.8).
- **Target size:** the pause button's hit area is at least `--size-target-min`.

**Don'ts.**
- Don't put information only in the character.
- Don't make the character react to pointer, clicks or single steps (MOTION-06).
- Don't show a spinner or empty box while the model loads.
- Don't play sound.

**Rules and examples.**

**AGENT-01 — Words always; the character only adds.** The session label MUST be visible at every width and in every state. The character MUST be `aria-hidden` and carry no information that the label lacks.
- **Good:** At 320 px, the compact row shows "Running step 3 of 7 · 0:12" without the character.
- **Bad:** The character's raised hand as the only sign of `needs-input`. *Why:* screen-reader users and users who paused motion miss it (P3, P4).

**AGENT-02 — One pause for all motion.** The pause control MUST stop the character, every progress loop, and slow elapsed-time counters to whole minutes, and MUST be remembered on the device.
- **Good:** After pressing pause, the character holds its still pose and "0:12" becomes "1 min" until resumed.
- **Bad:** A pause button that stops only the character. *Why:* progress loops and second-by-second counters still move, which WCAG 2.2.2 also covers.

**AGENT-03 — The character is not shown below the two-column breakpoint.** Below `--breakpoint-two-column`, the character MUST NOT be loaded or rendered.
- **Good:** On a 390 px phone, agent status is one row of text and a progress bar.
- **Bad:** A 64 px character above the tabs on a phone. *Why:* it takes height from the data, adds nothing the label does not say, and costs a download on a mobile connection.

**AGENT-04 — The asset meets its specification before it ships.** The character asset MUST meet every item of the character asset tables; a delivery that does not MUST NOT ship, and the app shows the still images instead.
- **Good:** A delivered `working` loop shorter than `--motion-duration-character-idle` is sent back; the app keeps the `working` still image in the meantime.
- **Bad:** A 3 MB model with a 4 s loop shipped "for now". *Why:* the short loop repeats too often to stay calm (§3.8.1), and the file slows the first screen.

---

## 5. Preview page

`preview.html`, at the repository root, renders every token of §3 and every component state of §4 on one page, in both themes, so that this document can be checked against something you can see. It is a sheet of samples, not the product: nothing on it analyses data. All sample data is fictional.

### 5.1 Opening the page

- **Open it from the folder.** Open `preview.html` in a browser straight from the repository folder, by double-click or the browser's "Open File". No server, build or network is needed.
- **One external file.** The page loads `tokens.css` by relative path and nothing else; keep the two files side by side. All other CSS, the icon sprite of §4.0.2 and one script, plus JSON data blocks for the charts, are inline. There are no external URLs, fonts, images or libraries; text uses the system fonts of `--font-family-ui` and `--font-family-mono`.
- **Theme.** The "Theme" control at the top chooses System, Light or Dark. System, the default, removes `data-theme` from `<html>` and follows the device; Light and Dark set it (TOKEN-02). The choice is not kept: every load starts at System (D-061).
- **Reduced motion.** The page follows the device's `prefers-reduced-motion` setting; it has no control of its own for it.

### 5.2 What the page follows

The page is built by the rules it shows.

- **Tokens only.** Every color, font size, space, radius, shadow, duration and easing is a §3 token (U2), and no `--color-tone-*` token is used (TOKEN-01). The page's CSS, in its `<style>` element and its `style` attributes, has no color literals; `transparent` and `currentColor` are keywords, not colors. Media queries use the breakpoint values of LAYOUT-02. Every other number is in this table:

| Value | Properties | Why |
|---|---|---|
| `0` | any | Zero needs no unit and no token. |
| `1px`, `-1px` | `width`, `height`, `margin` | The box that keeps visually hidden text readable to screen readers. |
| `100vh` | `min-height`, `max-height` | Keeps the contents list within the window. |
| `100%` | `width`, `max-width`, `grid-template-columns`, `transform` | The full size of the container or the element. |
| `1fr` | `grid-template-columns`, `grid-template-rows` | A grid track that takes the space left; a disclosure expands from `0fr` to `1fr` (§3.8). |
| `1` | `flex`, `grid-area`, `opacity`, `filter`, `transform` | One: the item that grows, the first grid line, fully opaque, fully gray in the grayscale samples, full scale. |
| `2` | `-webkit-line-clamp`, `grid-column`, `min-height`, `max-height` | Two lines before truncation (TYPE-06), the second grid line, and a padding or border counted twice in a height. |
| `3`, `10` | `min-height`, `max-height` | The question field grows from 3 to 10 lines (§4.2). |
| `-1` | `margin`, `margin-inline-end`, `outline-offset` | `calc(-1 * var(…))` turns a token inward or outward: the inside focus outline (COLOR-06), and the "…" of a right-aligned header, which hangs in the cell's padding (§4.5). |
| `0.3`, `-30%`, `-200%` | `transform` | The indeterminate progress bar's moving segment, 30% of the track (MOTION-04); the skip link waiting above the page until it has focus. |
| `90deg` | `transform` | A disclosure's chevron turns to point down. |
| any number from `0` to `1` | `--value` | A progress sample's value, as a fraction of the track. |

- **Page properties.** Four custom properties are declared on the page, not in `tokens.css`, and each takes its value from a token or from a sample's data: `--series-color` and `--series-dash`, a series' color and dash, set by the `series-*` classes from the §4.6 series table; `--progress-color`, a progress bar's state color; and `--value`, a progress sample's value.
- **Layout tokens on the page.** The sample sheet borrows layout tokens to size its own frame. These are page uses, not new roles; product code uses each token only for its §3.5 role.
  - `--size-region-outline`: the contents column, the icon gallery's cells and the menu's minimum width.
  - `--size-region-side`: the sample columns.
  - `--size-region-detail-min`: the step-detail samples.
  - `--size-app-bar`: the popover sample's height.
  - The breakpoint tokens: the widths of the layout mocks.
  - `--space-7` and `--space-2`: the progress and motion bars.
- **Structure.** Landmarks: a header (`banner`) with the title and the theme control, a "Contents" navigation (`navigation`), the main content (`main`) and a footer (`contentinfo`). Headings run in order from one `h1`: the four parts are `h2`, each token group and each §4 entry is `h3`, and their subgroups are `h4`.
- **Keyboard.** A skip link leads to the main content. Every control is a native element or follows the keyboard map of its §4 entry. Focus is always visible (COLOR-06); where a scroll container or a box that clips would cut the outline off, it is drawn inside the element's edge (D-060).
- **Reflow.** At 320 CSS px the page does not scroll sideways; wide tables, code, charts and layout drawings scroll inside their own focusable containers (LAYOUT-03).
- **Motion.** Only a few things move without a Play button, each over its motion token: disclosures expand and collapse, the Timing toast enters and leaves, and hover and pressed backgrounds fade. The motion samples move only when you press their Play buttons, and nothing loops until you press "Play loops" (MOTION-04). While the device asks for reduced motion, every duration is `0ms`, so samples change at once and the loop button is off with a note saying why (MOTION-03). Loops stop while the tab is hidden.

### 5.3 How the page is organized

After the header and the contents list, the main content has four parts, in the order of this document.

| Part | What it shows | Source |
|---|---|---|
| About this page | What the page is, how samples are marked, and that the data is fictional. | §5 |
| Tokens | **Color and contrast:** every color token with its value in each theme, then every pair of §3.2.8 with its sample and its ratio in each theme, from the generated block (§5.5). **Typography:** each type role with long labels, and truncation by kind (TYPE-06). **Numbers:** one sample per NUM rule. **Spacing and sizes**, **Radius and borders**, **Elevation** with the z-index order. **Dashes and markers:** each series' color, marker and dash on the base and the raised surface, and the highlight. **Motion:** one sample per duration and easing, each played by its own button, and the character's motion tokens as values only. **Timing:** a live tooltip, toast and copy confirmation. | §3 |
| Shared parts | **Status indicator:** every session and step state of §1.6 and the four notice levels. **Interaction states:** each state of §1.6.3 on a control. **Icons:** every symbol of the sprite, and the status icons that are closest in shape side by side in grayscale (D-057). **Workspace layout:** S2 at both breakpoints and as one column. **Controls:** the four kinds of button, fields and selects, checkboxes, tabs, a tooltip, a menu and the dialog frame, at rest; their interaction states are in the samples above. | §4.0 |
| Components | One section per entry from 4.1 to 4.10, with a sample of every state in its States table and of every variant. Charts are inline SVG drawn from small inline data, with the series colors, dashes and markers of §4.6. Every chart with an "Other" group shows it (D-058): line charts draw its dash and ring marker, scatter plots its ring marker, and both name it; bar charts show it by its gray color and its label only. | §4.1–§4.10 |

### 5.4 How samples are marked

- **One figure per sample.** Each sample is a `<figure>` whose caption names the component ID, the state and, in a small label, the state's kind: session, step, component or interaction.
- **Attributes.** The figure carries `data-component`, one of the IDs in the §4.0 table, and `data-state`, a state from §1.6 or from the component's States table (D-056). When a component has variants, `data-variant` names the variant shown; a variant shown in its plain state has `data-state="default"`. In 4.10, each state figure holds both variants, each block marked with its own `data-variant` (D-061).
- **Interaction states are drawn, not waited for.** Hover, pressed and focus samples use the classes `is-hover`, `is-pressed` and `is-focus`, which apply the same rules as the real states. The real controls on the page still respond to the pointer and the keyboard.
- **Samples are static.** They are not live regions, do not move focus and do not trap it. The export dialog is drawn in place on its scrim, not as a modal. The live parts use the page's own live regions: one status region (STATUS-03), the toast region (§4.9), and in each chart the region that reads the active point while the plot has focus (§4.6).
- **Live parts.** The theme control, the motion samples, tooltips, the toast, copy buttons, disclosures, tabs, menus, and the charts' pointer and keyboard navigation work as §4 describes. The tablists and sort buttons of the interaction-state samples are drawn, not wired.
- **Groups, not regions.** On the sample sheet, scroll containers, code cells, upload areas, fix displays and the agent status are `role="group"` instead of `region`, so the sheet does not carry dozens of landmarks. The product uses `region` as §4 says. The report sample's outline is a list under a "Contents" heading, not a second navigation landmark.

### 5.5 Generated and computed values

- **Contrast block.** The color table and the contrast pairs sit between `<!-- generated:preview-contrast -->` markers. `python3 -I scripts/check_tokens.py --write` fills them from `tokens.css` and §3, as it fills the tables in this document; without `--write`, the script fails while the block is out of date. Ratios are never typed by hand. Tone tokens are painted through the first token that points to them (TOKEN-01).
- **Token values.** Values shown next to token names, such as "0.75rem" or "200ms", are read from `tokens.css` in the browser and follow the active theme and reduced motion.
- **Charts.** Each chart reads its data from a JSON block inside its card. Axis labels follow NUM-08, values in tooltips and summaries show their unit, the data table names it in its headers, "Copy" puts the raw data on the clipboard, and each chart has its text summary and its data table (CHART rules, §4.6).
- Everything else on the page is plain HTML, edited by hand. If the page and this document disagree, this document wins (D-006): fix the page, or record a decision and change the document first.

### 5.6 What the page does not show

- **The character.** No character asset exists yet: it is made in the data agent project (Q15), so none is drawn or loaded. In 4.10 a dashed box labelled "Still image" marks where each state's still image will go, beside the text that carries the state (AGENT-01). The box exists on this sample sheet only. The product shows the text alone until the still images exist (§4.10), so MOTION-08 is unchanged (D-065).
- **Other scripts.** Text samples use English and accented Latin, such as "Zürich", "São Paulo" and "Łódź", like every file in this repository (D-063, D-064). Instead, the checks confirm in code that the page is ready for data in other scripts: every column name and text value in the table and chart samples carries `dir="auto"`, the script writes the data text of tables and chart labels only through a function that sets it, and the CSS uses logical properties (TYPE-07, §6). U7 still asks product screens to be tested with data in more than one script.
- **Exported and printed reports.** The report is shown as S3 shows it in the app. The `exported` and `printed` variants of §4.8, the exported file and the print stylesheet, are not rendered; the §4.0 table lists them as not in the preview. The report sample's outline is a list under a "Contents" heading, not the `<nav>` of §4.8, so that the page keeps one navigation landmark.
- **Chart menus.** A chart's "More" button does not open its menu; menus are shown under Controls (§4.0.4).
- **Chart cases without a sample.** Negative values on a value axis, a value axis that does not start at zero, a diverging heatmap around a named midpoint, and a vertical bar chart of one series. §4.6 still defines each of them.
- **Long tables.** The full-table variant shows 12 rows; virtual scrolling beyond 1,000 rows (§4.5) is not shown.

---

## 6. Verification

This section explains how DESIGN.md, `tokens.css` and `preview.html` are checked against each other. It covers what a script checks and what a person must still check. When a check fails, fix DESIGN.md first, then `tokens.css` or the page. A change to a rule is recorded in DECISIONS.md.

### 6.1 Commands

One command runs every check. The scripts use the Python standard library only. `-I` keeps Python from importing anything from the current folder or the environment.

| Command | What it does | Exit status |
|---|---|---|
| `python3 -I scripts/check_tokens.py` | Runs checks 1 to 11 and a to g, and prints the generated tables. | 0 when every check passes, 1 when one fails |
| `python3 -I scripts/check_tokens.py --write` | Replaces the generated tables in §3 and §4.0.2 and the contrast block in `preview.html`, then runs every check. | As above |
| `python3 -I scripts/check_tokens.py --self-test` | Confirms that the color math and the icon rasterizer reproduce known values. Then runs each of checks a to g on a copy of a file broken on purpose for that check, held in memory and never written to disk. Each check must fail on its copy. | 0 when every check fails on its copy, 2 when one does not |

Each failure names the file, the place (a line or a section) and, in square brackets, the rule it enforces.

When to run them:
- After changing a token, a state, an icon or §4: change DESIGN.md first, then `tokens.css`. Then run `--write`, then the plain command, and commit only when it exits 0 (Appendix B).
- After changing `preview.html`: run the plain command.
- After changing a check: run `--self-test` as well.

`scripts/check_tokens.py` holds checks 1 to 11. It loads `scripts/check_preview.py`, which holds checks a to g (D-068). Neither script is run in any other way.

### 6.2 What the checks cover

| Check | What it confirms | Rules |
|---|---|---|
| 1 Values | Every token in `tokens.css` is in a §3 table with the same light, dark and reduced-motion value, and every table row is in `tokens.css`. Every token the document names exists. | §3.1, U2 |
| 2 Contrast | Every required pair meets its minimum in both themes; ratios are truncated, never rounded up. | §3.2.8 |
| 3 Color vision | The categorical palette and "Other" stay apart under simulated protanopia, deuteranopia and tritanopia. | §3.2.6, COLOR-13 |
| 4 Scales | Sequential and diverging steps change monotonically in lightness, also under simulation, and each step has a label color that reaches 4.5:1. | COLOR-14, COLOR-16 |
| 5 Tables | The generated tables in DESIGN.md match what the script computes. | §3 |
| 6 Rules | Every rule has a known prefix, a unique ID, and a Good and a Bad example with a "Why". | §0.1 |
| 7 Components | Each §4 entry has its ten parts in order. Every state in a States table exists in §1.6 under its kind and belongs to one component. | U5, §4 |
| 8 Status indicator | Every session and step state appears once, with its own color token, its tone, an icon that exists and its §1.6.1 label. | STATUS-01, STATUS-02 |
| 9 Icons | The sprite follows the drawing rules. Every icon §4 names exists. Any two status icons, and any two chart markers, differ in at least 15% of their ink. | ICON-01, §4.0.2 |
| 10 Raw values and layout | §4 has no raw colors, and no lengths or durations outside breakpoint media queries. Step detail keeps its minimum width at both breakpoints. | U2, LAYOUT-01 |
| 11 Preview contrast | The page's generated contrast block matches the computed ratios. | §5.5 |
| a Coverage | Every component, state and variant in the §4.0 Component IDs table has a sample. Every sample's component, state and variant is defined there. Each caption names its sample's attributes. | U5, §5.4, D-067 |
| b Tokens only | The page's CSS has no color literals and no numbers outside the §5.2 exceptions table. Every `var()` is a token or a page property listed in §5.2. No `--color-tone-*` token is used. | U2, TOKEN-01, §5.2 |
| c Self-contained | `tokens.css` is the only file the page loads, the only URL is the SVG namespace, and the script uses no network or storage API. | §5.1 |
| d Structure | Ids are unique, every id reference resolves, headings start at one h1 and never skip a level, the §5.2 landmarks exist, and the skip link comes first. In code cells, each numbered line has a row of its own, and a cell names one step. | §5.2, CODE-01, §4.4 |
| e Direction | Column names and text values in table and chart samples carry `dir="auto"`, and number cells do not. The script writes text only through `dataText()` and `uiText()`, and `dataText()` sets `dir="auto"`. SVG data text takes `unicode-bidi: plaintext`. The CSS uses logical properties. | TYPE-07, D-066 |
| f Motion | Every transition and animation takes its duration and easing from motion tokens, and reduced motion sets each of those durations to 0ms. | MOTION-01, MOTION-03 |
| g Cross-references | Every rule ID, token, D-number, Q-number and § number cited in DESIGN.md, DECISIONS.md, CLAUDE.md and README.md exists. | §0.1 |

### 6.3 What still needs a person

The checks read files and run no browser. They confirm that the page has the right attributes, tokens and states. They cannot confirm that it looks, reads, sounds and behaves right. Before a release, and after any change to a component, a person checks the following in `preview.html` and in the product. A screen also gets the checks of Appendix B.

- **Screen readers.** Use at least one screen reader on each desktop platform the product supports, such as VoiceOver and NVDA. Every control's name is heard (CONTROL-02), and each state change is announced once (STATUS-03). Tables, a chart's summary and its data table read in a sensible order (CHART-04), and icons are silent (§4.0.2).
- **Reduced motion.** Turn on the system setting and reload. Nothing moves, an indeterminate bar stands still, and the character shows a still image (MOTION-03, MOTION-08). Check f confirms only that the durations are zero.
- **Pause.** In the product, the one pause control stops every loop (AGENT-02, MOTION-05). The preview's pause samples show the states only.
- **Keyboard.** Every action works from the keyboard map of its §4 entry. Focus is always visible and never clipped, and it never moves on its own (P4, COLOR-06).
- **Both themes, by eye.** Compare each sample with its States row, word for word, in the light and the dark theme (U6, STATUS-02). Scroll through the whole page in each theme, chosen with the page's own Theme menu. A check confirms that the state exists, not that it looks right (D-074).
- **Zoom and width.** At 200% zoom and at 320 CSS px, the page itself never scrolls sideways. Wide tables, code and charts scroll inside their own containers (LAYOUT-03). No check measures layout.
- **Data in other scripts.** Check e confirms the attributes. Whether right-to-left and other scripts display correctly is seen only with such data in the product (U7, TYPE-07). In the page's script, a person also checks that each text goes through the right helper: data through `dataText()`, interface words and formatted numbers through `uiText()`.
- **Charts drawn by the script.** Ticks, K/M/B notation, direct labels ("Other" included), summaries, hit areas and the order of the arrow keys are computed when the page runs, so the checks never see them. Check them by eye and by keyboard in each chart sample (§4.6, NUM-08).
- **The plot and the arrow keys.** A chart's plot is a focusable image that takes the arrow keys. Test with each screen reader that the keys reach the plot, in browse mode as well as focus mode, and that each key announces the active point once (§4.6).
- **Positions set by the script.** The page places tooltips with `left` and `top` from the target's box. These are screen coordinates, the same in either direction, and outside check e. Check by eye that a tooltip stays next to its target and inside the window.
- **Exported and printed reports.** These are not in the preview (§5.6). Check them in the product: the report opens offline, reflows from 360 CSS px, and prints in grayscale with every series apart (EXPORT-02 to EXPORT-04).
- **The character.** When the still images and the model arrive, they are checked against §3.8.1 and §4.10 (AGENT-04). Until then the product shows the text alone (D-065).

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
| Retry | Two meanings. As a count, an attempt after a failed one: "Fixed · after 1 retry" means attempt 2 succeeded (§4.0.1). As an action, the user's "Retry" on a step in `error`, which runs the step again with a new count of three attempts (§4.7, D-053). |
| Fix record | What an auto-fix leaves behind: the error, the code change (diff), the reason and the attempt count. The fix display shows it (§4.7). |
| Output | What a step produces: a table, a chart, text or a single value. Also called a result. |
| Report | A document assembled from outputs and explanations, for people who do not use the app. Exported as one self-contained HTML file. |
| Notebook | The `.ipynb` export of the steps' code and outputs. |
| Agent presence | How the agent's state is shown: always as text, and by the 3D agent character (§3.8.1). |
| Agent character | The calm, as yet unnamed 3D character in the agent status region that mirrors the session state (D-020). |
| Tone | A family of status colors (neutral, info, success, fixed, warning, danger) that state and notice tokens point to (§3.2.5). |
| Token | A named design value with a role (§3). |
| Role | Where, and for what, a token is used. |

## Appendix B — Screen checklist

Go through this before delivering any screen. §6.3 lists what a person checks on top of it.

- [ ] Only tokens; no raw values (U2). Only role, state and notice tokens, never `--color-tone-*` (TOKEN-01). Every `DESIGN-GAP` is listed in your reply (U3).
- [ ] Every state in each component's §4 entry is built (U5), each with its visual and its text; lifecycle states use the status indicator's icon, label and color from §4.0.1 (P3, STATUS-01, STATUS-02).
- [ ] Icons come from the sprite in §4.0.2 and are hidden from screen readers; the label or accessible name carries the meaning (ICON-01, ICON-02).
- [ ] One primary button per region; every icon button has an accessible name and a tooltip; every disabled control says why (CONTROL-01, CONTROL-02, CONTROL-04). No bordered control sits on a hover or pressed background (CONTROL-03).
- [ ] The light and the dark theme both work, including agent-generated charts (U6).
- [ ] Contrast: text ≥ 4.5:1 at every size; control boundaries, icons and focus indicators ≥ 3:1 (§3.2.8). Text inside data marks uses the step's label token (COLOR-16).
- [ ] Status colors only for states and notices; never for negative numbers or series (COLOR-09).
- [ ] Charts: at most seven named series plus "Other", in fixed order; legend and labels in text colors (COLOR-11 to COLOR-13). Every series has the second cue its chart type gives it in §4.6 (marker, dash, label or position), always drawn; marks are never below `--size-chart-line` and `--size-chart-marker`; one value axis; a data table and a text summary (CHART-01 to CHART-05).
- [ ] Every action works with the keyboard as in the component's keyboard map; focus is always visible, drawn inside the element's edge where a scroll container or a box that clips would cut it off, and never moves without a user action (P4, COLOR-06).
- [ ] One visually hidden status live region per screen announces state changes once; status indicators and timers are not live regions (STATUS-03). Only the `needs-input` notification interrupts (NOTIFY-01).
- [ ] Nothing that must be read disappears on a timer; toasts only confirm the user's own actions (TIME-01, NOTIFY-02).
- [ ] Anything that moves for more than 5 s can be paused, with the one pause control in agent status, which also slows elapsed times to whole minutes; `prefers-reduced-motion` is respected; nothing flashes more than 3 times per second (P4, MOTION-03, MOTION-05, AGENT-02). Durations and easing come from motion tokens (MOTION-01).
- [ ] Numbers: tabular figures, right-aligned, unit in the header, one precision per column, U+2212 minus, one K/M/B notation per table or chart, missing-value markers (P5, NUM-01 to NUM-12).
- [ ] Every output shows the step it came from (P2).
- [ ] Tested with long labels and column names, full-size and negative numbers, codes, units, and data in more than one script (U7).
- [ ] Works at 200% zoom and at 320 CSS px wide, with only the two breakpoints; wide tables, code and charts scroll inside their own containers; space for results is reserved while steps run (§1.3, LAYOUT-01 to LAYOUT-04).
- [ ] An exported report opens offline, reflows from 360 CSS px, and prints in grayscale with every series told apart (EXPORT-02 to EXPORT-04).
- [ ] Compared with `preview.html` in both themes: each component on the screen looks and behaves like its sample, state by state (§5).
- [ ] If you changed a token, a state, an icon or §4: DESIGN.md changed first, `python3 -I scripts/check_tokens.py --write` refreshed the generated tables and the preview's contrast block, and `python3 -I scripts/check_tokens.py` exits 0.
- [ ] Checked by a person as §6.3 lists: a screen reader, reduced motion, the keyboard, both themes by eye, and 200% zoom.
- [ ] Your reply names the rule IDs you followed and any you could not (U9).

## Appendix C — Open questions

Every question is answered. Where part of one stays open outside the first version or this repository, its status names who owns it and where.

| ID | Question | Affects | Needed by | Status |
|---|---|---|---|---|
| Q1 | Is there a brand color or logo to respect, or is the accent free to choose? | §3.2.4 | Stage 2 | Answered 2026-12-17: no brand color or logo; the accent was chosen in stage 2. D-016, D-024 |
| Q2 | How many auto-fix attempts per step before `error` (the N in "attempt 2 of N")? | §1.6.2, §4.3, §4.7 | Stage 3 | Answered 2026-12-17: three attempts in total, the original and up to two fixes; "attempt 2 of 3". D-035 |
| Q3 | Does the user approve the plan before the run starts, or does it start at once? | F1, §4.2, §4.3 | Stage 3 | Answered 2026-12-17: the run starts when the plan appears; no approval; stop or edit at any time. D-036, D-047 |
| Q4 | Where are charts drawn: in the browser from data, or as images by the agent's Python code? If by Python, chart tokens must also be readable from Python (a JSON copy). | §3.2.6, D-004 | Stage 2 | Answered 2026-12-17: in the browser, from data and a chart type, with the active theme's tokens; no JSON copy. D-017 |
| Q5 | File limits: maximum size, rows, columns and sheets? | §4.1, §4.5 | Stage 3 | Answered 2026-12-17: 100 MB, 1,000,000 rows, 500 columns, 20 sheets; the error names the limit and the file's value. D-037 |
| Q6 | Large numbers: which notation, and in which UI languages? | §1.3, §3.4 | Stage 2 | Answered 2026-12-17: the UI is English only; K, M and B, one notation per table or chart. D-018, D-019 |
| Q7 | Report export format: HTML, PDF or both? | §4.8 | Stage 3 | Answered 2026-12-17: one self-contained HTML file with a grayscale print stylesheet; PDF from the browser's print dialog. D-038 |
| Q8 | Is a 3D character in the first version? If so, does it have a name or a personality? | §3.8, §4.10 | Stage 2 (motion), stage 3 | Answered 2026-12-17: yes; calm, no name yet, only in the agent status region, mirrors the session states. D-020 |
| Q9 | One density, or a compact and a comfortable mode? | §3.5 | Stage 2 | Answered 2026-12-17: one density. D-021 |
| Q10 | Is the exported report read on phones (assumption A2)? | §4.8 | Stage 3 | Answered 2026-12-17: yes, from 360 CSS px; A2 confirmed. D-039 |
| Q11 | Two readings of the file limits: is "MB" 1,000,000 bytes, and do the row and column limits apply to each sheet rather than to the whole workbook? | §4.1, D-037 | Stage 4 | Answered 2026-12-18: yes to both; the 100 MB limit applies to the whole file. D-051 |
| Q12 | Should the exported report follow the reader's light or dark preference, or always open in the light theme? | §4.8, D-038 | Stage 4 | Answered 2026-12-18: it follows the reader's preference and always prints with the grayscale print stylesheet. D-052 |
| Q13 | When the user presses "Retry" on a step in `error`, does the agent get three new attempts, or only one? | §4.7, D-035 | Stage 4 | Answered 2026-12-18: a new run of the step with three attempts: the original and up to two fixes. D-053 |
| Q14 | Should a later version add browser system notifications or sound for `needs-input` and finished runs? | §4.9, D-046 | After the first version | Answered for the first version 2026-12-18: neither. D-054. Owned by a later version of this document, which may add them. |
| Q15 | Who approves the character's form and art direction in the data agent project, and against which brief? | §4.10, D-048 | Before the asset is made | Answered 2026-12-18: the project owner approves, against §3.8.1, §4.10 and D-048. D-055. The character's design is owned by the data agent project, where it is made. |
| Q16 | U7 asks for testing with data in more than one script, but the preview's text is accented Latin only (D-063). Should the preview also show right-to-left and other scripts? | §5, U7, TYPE-07 | Stage 5 | Answered 2026-12-18: no. The preview stays in English and accented Latin; the checks confirm in code that it is ready for other scripts (TYPE-07, check e of §6). D-064 |
| Q17 | Until the character's still images exist, the preview marks their place with a dashed box labelled "Still image". MOTION-08 calls an empty box a mistake in the product. Is this stand-in acceptable in the preview, or should 4.10 show only the text until the images exist? | §4.10, §5, MOTION-08 | Stage 5 | Answered 2026-12-18: keep the box, in the preview only. The product shows the text alone until the still images exist, and MOTION-08 stays as it is. D-065 |
| Q18 | Should the product design for the OS increased-contrast setting and forced-colors mode, beyond the contrast minimums of §3.2.8? | §1.3, §3.2 | Before the product ships | Answered for the first version 2026-12-18: no; the product follows the reduced-motion setting, and its contrast already meets §3.2.8. D-071. Owned by a later version of this document, which may design for them. |
