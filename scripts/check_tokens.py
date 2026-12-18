#!/usr/bin/env python3
"""Check the design tokens in tokens.css against DESIGN.md, and the facts of
DESIGN.md section 4 that a script can check.

What it checks (DESIGN.md §3.1, §3.2.6, §3.2.8, §4, D-034, D-049):

1. Values. Every token in tokens.css appears in a DESIGN.md §3 token table with
   the same value (light, dark and reduced motion), every token in those tables
   is in tokens.css, every table row has a role, and every token that DESIGN.md
   mentions outside a "Bad" example exists.
2. Contrast. The WCAG 2.x contrast ratio of every required pair, in the light
   and the dark theme, truncated to two decimals (never rounded up).
3. Color vision. The categorical palette plus "other" under simulated
   protanopia, deuteranopia and tritanopia (Machado, Oliveira & Fernandes 2009,
   severity 1.0), and the smallest CIEDE2000 difference between any two colors.
4. Scales. Sequential and diverging steps change monotonically in lightness,
   also under every simulation, and each step has a label color that reaches
   4.5:1.
5. Tables. The generated tables pasted in DESIGN.md match what this script
   computes.
6. Rules. Every rule (U1, COLOR-01, ...) has a Good and a Bad example with a
   "Why", a prefix listed in §0.1, and an ID used once.
7. Components (§4.1 to §4.10). Each entry has the ten template parts in order;
   every state in a States table exists in §1.6 under its kind, and every
   component state belongs to one component and collides with nothing.
8. Status indicator (§4.0.1). Every session and step state appears once, with
   its own color token, the tone that token resolves to, an icon that exists,
   and the §1.6.1 label; the interaction table covers §1.6.3.
9. Icons (§4.0.2). The sprite follows the drawing rules, draws nothing in the
   outer unit, every icon §4 names exists, and any two status icons, and any
   two chart markers, differ in at least 15% of their ink when rasterized.
10. Raw values and layout. §4 has no raw colors, and no lengths or durations
   except breakpoint values in media queries; step detail keeps at least
   --size-region-detail-min at both breakpoints.
11. Preview (preview.html, §5). Its generated contrast block, every color
   token and every required pair with its ratio in each theme, matches what
   this script computes.
12. Preview and cross-references (§6, checks a to g). scripts/check_preview.py,
   which this script loads and runs: coverage, tokens only, self-contained,
   structure, direction, motion, and the cross-references between DESIGN.md,
   DECISIONS.md, CLAUDE.md and README.md.

Usage:
    python3 -I scripts/check_tokens.py              run every check, and print
                                                    the generated tables
    python3 -I scripts/check_tokens.py --write      also replace the generated
                                                    tables in DESIGN.md and the
                                                    contrast block in preview.html
    python3 -I scripts/check_tokens.py --self-test  run checks a to g on copies
                                                    broken on purpose, in memory,
                                                    and confirm that each fails

Exit status: 0 when every check passes, 1 when a check fails, 2 when a
self-test fails. Python standard library only.
"""

import html
import importlib.util
import itertools
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSS_PATH = ROOT / "tokens.css"
DOC_PATH = ROOT / "DESIGN.md"
PREVIEW_PATH = ROOT / "preview.html"

# Thresholds. Each one is stated and justified in DESIGN.md.
TEXT_MIN = 4.5             # WCAG 1.4.3, applied to all text sizes (§3.2.8)
NON_TEXT_MIN = 3.0         # WCAG 1.4.11 (§3.2.8)
CVD_MIN_NORMAL = 20.0      # CIEDE2000, any two categorical colors (§3.2.6)
CVD_MIN_SIMULATED = 10.0   # CIEDE2000, any two colors in each simulation
SCALE_MIN_STEP_L = 5.0     # CIELAB L* between adjacent scale steps
DIVERGING_MAX_SKEW_L = 5.0  # CIELAB L* difference between mirrored steps

VISIONS = ("normal", "protanopia", "deuteranopia", "tritanopia")
THEMES = ("light", "dark")

# ---------------------------------------------------------------- color math


def srgb_to_linear(c):
    """One sRGB channel (0..1) to linear light. 0.04045 is the IEC 61966-2-1
    threshold; WCAG 2.x's older 0.03928 gives the same result for 8-bit values."""
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_to_linear(value):
    h = value.lstrip("#")
    return [srgb_to_linear(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)]


def luminance_of_linear(rgb):
    r, g, b = rgb
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg, bg):
    """WCAG 2.x contrast ratio of two #RRGGBB colors."""
    a = luminance_of_linear(hex_to_linear(fg))
    b = luminance_of_linear(hex_to_linear(bg))
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def truncate2(x):
    """Two decimals, truncated: 4.499 becomes 4.49 and fails 4.5 (D-009)."""
    return math.floor(x * 100 + 1e-9) / 100


# Machado, G. M., Oliveira, M. M., Fernandes, L. A. F. (2009). A
# Physiologically-based Model for Simulation of Color Vision Deficiency.
# IEEE TVCG 15(6), 1291-1298. doi:10.1109/TVCG.2009.113
# Table 1, severity 1.0 (dichromacy). Applied to linear sRGB.
MACHADO_2009 = {
    "protanopia": ((0.152286, 1.052583, -0.204868),
                   (0.114503, 0.786281, 0.099216),
                   (-0.003882, -0.048116, 1.051998)),
    "deuteranopia": ((0.367322, 0.860646, -0.227968),
                     (0.280085, 0.672501, 0.047413),
                     (-0.011820, 0.042940, 0.968881)),
    "tritanopia": ((1.255528, -0.076749, -0.178779),
                   (-0.078411, 0.930809, 0.147602),
                   (0.004733, 0.691367, 0.303900)),
}


def simulate(rgb, vision):
    if vision == "normal":
        return list(rgb)
    m = MACHADO_2009[vision]
    return [min(1.0, max(0.0, sum(m[i][j] * rgb[j] for j in range(3)))) for i in range(3)]


def linear_to_lab(rgb):
    """Linear sRGB to CIELAB (D65 white)."""
    r, g, b = rgb
    x = 0.4124564 * r + 0.3575761 * g + 0.1804375 * b
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    z = 0.0193339 * r + 0.1191920 * g + 0.9503041 * b

    def f(t):
        return t ** (1 / 3) if t > (6 / 29) ** 3 else t / (3 * (6 / 29) ** 2) + 4 / 29

    fx, fy, fz = f(x / 0.95047), f(y / 1.0), f(z / 1.08883)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def ciede2000(lab1, lab2):
    """CIEDE2000 color difference (kL = kC = kH = 1), following Sharma, Wu and
    Dalal (2005), Color Research & Application 30(1), 21-30."""
    l1, a1, b1 = lab1
    l2, a2, b2 = lab2
    c_bar = (math.hypot(a1, b1) + math.hypot(a2, b2)) / 2
    g = 0.5 * (1 - math.sqrt(c_bar ** 7 / (c_bar ** 7 + 25 ** 7)))
    a1p, a2p = (1 + g) * a1, (1 + g) * a2
    c1p, c2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360 if c1p else 0.0
    h2p = math.degrees(math.atan2(b2, a2p)) % 360 if c2p else 0.0
    dlp, dcp = l2 - l1, c2p - c1p
    if c1p * c2p == 0:
        dhp = 0.0
    else:
        dh = h2p - h1p
        dhp = dh if abs(dh) <= 180 else (dh - 360 if dh > 180 else dh + 360)
    dHp = 2 * math.sqrt(c1p * c2p) * math.sin(math.radians(dhp / 2))
    lbp, cbp = (l1 + l2) / 2, (c1p + c2p) / 2
    if c1p * c2p == 0:
        hbp = h1p + h2p
    elif abs(h1p - h2p) <= 180:
        hbp = (h1p + h2p) / 2
    elif h1p + h2p < 360:
        hbp = (h1p + h2p + 360) / 2
    else:
        hbp = (h1p + h2p - 360) / 2
    t = (1 - 0.17 * math.cos(math.radians(hbp - 30))
         + 0.24 * math.cos(math.radians(2 * hbp))
         + 0.32 * math.cos(math.radians(3 * hbp + 6))
         - 0.20 * math.cos(math.radians(4 * hbp - 63)))
    d_theta = 30 * math.exp(-(((hbp - 275) / 25) ** 2))
    rc = 2 * math.sqrt(cbp ** 7 / (cbp ** 7 + 25 ** 7))
    sl = 1 + 0.015 * (lbp - 50) ** 2 / math.sqrt(20 + (lbp - 50) ** 2)
    sc = 1 + 0.045 * cbp
    sh = 1 + 0.015 * cbp * t
    rt = -math.sin(math.radians(2 * d_theta)) * rc
    return math.sqrt((dlp / sl) ** 2 + (dcp / sc) ** 2 + (dHp / sh) ** 2
                     + rt * (dcp / sc) * (dHp / sh))


def lab_of(hex_value, vision="normal"):
    return linear_to_lab(simulate(hex_to_linear(hex_value), vision))


def self_test():
    """The math must reproduce published values before its results count."""
    problems = []
    if abs(contrast("#FFFFFF", "#000000") - 21.0) > 1e-9:
        problems.append("contrast(#FFFFFF, #000000) is not 21")
    # Test data from Sharma, Wu and Dalal (2005), pairs 1, 2 and 7.
    for lab1, lab2, expected in (
        ((50.0, 2.6772, -79.7751), (50.0, 0.0, -82.7485), 2.0425),
        ((50.0, 3.1571, -77.2803), (50.0, 0.0, -82.7485), 2.8615),
        ((50.0, 0.0, 0.0), (50.0, -1.0, 2.0), 2.3669),
    ):
        got = ciede2000(lab1, lab2)
        if abs(got - expected) > 1e-4:
            problems.append(f"CIEDE2000 test pair gave {got:.4f}, expected {expected}")
    for name, m in MACHADO_2009.items():
        for row in m:
            if abs(sum(row) - 1.0) > 1e-5:
                problems.append(f"{name} matrix row does not sum to 1: {row}")
    return problems


# ---------------------------------------------------------------- reading files


ROOT_BLOCK = (":root",)
DARK_MEDIA_BLOCK = ("@media (prefers-color-scheme: dark)", ':root:not([data-theme="light"])')
DARK_ATTR_BLOCK = (':root[data-theme="dark"]',)
REDUCED_BLOCK = ("@media (prefers-reduced-motion: reduce)", ":root")
KNOWN_BLOCKS = (ROOT_BLOCK, DARK_MEDIA_BLOCK, DARK_ATTR_BLOCK, REDUCED_BLOCK)
EXPECTED_COLOR_SCHEME = {ROOT_BLOCK: "light", DARK_MEDIA_BLOCK: "dark", DARK_ATTR_BLOCK: "dark"}


# A token reference: "--" plus one of the token categories of DESIGN.md §3.1.
# Command-line flags such as --write do not match, and neither do patterns
# such as --color-tone-* or --color-step-{state}.
TOKEN_REFERENCE = re.compile(
    r"(?<![\w-])(--(?:color|font|type|space|size|radius|border-width|outline|shadow|z|motion|breakpoint|dash|time)"
    r"-[a-z0-9-]*[a-z0-9])(?![a-z0-9*{-])")


def norm(value):
    v = " ".join(value.split())
    v = re.sub(r"\s*,\s*", ", ", v)
    return v.lower()


def parse_css(text, failures):
    """Return {block path: {property: value}} for the blocks tokens.css may have."""
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    blocks, stack, buf = {}, [], ""

    def add(declaration):
        declaration = declaration.strip()
        if not declaration:
            return
        if not stack:
            failures.append(f"tokens.css: declaration outside a block: {declaration}")
            return
        prop, sep, value = declaration.partition(":")
        if not sep:
            failures.append(f"tokens.css: cannot read declaration: {declaration}")
            return
        block = blocks.setdefault(tuple(stack), {})
        prop = prop.strip()
        if prop in block:
            failures.append(f"tokens.css: {prop} is declared twice in {' '.join(stack)}")
        block[prop] = " ".join(value.split())

    for ch in text:
        if ch == "{":
            stack.append(" ".join(buf.split()))
            buf = ""
        elif ch == "}":
            add(buf)
            buf = ""
            if not stack:
                failures.append("tokens.css: unbalanced '}'")
                break
            stack.pop()
        elif ch == ";":
            add(buf)
            buf = ""
        else:
            buf += ch
    if stack or buf.strip():
        failures.append("tokens.css: unbalanced '{' or text after the last block")

    for path, decls in blocks.items():
        if path not in KNOWN_BLOCKS:
            failures.append(f"tokens.css: unexpected block {' '.join(path)}")
        for prop, value in decls.items():
            if prop == "color-scheme":
                if EXPECTED_COLOR_SCHEME.get(path) != value:
                    failures.append(f"tokens.css: color-scheme {value!r} in {' '.join(path)}")
            elif not prop.startswith("--"):
                failures.append(f"tokens.css: {prop} is not a token (only color-scheme may appear)")
    for path, scheme in EXPECTED_COLOR_SCHEME.items():
        if blocks.get(path, {}).get("color-scheme") != scheme:
            failures.append(f"tokens.css: {' '.join(path)} must set color-scheme: {scheme}")
    if blocks.get(DARK_MEDIA_BLOCK) != blocks.get(DARK_ATTR_BLOCK):
        failures.append("tokens.css: the prefers-color-scheme dark block and the "
                        "[data-theme=\"dark\"] block differ")
    return blocks


def table_cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def unquote(cell):
    cell = cell.strip()
    if cell.startswith("`") and cell.endswith("`"):
        cell = cell[1:-1]
    return cell.strip()


def section_three(doc):
    start = doc.find("\n## 3. ")
    end = doc.find("\n## 4. ")
    if start < 0 or end < 0:
        return ""
    return doc[start:end]


def parse_doc_tokens(doc, failures):
    """Read every table in §3 whose first column is "Token"."""
    tokens = {}
    lines = section_three(doc).splitlines()
    i = 0
    while i < len(lines):
        if not lines[i].startswith("| Token |"):
            i += 1
            continue
        header = [h.lower() for h in table_cells(lines[i])]
        i += 2
        while i < len(lines) and lines[i].startswith("|"):
            row = dict(zip(header, table_cells(lines[i])))
            i += 1
            name = unquote(row.get("token", ""))
            if not re.fullmatch(r"--[a-z0-9-]+", name):
                failures.append(f"DESIGN.md: bad token name {name!r}")
                continue
            if name in tokens:
                failures.append(f"DESIGN.md: {name} is listed twice")
            if not row.get("role"):
                failures.append(f"DESIGN.md: {name} has no role")
            light = unquote(row.get("light") or row.get("value") or "")
            dark = unquote(row.get("dark") or "") or light
            reduced = unquote(row.get("reduced motion") or "") or light
            if not light:
                failures.append(f"DESIGN.md: {name} has no value")
            tokens[name] = {"light": light, "dark": dark, "reduced": reduced}
    return tokens


def check_values(blocks, doc_tokens, doc, failures):
    root = blocks.get(ROOT_BLOCK, {})
    effective = {
        "light": dict(root),
        "dark": {**root, **blocks.get(DARK_MEDIA_BLOCK, {})},
        "reduced": {**root, **blocks.get(REDUCED_BLOCK, {})},
    }
    css_names = {p for decls in blocks.values() for p in decls if p.startswith("--")}
    for name in sorted(css_names - doc_tokens.keys()):
        failures.append(f"{name} is in tokens.css but not in DESIGN.md §3")
    for name in sorted(doc_tokens.keys() - css_names):
        failures.append(f"{name} is in DESIGN.md §3 but not in tokens.css")
    for name in sorted(doc_tokens.keys() & css_names):
        for mode in ("light", "dark", "reduced"):
            css_value = effective[mode].get(name, "")
            if norm(css_value) != norm(doc_tokens[name][mode]):
                failures.append(f"{name} ({mode}): tokens.css has {css_value!r}, "
                                f"DESIGN.md has {doc_tokens[name][mode]!r}")
    # Every token DESIGN.md mentions must exist, except inside "Bad" examples,
    # which may show invented tokens on purpose.
    for number, line in enumerate(doc.splitlines(), 1):
        if "**Bad:**" in line:
            continue
        for name in re.findall(TOKEN_REFERENCE, line):
            if name not in doc_tokens:
                failures.append(f"DESIGN.md line {number} mentions {name}, which is not a token")
    return {"light": effective["light"], "dark": effective["dark"]}


def resolve(name, values, failures):
    seen = set()
    value = values.get(name)
    while value is not None:
        m = re.fullmatch(r"var\((--[a-z0-9-]+)\)", value.strip())
        if not m:
            return value.strip()
        if m.group(1) in seen:
            failures.append(f"{name}: circular var() reference")
            return None
        seen.add(m.group(1))
        value = values.get(m.group(1))
    failures.append(f"{name} is not defined")
    return None


def color(name, theme, themed, failures):
    value = resolve(name, themed[theme], failures)
    if value is None:
        return None
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
        failures.append(f"{name} ({theme}) is {value!r}; colors in contrast pairs must be opaque #RRGGBB")
        return None
    return value.upper()


# ---------------------------------------------------------------- the checks

TEXT_SURFACES = (
    "--color-surface-base", "--color-surface-subtle", "--color-surface-code",
    "--color-surface-raised", "--color-surface-hover", "--color-surface-pressed",
    "--color-selection-bg",
)
TONES = ("info", "success", "fixed", "warning", "danger")
NOTICES = ("info", "success", "warning", "error")
CODE_ROLES = ("keyword", "string", "number", "comment", "function", "builtin")
CODE_SURFACES = ("--color-surface-code", "--color-diff-added-bg", "--color-diff-removed-bg")
STEP_STATES = ("pending", "running", "fixing", "done", "fixed", "error", "stale", "cancelled")
SESSION_STATES = ("empty", "reading-file", "ready", "planning", "working", "needs-input",
                  "complete", "stopped")
CATEGORICAL = tuple(f"--color-data-cat-{i}" for i in range(1, 8)) + ("--color-data-other",)
SEQUENTIAL = tuple(f"--color-data-seq-{i}" for i in range(1, 8))
DIVERGING = tuple(f"--color-data-div-{i}" for i in range(1, 8))
LABELS = ("--color-data-label-dark", "--color-data-label-light")


def required_pairs():
    """(foreground, background, kind). kind: text, non-text or exempt."""
    pairs = []
    text_bgs = TEXT_SURFACES + tuple(f"--color-notice-{n}-bg" for n in NOTICES)
    pairs += [("--color-text-primary", bg, "text") for bg in text_bgs + CODE_SURFACES[1:]]
    pairs += [("--color-text-secondary", bg, "text") for bg in text_bgs]
    pairs += [("--color-accent-text", bg, "text") for bg in (
        "--color-surface-base", "--color-surface-subtle", "--color-surface-raised",
        "--color-surface-hover", "--color-selection-bg")]
    pairs += [("--color-text-on-accent", bg, "text") for bg in (
        "--color-accent-fill", "--color-accent-fill-hover", "--color-accent-fill-pressed")]
    for tone in TONES:
        pairs += [(f"--color-tone-{tone}-fg", bg, "text") for bg in TEXT_SURFACES]
    for n in NOTICES:
        pairs.append((f"--color-notice-{n}-fg", f"--color-notice-{n}-bg", "text"))
    for role in CODE_ROLES:
        pairs += [(f"--color-code-{role}", bg, "text") for bg in CODE_SURFACES]
    pairs += [("--color-diff-added-fg", bg, "text") for bg in ("--color-diff-added-bg", "--color-surface-code")]
    pairs += [("--color-diff-removed-fg", bg, "text") for bg in ("--color-diff-removed-bg", "--color-surface-code")]
    # Controls also sit on hover, selection and notice backgrounds (§4.1, §4.7, D-069).
    pairs += [("--color-border-default", bg, "non-text") for bg in (
        "--color-surface-base", "--color-surface-subtle", "--color-surface-code", "--color-surface-raised",
        "--color-surface-hover", "--color-selection-bg") + tuple(f"--color-notice-{n}-bg" for n in NOTICES)]
    pairs += [("--color-accent-fill", bg, "non-text") for bg in (
        "--color-surface-base", "--color-surface-subtle", "--color-surface-raised")]
    pairs += [("--color-focus-ring", bg, "non-text") for bg in TEXT_SURFACES + tuple(
        f"--color-notice-{n}-bg" for n in NOTICES) + CODE_SURFACES[1:]]
    pairs += [("--color-selection-indicator", bg, "non-text") for bg in (
        "--color-selection-bg", "--color-surface-subtle", "--color-surface-base")]
    pairs += [(c, "--color-surface-base", "non-text") for c in CATEGORICAL + ("--color-data-highlight",)]
    # Series swatches in chart tooltips (§4.6) and the upload area's drag-over border (§4.1).
    pairs += [(c, "--color-surface-raised", "non-text") for c in CATEGORICAL + ("--color-data-highlight",)]
    pairs.append(("--color-accent-fill", "--color-selection-bg", "non-text"))
    pairs += [("--color-text-disabled", bg, "exempt") for bg in (
        "--color-surface-base", "--color-surface-subtle")]
    return pairs


def fmt_ratio(r):
    return f"{truncate2(r):.2f}:1"


def check_contrast(themed, failures):
    minimum = {"text": TEXT_MIN, "non-text": NON_TEXT_MIN, "exempt": None}
    label = {"text": "4.5:1 (text)", "non-text": "3:1 (non-text)", "exempt": "none (disabled)"}
    rows = ["| Foreground | Background | Required | Light | Dark |", "|---|---|---|---|---|"]
    lowest = {t: (99.0, "") for t in THEMES}
    for fg, bg, kind in required_pairs():
        cells = []
        for theme in THEMES:
            f, b = color(fg, theme, themed, failures), color(bg, theme, themed, failures)
            if f is None or b is None:
                cells.append("?")
                continue
            r = truncate2(contrast(f, b))
            cells.append(f"{r:.2f}:1")
            need = minimum[kind]
            if need is not None:
                if r < need:
                    failures.append(f"contrast {fg} on {bg} ({theme}) is {r:.2f}:1, needs {need}:1")
                if r < lowest[theme][0]:
                    lowest[theme] = (r, f"`{fg}` on `{bg}`")
        rows.append(f"| `{fg}` | `{bg}` | {label[kind]} | {cells[0]} | {cells[1]} |")
    rows.append("")
    for theme in THEMES:
        r, pair = lowest[theme]
        rows.append(f"Lowest required ratio, {theme} theme: {r:.2f}:1 ({pair}).")
    return "\n".join(rows), lowest


def check_states(themed, failures):
    rows = ["| State token | Resolves to | Lowest ratio on the text surfaces, light | Lowest ratio, dark |",
            "|---|---|---|---|"]
    names = [f"--color-step-{s}" for s in STEP_STATES] + [f"--color-session-{s}" for s in SESSION_STATES]
    for name in names:
        alias = themed["light"].get(name, "?")
        cells = []
        for theme in THEMES:
            f = color(name, theme, themed, failures)
            if f is None:
                cells.append("?")
                continue
            worst = min(truncate2(contrast(f, color(bg, theme, themed, failures) or f))
                        for bg in TEXT_SURFACES)
            if worst < TEXT_MIN:
                failures.append(f"{name} ({theme}) reaches only {worst:.2f}:1 on a text surface")
            cells.append(f"{worst:.2f}:1")
        rows.append(f"| `{name}` | `{alias}` | {cells[0]} | {cells[1]} |")
    return "\n".join(rows)


def check_color_vision(themed, failures):
    rows = ["| Theme | Vision | Smallest CIEDE2000 difference | Between | Required | Result |",
            "|---|---|---|---|---|---|"]
    results = {}
    for theme in THEMES:
        colors = {n: color(n, theme, themed, failures) for n in CATEGORICAL}
        if None in colors.values():
            continue
        for vision in VISIONS:
            labs = {n: lab_of(c, vision) for n, c in colors.items()}
            d, a, b = min((ciede2000(labs[a], labs[b]), a, b)
                          for a, b in itertools.combinations(CATEGORICAL, 2))
            need = CVD_MIN_NORMAL if vision == "normal" else CVD_MIN_SIMULATED
            ok = d >= need
            if not ok:
                failures.append(f"categorical palette ({theme}, {vision}): smallest difference "
                                f"{d:.2f} between {a} and {b}, needs {need:g}")
            results[(theme, vision)] = d
            short = lambda n: n.replace("--color-data-", "")
            rows.append(f"| {theme} | {vision} | {truncate2(d):.2f} | {short(a)}, {short(b)} | "
                        f"≥ {need:g} | {'pass' if ok else 'FAIL'} |")
    rows += ["", "| Theme | Vision | Highlight vs other, CIEDE2000 | Required | Result |",
             "|---|---|---|---|---|"]
    for theme in THEMES:
        h = color("--color-data-highlight", theme, themed, failures)
        o = color("--color-data-other", theme, themed, failures)
        if h is None or o is None:
            continue
        for vision in VISIONS:
            d = ciede2000(lab_of(h, vision), lab_of(o, vision))
            need = CVD_MIN_NORMAL if vision == "normal" else CVD_MIN_SIMULATED
            ok = d >= need
            if not ok:
                failures.append(f"highlight vs other ({theme}, {vision}) is {d:.2f}, needs {need:g}")
            rows.append(f"| {theme} | {vision} | {truncate2(d):.2f} | ≥ {need:g} | {'pass' if ok else 'FAIL'} |")
    return "\n".join(rows), results


def check_scales(themed, failures):
    rows = ["| Step | Light | L* | Label | Ratio | Dark | L* | Label | Ratio |",
            "|---|---|---|---|---|---|---|---|---|"]
    for scale in (SEQUENTIAL, DIVERGING):
        for name in scale:
            cells = []
            for theme in THEMES:
                c = color(name, theme, themed, failures)
                if c is None:
                    cells += ["?"] * 4
                    continue
                options = [(contrast(color(l, theme, themed, failures) or c, c), l) for l in LABELS]
                r, best = max(options)
                if truncate2(r) < TEXT_MIN:
                    failures.append(f"{name} ({theme}): no label color reaches 4.5:1")
                cells += [f"`{c}`", f"{lab_of(c)[0]:.1f}", f"`{best.replace('--color-', '')}`",
                          f"{truncate2(r):.2f}:1"]
            rows.append(f"| `{name}` | " + " | ".join(cells) + " |")

    def steps_l(scale, theme, vision):
        cs = [color(n, theme, themed, failures) for n in scale]
        return None if None in cs else [lab_of(c, vision)[0] for c in cs]

    for theme in THEMES:
        for vision in VISIONS:
            seq = steps_l(SEQUENTIAL, theme, vision)
            if seq:
                diffs = [b - a for a, b in zip(seq, seq[1:])]
                increasing = all(d > 0 for d in diffs)
                decreasing = all(d < 0 for d in diffs)
                if not (increasing or decreasing) or min(abs(d) for d in diffs) < SCALE_MIN_STEP_L:
                    failures.append(f"sequential scale ({theme}, {vision}) is not monotonic in L* "
                                    f"with steps ≥ {SCALE_MIN_STEP_L:g}")
            div = steps_l(DIVERGING, theme, vision)
            if div:
                left, right = div[:4], div[3:]
                d_left = [b - a for a, b in zip(left, left[1:])]
                d_right = [b - a for a, b in zip(right, right[1:])]
                toward_mid_up = all(d > 0 for d in d_left) and all(d < 0 for d in d_right)
                toward_mid_down = all(d < 0 for d in d_left) and all(d > 0 for d in d_right)
                small = min(abs(d) for d in d_left + d_right)
                if not (toward_mid_up or toward_mid_down) or small < SCALE_MIN_STEP_L:
                    failures.append(f"diverging scale ({theme}, {vision}) does not change "
                                    f"monotonically toward the midpoint with steps ≥ {SCALE_MIN_STEP_L:g}")
                if vision == "normal":
                    skew = max(abs(div[i] - div[6 - i]) for i in range(3))
                    if skew > DIVERGING_MAX_SKEW_L:
                        failures.append(f"diverging scale ({theme}): mirrored steps differ by "
                                        f"{skew:.1f} L*, more than {DIVERGING_MAX_SKEW_L:g}")
    rows += ["", f"Adjacent steps differ by at least {SCALE_MIN_STEP_L:g} L* and change in one "
                 "direction (sequential) or toward the midpoint (diverging) in normal vision and in "
                 "all three simulations; mirrored diverging steps differ by at most "
                 f"{DIVERGING_MAX_SKEW_L:g} L*."]
    return "\n".join(rows)


# ---------------------------------------------------------------- main


# ------------------------------------------------ section 4 (stage 3, D-049)

TEMPLATE_PARTS = ("Purpose", "Anatomy", "Tokens", "Variants", "States", "Behavior",
                  "Content", "Accessibility", "Don'ts", "Rules and examples")
STATE_KINDS = ("session", "step", "interaction", "component")
ICON_DIFF_MIN = 0.15   # share of combined ink two status icons or markers must differ in (§4.0.2)
SVG_NS = "{http://www.w3.org/2000/svg}"
SVG_NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?|[MLHVACZmlhvacz]")
RAW_LENGTH = re.compile(r"(?<![\w.-])(\d+(?:\.\d+)?)(px|rem|em|ms|ch|vh|vw|vmin|vmax|pt)\b")
RAW_HEX = re.compile(r"(?<![\w&#])#(?:[0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})(?![\w-])")
RAW_FUNCTION = re.compile(r"\b(?:rgba?|hsla?|hwb|oklch|oklab|lab|lch|color)\(")
ICON_REFERENCE = re.compile(r"(?<![\w-])((?:icon|marker)-[a-z0-9]+(?:-[a-z0-9]+)*)")
RULE_HEADING = re.compile(r"\*\*(U\d+|[A-Z]+-\d{2}) — ")


def markdown_tables(text):
    """Every table in text whose lines start at the margin: (header, rows)."""
    lines = text.splitlines()
    tables, i = [], 0
    while i < len(lines):
        if (lines[i].startswith("|") and i + 1 < len(lines)
                and re.fullmatch(r"\|[-:| ]+\|", lines[i + 1].strip())):
            header = [h.lower() for h in table_cells(lines[i])]
            rows, i = [], i + 2
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(dict(zip(header, table_cells(lines[i]))))
                i += 1
            tables.append((header, rows))
        else:
            i += 1
    return tables


def code_spans(cell):
    return re.findall(r"`([^`]+)`", cell)


def between(text, start, end):
    i = text.find(start)
    if i < 0:
        return ""
    j = text.find(end, i + len(start))
    return text[i:] if j < 0 else text[i:j]


def state_lists(doc, failures):
    """§1.6.1 to §1.6.3: names by kind, and the session states' labels."""
    lists, labels = {}, {}
    for kind, heading in (("session", "\n#### 1.6.1 "), ("step", "\n#### 1.6.2 "),
                          ("interaction", "\n#### 1.6.3 ")):
        block = between(doc, heading, "\n#### ")
        names = []
        for header, rows in markdown_tables(block):
            if header and header[0] == "state":
                for row in rows:
                    name = unquote(row["state"])
                    names.append(name)
                    if kind == "session":
                        labels[name] = row.get("label", row.get("example label (english)", "")).strip().strip('"')
        if not names:
            failures.append(f"DESIGN.md §1.6: no {kind} states found")
        lists[kind] = names
    for kind, expected in (("session", SESSION_STATES), ("step", STEP_STATES)):
        if set(lists[kind]) != set(expected):
            failures.append(f"check_tokens.py's {kind} states differ from DESIGN.md §1.6")
    return lists, labels


# A small rasterizer for the sprite: <path> (M L H V A C Z, absolute and
# relative, arcs without rotation) and <circle>, filled (even-odd) or stroked
# (round caps and joins: the distance to the outline).

def _arc_points(x1, y1, rx, ry, large, sweep, x2, y2, n=24):
    """SVG 1.1 appendix F.6.5, for arcs without rotation."""
    if rx == 0 or ry == 0:
        return [(x2, y2)]
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    scale = dx * dx / (rx * rx) + dy * dy / (ry * ry)
    if scale > 1:
        rx, ry = rx * math.sqrt(scale), ry * math.sqrt(scale)
    num = rx * rx * ry * ry - rx * rx * dy * dy - ry * ry * dx * dx
    den = rx * rx * dy * dy + ry * ry * dx * dx
    c = math.sqrt(max(0.0, num / den)) if den else 0.0
    if large == sweep:
        c = -c
    cxp, cyp = c * rx * dy / ry, -c * ry * dx / rx
    cx, cy = cxp + (x1 + x2) / 2, cyp + (y1 + y2) / 2

    def angle(ux, uy, vx, vy):
        return math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
    start = angle(1, 0, (dx - cxp) / rx, (dy - cyp) / ry)
    delta = angle((dx - cxp) / rx, (dy - cyp) / ry, (-dx - cxp) / rx, (-dy - cyp) / ry)
    if not sweep and delta > 0:
        delta -= 2 * math.pi
    elif sweep and delta < 0:
        delta += 2 * math.pi
    return [(cx + rx * math.cos(start + delta * k / n), cy + ry * math.sin(start + delta * k / n))
            for k in range(1, n + 1)]


def parse_svg_path(d):
    """Subpaths of a path's d attribute, as ([(x, y), ...], closed)."""
    toks = SVG_NUMBER.findall(d)
    subpaths, current = [], []
    x = y = sx = sy = 0.0
    i, cmd = 0, None

    def num():
        nonlocal i
        value = float(toks[i])
        i += 1
        return value
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]
            i += 1
        if cmd is None:
            raise ValueError("path data does not start with a command")
        rel, op = cmd.islower(), cmd.upper()
        if op == "M":
            if current:
                subpaths.append((current, False))
            nx, ny = num(), num()
            x, y = (nx + x, ny + y) if rel else (nx, ny)
            sx, sy, current = x, y, [(x, y)]
            cmd = "l" if rel else "L"
        elif op == "L":
            nx, ny = num(), num()
            x, y = (nx + x, ny + y) if rel else (nx, ny)
            current.append((x, y))
        elif op == "H":
            nx = num()
            x = nx + x if rel else nx
            current.append((x, y))
        elif op == "V":
            ny = num()
            y = ny + y if rel else ny
            current.append((x, y))
        elif op == "A":
            rx, ry, rotation, large, sweep, nx, ny = (num() for _ in range(7))
            if rel:
                nx, ny = nx + x, ny + y
            if rotation:
                raise ValueError("rotated arcs are not supported")
            current.extend(_arc_points(x, y, rx, ry, int(large), int(sweep), nx, ny))
            x, y = nx, ny
        elif op == "C":
            x1, y1, x2, y2, nx, ny = (num() for _ in range(6))
            if rel:
                x1, y1, x2, y2, nx, ny = x1 + x, y1 + y, x2 + x, y2 + y, nx + x, ny + y
            for k in range(1, 17):
                t = k / 16
                m = 1 - t
                current.append((m ** 3 * x + 3 * m * m * t * x1 + 3 * m * t * t * x2 + t ** 3 * nx,
                                m ** 3 * y + 3 * m * m * t * y1 + 3 * m * t * t * y2 + t ** 3 * ny))
            x, y = nx, ny
        elif op == "Z":
            subpaths.append((current, True))
            current, x, y, cmd = [], sx, sy, None
        else:
            raise ValueError(f"unsupported path command {cmd}")
    if current:
        subpaths.append((current, False))
    return subpaths


def _segment_distance2(px, py, a, b):
    (ax, ay), (bx, by) = a, b
    vx, vy = bx - ax, by - ay
    length2 = vx * vx + vy * vy
    t = 0 if length2 == 0 else max(0.0, min(1.0, ((px - ax) * vx + (py - ay) * vy) / length2))
    qx, qy = ax + t * vx - px, ay + t * vy - py
    return qx * qx + qy * qy


def _inside_evenodd(px, py, subpaths):
    inside = False
    for pts, _ in subpaths:
        for k in range(len(pts)):
            (x1, y1), (x2, y2) = pts[k], pts[(k + 1) % len(pts)]
            if (y1 > py) != (y2 > py) and px < (x2 - x1) * (py - y1) / (y2 - y1) + x1:
                inside = not inside
    return inside


def symbol_shapes(symbol):
    shapes = []
    for el in symbol:
        tag = el.tag.replace(SVG_NS, "")
        filled = el.get("fill", "currentColor") != "none"
        stroked = el.get("stroke", "none") != "none"
        width = float(el.get("stroke-width", "1"))
        if tag == "circle":
            geometry = tuple(float(el.get(a, "0")) for a in ("cx", "cy", "r"))
        elif tag == "path":
            geometry = parse_svg_path(el.get("d", ""))
        else:
            continue
        shapes.append((tag, geometry, filled, stroked, width))
    return shapes


def _covers(shapes, px, py):
    for tag, geometry, filled, stroked, width in shapes:
        if tag == "circle":
            cx, cy, r = geometry
            d = math.hypot(px - cx, py - cy)
            if (filled and d <= r) or (stroked and abs(d - r) <= width / 2):
                return True
        else:
            if filled and _inside_evenodd(px, py, geometry):
                return True
            if stroked:
                for pts, closed in geometry:
                    segments = list(zip(pts, pts[1:])) + ([(pts[-1], pts[0])] if closed else [])
                    if any(_segment_distance2(px, py, a, b) <= (width / 2) ** 2 for a, b in segments):
                        return True
    return False


def coverage(shapes, pixels=16, samples_per_unit=4):
    """Ink per pixel (0 to 1) of a 16-unit symbol drawn `pixels` wide."""
    unit = 16 / pixels
    ss = max(1, round(samples_per_unit * unit))
    out = []
    for j in range(pixels):
        for i in range(pixels):
            hits = sum(_covers(shapes, (i + (si + 0.5) / ss) * unit, (j + (sj + 0.5) / ss) * unit)
                       for sj in range(ss) for si in range(ss))
            out.append(hits / (ss * ss))
    return out


def ink_difference(a, b):
    """Share of the combined ink that differs between two coverages."""
    union = sum(max(x, y) for x, y in zip(a, b))
    return sum(abs(x - y) for x, y in zip(a, b)) / union if union else 0.0


def raster_self_test():
    problems = []
    cases = [
        ("filled square", '<path d="M2 2H14V14H2Z" fill="currentColor"/>', 144.0),
        ("filled circle", '<circle cx="8" cy="8" r="7" fill="currentColor"/>', math.pi * 49),
        ("stroked line with round caps", '<path d="M4 8H12" fill="none" stroke="currentColor" '
         'stroke-width="1.5"/>', 8 * 1.5 + math.pi * 0.75 ** 2),
        ("even-odd hole", '<path d="M2 2H14V14H2ZM5 5H11V11H5Z" fill="currentColor" '
         'fill-rule="evenodd"/>', 144.0 - 36.0),
        ("arc ring", '<path d="M8 1A7 7 0 1 0 8 15A7 7 0 1 0 8 1ZM8 4.5A3.5 3.5 0 1 0 8 11.5'
         'A3.5 3.5 0 1 0 8 4.5Z" fill="currentColor" fill-rule="evenodd"/>', math.pi * (49 - 12.25)),
    ]
    for name, body, area in cases:
        symbol = ET.fromstring(f'<symbol xmlns="http://www.w3.org/2000/svg">{body}</symbol>')
        got = sum(coverage(symbol_shapes(symbol)))
        if abs(got - area) > 0.03 * area:
            problems.append(f"rasterizer: {name} covers {got:.1f} units², expected {area:.1f}")
    return problems


def sprite_symbols(s4, failures):
    m = re.search(r"<!-- icon-sprite -->\n```html\n(.*?)\n```", s4, re.S)
    if not m:
        failures.append("DESIGN.md §4.0.2: no icon sprite block")
        return {}, (0, 0)
    try:
        root = ET.fromstring(m.group(1))
    except ET.ParseError as e:
        failures.append(f"DESIGN.md §4.0.2: the icon sprite is not valid XML: {e}")
        return {}, m.span()
    symbols = {}
    for child in root:
        sid = child.get("id", "")
        if child.tag != SVG_NS + "symbol" or not re.fullmatch(r"(?:icon|marker)-[a-z0-9-]+", sid):
            failures.append(f"icon sprite: {child.tag} {sid!r} is not an icon-* or marker-* symbol")
            continue
        if sid in symbols:
            failures.append(f"icon sprite: {sid} is defined twice")
        symbols[sid] = child
    return symbols, m.span()


def check_sprite(symbols, failures):
    for sid, symbol in symbols.items():
        if symbol.get("viewBox") != "0 0 16 16":
            failures.append(f"{sid}: viewBox must be 0 0 16 16")
        for el in symbol:
            tag = el.tag.replace(SVG_NS, "")
            if tag not in ("path", "circle"):
                failures.append(f"{sid}: <{tag}> is not allowed; use <path> or <circle>")
                continue
            if "transform" in el.attrib:
                failures.append(f"{sid}: transforms are not allowed")
            fill, stroke = el.get("fill"), el.get("stroke", "none")
            if fill not in ("currentColor", "none"):
                failures.append(f"{sid}: fill must be set to currentColor or none, not {fill!r}")
            if stroke not in ("currentColor", "none"):
                failures.append(f"{sid}: stroke must be currentColor or none, not {stroke!r}")
            if el.get("fill-rule", "evenodd") != "evenodd":
                failures.append(f"{sid}: fill-rule must be evenodd")
            if stroke == "currentColor":
                if sid.startswith("marker-"):
                    failures.append(f"{sid}: chart markers are filled shapes only")
                if el.get("stroke-width") != "1.5":
                    failures.append(f"{sid}: stroke-width must be 1.5")
                if tag == "path" and (el.get("stroke-linecap") != "round"
                                      or el.get("stroke-linejoin") != "round"):
                    failures.append(f"{sid}: stroked paths need round caps and joins")
            if tag == "path" and fill == "currentColor":
                try:
                    if len(parse_svg_path(el.get("d", ""))) > 1 and el.get("fill-rule") != "evenodd":
                        failures.append(f"{sid}: a filled path with several subpaths needs fill-rule=\"evenodd\"")
                except (ValueError, IndexError) as e:
                    failures.append(f"{sid}: path data: {e}")
        try:
            ink = coverage(symbol_shapes(symbol))
        except (ValueError, IndexError) as e:
            failures.append(f"{sid}: cannot rasterize: {e}")
            continue
        outside = sum(ink[j * 16 + i] for j in range(16) for i in range(16) if i in (0, 15) or j in (0, 15))
        if outside > 0:
            failures.append(f"{sid}: draws in the outer unit (live area is 1 to 15)")
        if sum(ink) == 0:
            failures.append(f"{sid}: draws nothing")


def closest_pair(names, symbols, pixels, failures, what):
    ink = {}
    for n in names:
        try:
            ink[n] = coverage(symbol_shapes(symbols[n]), pixels)
        except (ValueError, IndexError):
            pass
    best = (1.0, "", "")
    for a, b in itertools.combinations(sorted(ink), 2):
        d = ink_difference(ink[a], ink[b])
        if d < ICON_DIFF_MIN:
            failures.append(f"{what} {a} and {b} differ in only {d:.1%} of their ink (need {ICON_DIFF_MIN:.0%})")
        best = min(best, (d, a, b))
    return best


def pixels_of(name, themed, failures):
    value = resolve(name, themed["light"], failures) or ""
    m = re.fullmatch(r"(\d+(?:\.\d+)?)(px|rem)", value)
    if not m:
        failures.append(f"{name} must be in px or rem to rasterize at it")
        return 16
    return round(float(m.group(1)) * (16 if m.group(2) == "rem" else 1))


def check_status_table(s4, lists, labels, symbols, themed, failures):
    status = between(s4, "\n#### 4.0.1 ", "\n#### 4.0.2 ")
    seen = {"session": [], "step": []}
    icons = set()
    found_status = found_interaction = False
    for header, rows in markdown_tables(status):
        if header[:4] == ["state", "list", "icon", "label"]:
            found_status = True
            for row in rows:
                name, kind = unquote(row["state"]), row["list"].strip()
                icon, token = unquote(row["icon"]), unquote(row.get("color token", ""))
                if kind in seen:
                    seen[kind].append(name)
                    expected = f"--color-{kind}-{name}"
                elif kind == "notice":
                    expected = f"--color-notice-{name}-fg"
                else:
                    failures.append(f"§4.0.1: {name} has list {kind!r}; use session, step or notice")
                    continue
                if token != expected:
                    failures.append(f"§4.0.1: {name} ({kind}) uses {token}, expected {expected}")
                if icon not in symbols:
                    failures.append(f"§4.0.1: {name} ({kind}) uses {icon}, which is not in the sprite")
                icons.add(icon)
                for theme in THEMES:
                    m = re.fullmatch(r"var\(--color-tone-([a-z]+)-fg\)", themed[theme].get(token, "").strip())
                    if not m or m.group(1) != row.get("tone", "").strip():
                        failures.append(f"§4.0.1: {name} ({kind}) says tone {row.get('tone')!r}, "
                                        f"but {token} is {themed[theme].get(token)!r} in {theme}")
                if kind == "session" and labels.get(name) and row["label"].strip() != labels[name]:
                    failures.append(f"§4.0.1: the label of {name} differs from §1.6.1 ({labels[name]!r})")
        elif header[:2] == ["state", "treatment"]:
            found_interaction = True
            names = [unquote(r["state"]) for r in rows]
            if sorted(names) != sorted(lists["interaction"]):
                failures.append("§4.0.1: the interaction table does not match §1.6.3 exactly")
    if not found_status:
        failures.append("§4.0.1: no status indicator table")
    if not found_interaction:
        failures.append("§4.0.1: no interaction state table")
    for kind in seen:
        counts = Counter(seen[kind])
        for name in lists[kind]:
            if counts[name] != 1:
                failures.append(f"§4.0.1: {kind} state {name} appears {counts[name]} times (need exactly 1)")
        for name in sorted(set(counts) - set(lists[kind])):
            failures.append(f"§4.0.1: {name} is not a {kind} state in §1.6")
    return icons


def check_entries(s4, lists, failures):
    """§4.1 to §4.10: the template parts in order, and the States tables."""
    parts = re.split(r"^### 4\.(\d+) .*$", s4, flags=re.M)
    entries = {int(parts[k]): parts[k + 1] for k in range(1, len(parts) - 1, 2)}
    lifecycle = {n for kind in ("session", "step", "interaction") for n in lists[kind]}
    owner, state_count = {}, 0
    label_re = re.compile(r"^\*\*(" + "|".join(re.escape(p) for p in TEMPLATE_PARTS) + r")\.\*\*", re.M)
    for number in range(1, 11):
        text = entries.get(number)
        if text is None:
            failures.append(f"§4.{number} is missing")
            continue
        found = label_re.findall(text)
        if found != list(TEMPLATE_PARTS):
            failures.append(f"§4.{number}: template parts are {found}, expected {list(TEMPLATE_PARTS)} in that order")
        if "```text" not in between(text, "**Anatomy.**", "**Tokens.**"):
            failures.append(f"§4.{number}: the anatomy has no text diagram")
        tables = [rows for header, rows in markdown_tables(between(text, "**States.**", "**Behavior.**"))
                  if header[:2] == ["state", "kind"]]
        if not tables:
            failures.append(f"§4.{number}: no States table with State and Kind columns")
            continue
        here = set()
        for row in tables[0]:
            names, kind = code_spans(row["state"]), row["kind"].strip()
            if not names:
                failures.append(f"§4.{number}: a States row names no state")
            if kind not in STATE_KINDS:
                failures.append(f"§4.{number}: kind {kind!r} is not one of {', '.join(STATE_KINDS)}")
                continue
            if not row.get("visual", "").strip() or not row.get("text", "").strip():
                failures.append(f"§4.{number}: {', '.join(names)} needs a visual and a text (— when there is none)")
            for name in names:
                state_count += 1
                if name in here:
                    failures.append(f"§4.{number}: {name} is listed twice")
                here.add(name)
                if kind != "component":
                    if name not in lists[kind]:
                        failures.append(f"§4.{number}: {name} is not a {kind} state in §1.6")
                elif name in lifecycle:
                    failures.append(f"§4.{number}: component state {name} collides with a §1.6 state")
                elif owner.setdefault(name, number) != number:
                    failures.append(f"§4.{number}: component state {name} is already declared in §4.{owner[name]}")
    return state_count, len(owner)


def check_rules(doc, failures):
    line = next((l for l in doc.splitlines() if "Prefixes:" in l), "")
    prefixes = set(re.findall(r"`([A-Z]+)`", line.split("Prefixes:", 1)[-1]))
    if not prefixes:
        failures.append("DESIGN.md §0.1: no Prefixes line")
    lines = doc.splitlines()
    seen = set()
    for i, text in enumerate(lines):
        m = RULE_HEADING.match(text)
        if not m:
            continue
        rule = m.group(1)
        prefix = "U" if re.fullmatch(r"U\d+", rule) else rule.split("-")[0]
        if prefix not in prefixes:
            failures.append(f"{rule}: prefix {prefix} is not listed in §0.1")
        if rule in seen:
            failures.append(f"{rule} is used twice")
        seen.add(rule)
        block = []
        for nxt in lines[i + 1:]:
            if RULE_HEADING.match(nxt) or nxt.startswith(("#", "---", "<!--")):
                break
            block.append(nxt)
        good = [l for l in block if l.startswith("- **Good:**")]
        bad = [l for l in block if l.startswith("- **Bad:**")]
        if not good:
            failures.append(f"{rule} has no Good example")
        if not bad:
            failures.append(f"{rule} has no Bad example")
        elif not all("*Why:*" in l for l in bad):
            failures.append(f"{rule}: a Bad example has no *Why:*")
    return len(seen)


def check_raw_values(s4, sprite_span, themed, failures):
    breakpoints = {norm(v) for k, v in themed["light"].items() if k.startswith("--breakpoint-")}
    text = s4[:sprite_span[0]] + s4[sprite_span[1]:]
    for line in text.splitlines():
        if "**Bad:**" in line:
            continue
        for hit in RAW_HEX.findall(line) + RAW_FUNCTION.findall(line):
            failures.append(f"§4 has a raw color {hit!r}: use a token")
        for m in RAW_LENGTH.finditer(line):
            value = m.group(0)
            in_media = re.search(r"@media \([a-z-]+: " + re.escape(value) + r"\)", line)
            if not (in_media and norm(value) in breakpoints):
                failures.append(f"§4 has a raw value {value!r}: use a token")


def check_icon_mentions(s4, sprite_span, symbols, failures):
    text = s4[:sprite_span[0]] + s4[sprite_span[1]:]
    for line in text.splitlines():
        if "**Bad:**" in line:
            continue
        for name in ICON_REFERENCE.findall(line):
            if name not in symbols:
                failures.append(f"§4 names {name}, which is not in the icon sprite")


def check_layout(themed, failures):
    def size(name, unit):
        value = resolve(name, themed["light"], failures) or ""
        m = re.fullmatch(r"(\d+(?:\.\d+)?)" + unit, value)
        if not m:
            failures.append(f"{name} must be in {unit}")
            return 0.0
        return float(m.group(1))
    # Media query em and rem both start from the browser's default font size.
    two = size("--breakpoint-two-column", "em")
    three = size("--breakpoint-three-column", "em")
    side, steps = size("--size-region-side", "rem"), size("--size-region-steps", "rem")
    detail = size("--size-region-detail-min", "rem")
    if not two < three:
        failures.append("--breakpoint-two-column must be smaller than --breakpoint-three-column")
    if three - side - steps < detail:
        failures.append(f"at --breakpoint-three-column, step detail gets {three - side - steps}rem, "
                        f"less than --size-region-detail-min")
    if two - side < detail:
        failures.append(f"at --breakpoint-two-column, step detail gets {two - side}rem, "
                        f"less than --size-region-detail-min")


def check_components(doc, themed, failures):
    """Everything §4 states that a script can check. Returns the icons table and counts."""
    s4 = between(doc, "\n## 4. ", "\n## 5. ")
    if not s4:
        failures.append("DESIGN.md has no section 4")
        return "", {}
    lists, labels = state_lists(doc, failures)
    symbols, span = sprite_symbols(s4, failures)
    check_sprite(symbols, failures)
    status_icons = check_status_table(s4, lists, labels, symbols, themed, failures)
    states, component_states = check_entries(s4, lists, failures)
    rules = check_rules(doc, failures)
    check_raw_values(s4, span, themed, failures)
    check_icon_mentions(s4, span, symbols, failures)
    check_layout(themed, failures)

    rows = ["| Set | Symbols | Drawn at | Smallest ink difference | Between | Required | Result |",
            "|---|---|---|---|---|---|---|"]
    markers = sorted(n for n in symbols if n.startswith("marker-"))
    for label, names, size_token in (("Status icons", sorted(status_icons & symbols.keys()), "--size-icon"),
                                     ("Chart markers", markers, "--size-chart-marker")):
        px = pixels_of(size_token, themed, failures)
        d, a, b = closest_pair(names, symbols, px, failures, label.lower()[:-1])
        result = "pass" if d >= ICON_DIFF_MIN else "fail"
        shown = math.floor(d * 1000) / 10
        rows.append(f"| {label} | {len(names)} | `{size_token}` ({px} px) | {shown:.1f}% | "
                    f"`{a}`, `{b}` | ≥ {ICON_DIFF_MIN:.0%} | {result} |")
    tokens_named = set(re.findall(TOKEN_REFERENCE, s4))
    counts = {"components": 10, "states": states, "component states": component_states,
              "rules": rules, "symbols": len(symbols), "tokens named in §4": len(tokens_named)}
    return "\n".join(rows), counts


# ---------------------------------------------------------------- the preview's contrast block

def preview_contrast(themed, failures):
    """The generated block of preview.html (§5): every color token with its value in each
    theme, then every required pair with its ratio in each theme. Swatches use var() only.
    Tone tokens are painted through the first token that aliases them (TOKEN-01)."""
    light = themed["light"]
    names = [n for n in light if n.startswith("--color-")]
    alias = {}
    for n in names:
        m = re.fullmatch(r"var\((--color-tone-[a-z0-9-]+)\)", light[n].strip())
        if m and not n.startswith("--color-tone-"):
            alias.setdefault(m.group(1), n)

    def paint(n):
        return alias.get(n, n)

    def value(n, theme):
        v = resolve(n, themed[theme], failures)
        return html.escape(v.upper() if v and v.startswith("#") else (v or "?"))

    out = ['<h4 class="t-label" id="color-tokens">Color tokens</h4>',
           '<div class="scroll" role="region" aria-labelledby="color-tokens" tabindex="0">',
           '<table class="ref-table">',
           '<thead><tr><th scope="col">Token</th><th scope="col">Swatch</th><th scope="col">Light</th>'
           '<th scope="col">Dark</th></tr></thead>',
           "<tbody>"]
    for n in names:
        note = ""
        if paint(n) != n:
            note = f' <span class="t-caption secondary">shown through <code>{paint(n)}</code></span>'
        out.append(f'<tr><td><code>{n}</code>{note}</td>'
                   f'<td><span class="swatch-chip" style="background-color: var({paint(n)})"></span></td>'
                   f'<td><code>{value(n, "light")}</code></td><td><code>{value(n, "dark")}</code></td></tr>')
    out += ["</tbody>", "</table>", "</div>"]

    label = {"text": "4.5:1", "non-text": "3:1", "exempt": "none (disabled)"}
    pairs = required_pairs()
    out += ['<h4 class="t-label" id="contrast-pairs" style="margin-top: var(--space-5)">Contrast pairs</h4>',
            f'<p class="t-caption secondary">{len(pairs)} pairs, each in both themes.</p>',
            '<div class="scroll" role="region" aria-labelledby="contrast-pairs" tabindex="0">',
            '<table class="ref-table">',
            '<thead><tr><th scope="col">Sample</th><th scope="col">Foreground</th><th scope="col">Background</th>'
            '<th scope="col" class="n">Light</th><th scope="col" class="n">Dark</th><th scope="col" class="n">Required</th></tr></thead>',
            "<tbody>"]
    for fg, bg, kind in pairs:
        ratios = []
        for theme in THEMES:
            f, b = color(fg, theme, themed, failures), color(bg, theme, themed, failures)
            ratios.append(f"{truncate2(contrast(f, b)):.2f}:1" if f and b else "?")
        if kind == "non-text":
            sample = (f'<span class="swatch-pair" style="background-color: var({paint(bg)})">'
                      f'<span class="swatch-mark" style="background-color: var({paint(fg)})"></span></span>')
        else:
            sample = (f'<span class="swatch-pair" style="color: var({paint(fg)}); '
                      f'background-color: var({paint(bg)})">Aa 123</span>')
        out.append(f'<tr><td>{sample}</td><td><code>{fg}</code></td><td><code>{bg}</code></td>'
                   f'<td class="n">{ratios[0]}</td><td class="n">{ratios[1]}</td><td class="n">{label[kind]}</td></tr>')
    out += ["</tbody>", "</table>", "</div>"]
    return "\n".join(out)


def replace_block(text, key, block, write, where, failures):
    pattern = re.compile(rf"<!-- generated:{re.escape(key)} -->\n.*?\n<!-- /generated:{re.escape(key)} -->", re.S)
    found = pattern.search(text)
    if write and found:
        return text[:found.start()] + block + text[found.end():]
    if not found:
        failures.append(f"{where} has no generated:{key} block")
    elif found.group(0) != block:
        failures.append(f"{where} generated:{key} block is out of date: run with --write")
    return text


def generated_block(key, body):
    return f"<!-- generated:{key} -->\n{body}\n<!-- /generated:{key} -->"


def load_preview_checks():
    """scripts/check_preview.py, loaded by path (python3 -I leaves the script's folder off sys.path)."""
    path = Path(__file__).resolve().with_name("check_preview.py")
    spec = importlib.util.spec_from_file_location("check_preview", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_texts():
    texts = {}
    for name in ("DESIGN.md", "tokens.css", "preview.html", "DECISIONS.md", "CLAUDE.md", "README.md"):
        path = ROOT / name
        if path.exists():
            texts[name] = path.read_text(encoding="utf-8")
    return texts


def run_self_test():
    """The math, the rasterizer, and checks a to g on broken copies held in memory."""
    problems = self_test() + raster_self_test()
    print("Self-test: each check runs on a copy of a file broken on purpose, held in memory.")
    cases, preview_problems = load_preview_checks().self_test(sys.modules[__name__], read_texts())
    problems += preview_problems
    if problems:
        print(f"\n{len(problems)} self-test problem(s):")
        for p in problems:
            print("  -", p)
        return 2
    print(f"\nSelf-test passes: the math and the rasterizer reproduce known values, and "
          f"each of the {cases} broken copies made its check fail.")
    return 0


def main(argv):
    write = "--write" in argv[1:]
    if "--self-test" in argv[1:]:
        return run_self_test()
    problems = self_test() + raster_self_test()
    if problems:
        print("Self-test failed; results would not be trustworthy:")
        for p in problems:
            print("  -", p)
        return 2

    failures = []
    css = CSS_PATH.read_text(encoding="utf-8")
    doc = DOC_PATH.read_text(encoding="utf-8")
    blocks = parse_css(css, failures)
    doc_tokens = parse_doc_tokens(doc, failures)
    themed = check_values(blocks, doc_tokens, doc, failures)

    contrast_table, lowest = check_contrast(themed, failures)
    tables = {
        "contrast": contrast_table,
        "states": check_states(themed, failures),
        "color-vision": check_color_vision(themed, failures)[0],
        "scales": check_scales(themed, failures),
    }
    icons_table, counts = check_components(doc, themed, failures)
    tables["icons"] = icons_table

    for key, body in tables.items():
        block = generated_block(key, body)
        pattern = re.compile(rf"<!-- generated:{re.escape(key)} -->\n.*?\n<!-- /generated:{re.escape(key)} -->", re.S)
        found = pattern.search(doc)
        if write and found:
            doc = doc[:found.start()] + block + doc[found.end():]
        elif not found:
            failures.append(f"DESIGN.md has no generated:{key} block")
        elif found.group(0) != block:
            failures.append(f"DESIGN.md generated:{key} block is out of date: run with --write or paste the output")
        print(f"\n## {key}\n\n{block}\n")
    if write:
        DOC_PATH.write_text(doc, encoding="utf-8")
        print("Wrote the generated tables into DESIGN.md.")

    if PREVIEW_PATH.exists():
        preview = PREVIEW_PATH.read_text(encoding="utf-8")
        block = generated_block("preview-contrast", preview_contrast(themed, failures))
        updated = replace_block(preview, "preview-contrast", block, write, "preview.html", failures)
        if write and updated != preview:
            PREVIEW_PATH.write_text(updated, encoding="utf-8")
            print("Wrote the contrast block into preview.html.")
    else:
        failures.append("preview.html is missing (§5)")

    preview_counts = {}
    if PREVIEW_PATH.exists():
        texts = read_texts()
        texts.update({"DESIGN.md": doc, "tokens.css": css})
        if write:
            texts["preview.html"] = PREVIEW_PATH.read_text(encoding="utf-8")
        preview_failures, preview_counts = load_preview_checks().run(sys.modules[__name__], texts)
        failures += preview_failures

    print(f"Tokens checked: {len(doc_tokens)}. Contrast pairs: {len(required_pairs())} per theme.")
    print("Section 4: " + ", ".join(f"{v} {k}" for k, v in counts.items()) + ".")
    if preview_counts:
        print("Preview and cross-references (checks a to g): "
              + ", ".join(f"{v} {k}" for k, v in preview_counts.items()) + ".")
    for theme in THEMES:
        r, pair = lowest[theme]
        print(f"Lowest required contrast, {theme}: {r:.2f}:1 ({pair})")
    if failures:
        print(f"\n{len(failures)} problem(s):")
        for f in failures:
            print("  -", f)
        return 1
    print("\nAll checks pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
