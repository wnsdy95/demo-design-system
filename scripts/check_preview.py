#!/usr/bin/env python3
"""Check preview.html against DESIGN.md, and the cross-references between the
repository's documents (DESIGN.md §6).

scripts/check_tokens.py loads this file and runs it, so one command runs every
check: `python3 -I scripts/check_tokens.py`. This file is not run on its own.
Each failure names the file, the place (a line or a section) and, in square
brackets, the rule it enforces.

a. Coverage (§4.0 Component IDs, §5.4, D-056, D-061). Every component in the
   §4.0 table has samples. Every state its States column names, and every
   variant its Variants column names, has a <figure> with matching
   data-component and data-state, or an element with data-variant. A
   component, state or variant on the page that the document does not define
   fails, and so does a caption that does not name its sample's attributes.
b. Tokens only (U2, TOKEN-01, LAYOUT-02, §5.2). The page's CSS, its <style>
   element and its style attributes, has no color literals and no numbers
   other than the exceptions table of §5.2. Every var(--…) is a token in
   tokens.css or a page property listed in §5.2. Media queries use breakpoint
   values. Styles the script sets contain no lengths or colors.
c. Self-contained (§5.1). tokens.css is the only file the page loads; the
   only URL is the SVG namespace; the script uses no network or storage API.
d. Structure (§5.2). Ids are unique; every id reference resolves; headings
   start at one h1 and never skip a level; the landmarks §5.2 names exist; the
   skip link comes first; every element is closed.
e. Direction (TYPE-07). In result-table and chart-card samples every column
   name and text value carries dir="auto" on its cell or inside it, and
   number cells do not. The script writes text only through dataText(), which
   sets dir="auto", and uiText(); SVG text with dir="auto" gets
   unicode-bidi: plaintext. The CSS uses no physical left or right property
   or value where a logical one exists.
f. Motion (MOTION-01, MOTION-03). Every transition and animation takes its
   duration and easing from motion tokens, and the reduced-motion block of
   tokens.css sets each of those durations to 0ms. The script animates
   nothing itself.
g. Cross-references (§0.1). Every rule ID, token, D-number, Q-number and §
   number cited in DESIGN.md, DECISIONS.md, CLAUDE.md and README.md exists.

self_test() runs each check on copies of the files that are broken on purpose
and held in memory, and reports any check that does not fail on its copy.
Python standard library only.
"""

import bisect
import re
from html.parser import HTMLParser

PAGE = "preview.html"
DOC = "DESIGN.md"
CSS = "tokens.css"
LOG = "DECISIONS.md"
DOCS = ("DESIGN.md", "DECISIONS.md", "CLAUDE.md", "README.md")
SVG_NAMESPACE = "http://www.w3.org/2000/svg"


# ---------------------------------------------------------------- the page as a tree

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}


class Node:
    __slots__ = ("tag", "attrs", "line", "parent", "children")

    def __init__(self, tag, attrs, line, parent):
        self.tag, self.attrs, self.line, self.parent, self.children = tag, attrs, line, parent, []

    def get(self, name, default=None):
        value = self.attrs.get(name, default)
        return "" if value is None and name in self.attrs else value

    def classes(self):
        return (self.get("class") or "").split()

    def ancestors(self):
        node = self.parent
        while node is not None:
            yield node
            node = node.parent

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def text(self):
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)

    def texts(self):
        """Each piece of text with the element that holds it."""
        for child in self.children:
            if isinstance(child, str):
                yield child, self
            else:
                yield from child.texts()


class _Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#document", {}, 1, None)
        self.current = self.root
        self.errors = []

    def handle_starttag(self, tag, attrs):
        node = Node(tag, dict(attrs), self.getpos()[0], self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, dict(attrs), self.getpos()[0], self.current))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        node = self.current
        while node is not self.root and node.tag != tag:
            node = node.parent
        line = self.getpos()[0]
        if node is self.root:
            self.errors.append((line, f"</{tag}> closes no open element"))
            return
        if node is not self.current:
            self.errors.append((line, f"<{self.current.tag}> from line {self.current.line} is not closed before </{tag}>"))
        self.current = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


class Page:
    def __init__(self, text):
        parser = _Parser()
        parser.feed(text)
        parser.close()
        self.text = text
        self.root = parser.root
        self.errors = list(parser.errors)
        node = parser.current
        while node is not self.root:
            self.errors.append((node.line, f"<{node.tag}> is never closed"))
            node = node.parent
        self.nodes = list(self.root.walk())[1:]
        self.ids = {}
        for n in self.nodes:
            if n.get("id"):
                self.ids.setdefault(n.get("id"), []).append(n)
        scripts = [n for n in self.nodes if n.tag == "script" and n.get("type") in (None, "", "text/javascript")]
        self.script = Script(scripts[0].text(), scripts[0].line) if scripts else Script("", 1)
        self.script_count = len(scripts)


# ---------------------------------------------------------------- the script, without comments and strings

class Script:
    """The page's script, with comments and string contents blanked out (lines kept)."""

    def __init__(self, text, first_line):
        self.text, self.first_line = text, first_line
        code, strings = list(text), []
        i, n, prev = 0, len(text), ""
        while i < n:
            ch = text[i]
            if text.startswith("//", i):
                j = text.find("\n", i)
                j = n if j < 0 else j
                code[i:j] = " " * (j - i)
                i = j
                continue
            if text.startswith("/*", i):
                j = text.find("*/", i + 2)
                j = n if j < 0 else j + 2
                code[i:j] = [c if c == "\n" else " " for c in text[i:j]]
                i = j
                continue
            if ch in "'\"`":
                j = i + 1
                while j < n and text[j] != ch:
                    j += 2 if text[j] == "\\" else 1
                strings.append((i, text[i + 1:j]))
                code[i + 1:j] = [c if c == "\n" else " " for c in text[i + 1:j]]
                i, prev = j + 1, "x"
                continue
            if ch == "/" and (prev == "" or prev in "(,=:[!&|?{};+-*%<>~^"):
                j, in_class = i + 1, False
                while j < n and (in_class or text[j] != "/"):
                    if text[j] == "\\":
                        j += 1
                    elif text[j] == "[":
                        in_class = True
                    elif text[j] == "]":
                        in_class = False
                    j += 1
                code[i + 1:j] = " " * (j - i - 1)
                i, prev = j + 1, "x"
                continue
            if not ch.isspace():
                prev = ch
            i += 1
        self.code = "".join(code)
        self.strings = strings

    def line(self, offset):
        return self.first_line + self.text.count("\n", 0, offset)

    def function_body(self, name):
        """(start, end) of the body of `function name(...) {...}`, or None."""
        m = re.search(r"\bfunction\s+" + re.escape(name) + r"\s*\([^)]*\)\s*\{", self.code)
        if not m:
            return None
        depth, i = 1, m.end()
        while i < len(self.code) and depth:
            depth += {"{": 1, "}": -1}.get(self.code[i], 0)
            i += 1
        return m.start(), i


# ---------------------------------------------------------------- CSS

NAMED_COLORS = set("""aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue
blueviolet brown burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk crimson cyan
darkblue darkcyan darkgoldenrod darkgray darkgreen darkgrey darkkhaki darkmagenta darkolivegreen
darkorange darkorchid darkred darksalmon darkseagreen darkslateblue darkslategray darkslategrey
darkturquoise darkviolet deeppink deepskyblue dimgray dimgrey dodgerblue firebrick floralwhite
forestgreen fuchsia gainsboro ghostwhite gold goldenrod gray green greenyellow grey honeydew hotpink
indianred indigo ivory khaki lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral
lightcyan lightgoldenrodyellow lightgray lightgreen lightgrey lightpink lightsalmon lightseagreen
lightskyblue lightslategray lightslategrey lightsteelblue lightyellow lime limegreen linen magenta
maroon mediumaquamarine mediumblue mediumorchid mediumpurple mediumseagreen mediumslateblue
mediumspringgreen mediumturquoise mediumvioletred midnightblue mintcream mistyrose moccasin
navajowhite navy oldlace olive olivedrab orange orangered orchid palegoldenrod palegreen
paleturquoise palevioletred papayawhip peachpuff peru pink plum powderblue purple rebeccapurple red
rosybrown royalblue saddlebrown salmon sandybrown seagreen seashell sienna silver skyblue slateblue
slategray slategrey snow springgreen steelblue tan teal thistle tomato turquoise violet wheat white
whitesmoke yellow yellowgreen canvas canvastext linktext visitedtext activetext buttonface
buttontext buttonborder field fieldtext highlight highlighttext mark marktext graytext""".split())
NUMBER = re.compile(r"(?<![\w#.-])[-+]?(?:\d+\.?\d*|\.\d+)(?:[a-z]+|%)?", re.I)
TIME = re.compile(r"(?<![\w#.-])[-+]?(?:\d+\.?\d*|\.\d+)m?s\b", re.I)


class Decl:
    __slots__ = ("prop", "value", "line", "context", "where")

    def __init__(self, prop, value, line, context, where):
        self.prop, self.value, self.line, self.context, self.where = prop, value, line, context, where

    @property
    def selector(self):
        return self.context[-1] if self.context else ""


def css_walk(text, first_line, where):
    """Declarations and @media preludes in a piece of CSS, with their lines."""
    text = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    breaks = [i for i, c in enumerate(text) if c == "\n"]
    line_of = lambda offset: first_line + bisect.bisect_left(breaks, offset)
    decls, media, stack, start = [], [], [], 0
    for i, ch in enumerate(text):
        if ch == "{":
            prelude = text[start:i].strip()
            if prelude.startswith("@media"):
                media.append((prelude, line_of(start + len(text[start:i]) - len(text[start:i].lstrip()))))
            stack.append(prelude)
            start = i + 1
        elif ch in ";}":
            piece = text[start:i]
            if ":" in piece and stack and not stack[-1].startswith("@"):
                prop, _, value = piece.partition(":")
                offset = start + len(piece) - len(piece.lstrip())
                decls.append(Decl(prop.strip().lower(), value.strip(), line_of(offset), tuple(stack), where))
            if ch == "}" and stack:
                stack.pop()
            start = i + 1
    return decls, media


def page_css(page):
    """Every declaration of the <style> element and the style attributes, and the @media preludes."""
    decls, media = [], []
    for n in page.nodes:
        if n.tag == "style":
            d, m = css_walk(n.text(), n.line, f"{PAGE} <style>")
            decls += d
            media += m
        elif n.get("style"):
            d, _ = css_walk("x{" + n.get("style") + "}", n.line, f"{PAGE} style attribute of <{n.tag}>")
            decls += d
    return decls, media


def bare(value):
    """A CSS value without custom property names, strings and url()."""
    value = re.sub(r"\"[^\"]*\"|'[^']*'", "", value)
    return re.sub(r"--[\w-]+", "", value)


def split_top(value, sep=","):
    parts, depth, start = [], 0, 0
    for i, ch in enumerate(value):
        depth += {"(": 1, ")": -1}.get(ch, 0)
        if ch == sep and depth == 0:
            parts.append(value[start:i])
            start = i + 1
    parts.append(value[start:])
    return [p.strip() for p in parts]


# ---------------------------------------------------------------- what DESIGN.md defines

class Doc:
    def __init__(self, ct, texts, failures):
        self.ct = ct
        doc = texts[DOC]
        self.text = doc
        self.lists, _ = ct.state_lists(doc, [])
        s4 = ct.between(doc, "\n## 4. ", "\n## 5. ")
        parts = re.split(r"^### 4\.(\d+) .*$", s4, flags=re.M)
        self.entries = {f"4.{parts[k]}": parts[k + 1] for k in range(1, len(parts) - 1, 2)}
        for sub in re.findall(r"^#### (4\.0\.\d+) ", s4, flags=re.M):
            m = re.search(r"^#### " + re.escape(sub) + r" .*?(?=^#{2,4} |\Z)", s4, flags=re.M | re.S)
            self.entries[sub] = m.group(0)
        self.components = {}
        self.id_table(ct, s4, failures)
        s52 = ct.between(doc, "\n### 5.2 ", "\n### ")
        self.exceptions = self.exception_table(ct, s52, failures)
        bullet = next((l for l in s52.splitlines() if l.startswith("- **Page properties.**")), "")
        self.page_properties = set(re.findall(r"`(--[\w-]+)`", bullet))
        if not bullet:
            failures.append(f"{DOC} §5.2: no **Page properties.** item listing the custom properties the page declares [§5.2]")
        bullet = next((l for l in s52.splitlines() if "Landmarks:" in l), "")
        self.landmarks = re.findall(r"`([a-z]+)`", bullet.split("Landmarks:", 1)[-1].split(".")[0])
        if not self.landmarks:
            failures.append(f"{DOC} §5.2: no Landmarks sentence naming each landmark's role in backticks [§5.2]")

    def id_table(self, ct, s4, failures):
        block = ct.between(s4, "**Component IDs.**", "\n#### ")
        tables = [rows for header, rows in ct.markdown_tables(block) if "id" in header]
        if not tables:
            failures.append(f"{DOC} §4.0: no Component IDs table [D-056]")
            return
        header = ct.markdown_tables(block)[0][0]
        for column in ("states", "variants"):
            if column not in header:
                failures.append(f"{DOC} §4.0 Component IDs: the table has no {column.capitalize()} column, "
                                f"so the preview's {column} cannot be checked against it [D-056]")
        for row in tables[0]:
            ids = ct.code_spans(row.get("id", ""))
            if not ids:
                continue
            section = row.get("§", "").strip()
            states_cell = row.get("states", "")
            if re.search(r"§1\.6\.\d", states_cell):
                kinds = {"1": "session", "2": "step", "3": "interaction"}
                states = [s for k in re.findall(r"§1\.6\.(\d)", states_cell) for s in self.lists.get(kinds.get(k, ""), [])]
            else:
                states = self.entry_states(ct, section, failures) if "states" in header else []
            variants_cell = row.get("variants", "")
            shown, _, hidden = variants_cell.partition("not in the preview")
            self.components[ids[0]] = {
                "section": section, "states": states,
                "variants": ct.code_spans(shown), "hidden": ct.code_spans(hidden),
            }

    def entry_states(self, ct, section, failures):
        text = self.entries.get(section, "")
        tables = [rows for header, rows in ct.markdown_tables(ct.between(text, "**States.**", "**Behavior.**"))
                  if header[:2] == ["state", "kind"]]
        if not tables:
            failures.append(f"{DOC} §{section}: no States table [U5]")
            return []
        return [name for row in tables[0] for name in ct.code_spans(row["state"])]

    def exception_table(self, ct, s52, failures):
        rows = [rows for header, rows in ct.markdown_tables(s52) if header[:2] == ["value", "properties"]]
        if not rows:
            failures.append(f"{DOC} §5.2: no exceptions table with Value and Properties columns [U2]")
            return []
        out = []
        for row in rows[0]:
            props = ct.code_spans(row["properties"]) or (["*"] if row["properties"].strip() == "any" else [])
            values = [v.lower() for v in ct.code_spans(row["value"])]
            out.append(("any number" in row["value"], values, props))
        return out


# ---------------------------------------------------------------- a. coverage

def check_coverage(ctx):
    page, doc, out = ctx.page, ctx.doc, []
    where = lambda n: f"{PAGE} line {n.line}"
    seen = {cid: {"states": set(), "variants": set()} for cid in doc.components}
    for n in page.nodes:
        cid, state, variant = n.get("data-component"), n.get("data-state"), n.get("data-variant")
        if cid is None and state is None and variant is None:
            continue
        owner = n if cid is not None else next((a for a in n.ancestors() if a.get("data-component")), None)
        if cid is not None or state is not None:
            if n.tag != "figure":
                out.append(f"{where(n)}: data-component and data-state belong on the sample's <figure>, not on <{n.tag}> [§5.4]")
            if cid is None or state is None:
                out.append(f"{where(n)}: a sample needs both data-component and data-state [§5.4]")
        if owner is None:
            out.append(f"{where(n)}: data-variant=\"{variant}\" is not inside a sample with data-component [§5.4]")
            continue
        cid = owner.get("data-component")
        spec = doc.components.get(cid)
        if spec is None:
            if n is owner:
                out.append(f"{where(n)}: data-component=\"{cid}\" is not an ID in the §4.0 Component IDs table [D-056]")
            continue
        has_variant = variant is not None or owner.get("data-variant") is not None
        if state is not None:
            allowed = set(spec["states"]) | ({"default"} if has_variant else set())
            if state not in allowed:
                out.append(f"{where(n)}: {cid} has no state \"{state}\" in §{spec['section']} (States column of §4.0) [U5]")
            seen[cid]["states"].add(state)
        if variant is not None:
            if variant not in spec["variants"]:
                hint = " (§4.0 lists it as not in the preview)" if variant in spec["hidden"] else ""
                out.append(f"{where(n)}: {cid} has no variant \"{variant}\" in the §4.0 Variants column{hint} [D-061]")
            seen[cid]["variants"].add(variant)
        if n.tag == "figure":
            caption = next((c for c in n.children if isinstance(c, Node) and c.tag == "figcaption"), None)
            named = {c.text().strip() for c in caption.walk() if c.tag == "code"} if caption else set()
            wanted = {v for v in (cid, state, variant) if v is not None}
            if not wanted <= named:
                out.append(f"{where(n)}: the caption does not name {', '.join(sorted(wanted - named))} in <code> [§5.4]")
    for cid, spec in doc.components.items():
        if not seen[cid]["states"] and not seen[cid]["variants"]:
            out.append(f"{PAGE}: component {cid} (§{spec['section']}) has no samples [§5.3]")
            continue
        for state in spec["states"]:
            if state not in seen[cid]["states"]:
                out.append(f"{PAGE}: {cid} has no sample of state \"{state}\" from §{spec['section']} [U5]")
        for variant in spec["variants"]:
            if variant not in seen[cid]["variants"]:
                out.append(f"{PAGE}: {cid} has no sample of variant \"{variant}\" from §{spec['section']} [D-061]")
        text = doc.entries.get(spec["section"], "")
        part = ctx.ct.between(text, "**Variants.**", "**States.**") if "**Variants.**" in text else text
        for variant in spec["variants"] + spec["hidden"]:
            if f"`{variant}`" not in part:
                out.append(f"{DOC} §{spec['section']}: the Variants part does not name variant `{variant}` from the §4.0 table [D-061]")
    return out


# ---------------------------------------------------------------- b. tokens only

def number_allowed(literal, prop, exceptions):
    value = literal.lower().lstrip("+")
    if re.fullmatch(r"-?0*\.?0+[a-z%]*", value):
        value = "0"
    for any_number, values, props in exceptions:
        if "*" not in props and prop not in props:
            continue
        if value in values:
            return True
        if any_number and re.fullmatch(r"-?(?:\d+\.?\d*|\.\d+)", value):
            bounds = sorted(float(v) for v in values if re.fullmatch(r"-?(?:\d+\.?\d*|\.\d+)", v))
            if len(bounds) < 2 or bounds[0] <= float(value) <= bounds[-1]:
                return True
    return False


def check_tokens_only(ctx):
    out, doc, tokens = [], ctx.doc, ctx.tokens
    breakpoints = {ctx.ct.norm(v) for k, v in tokens.items() if k.startswith("--breakpoint-")}
    for d in ctx.decls:
        place = f"{d.where} line {d.line}"
        if d.prop.startswith("--") and d.prop not in doc.page_properties:
            out.append(f"{place}: custom property {d.prop} is declared on the page but not listed in §5.2 [U3]")
        for name in re.findall(r"var\(\s*(--[\w-]+)", d.value):
            if name.startswith("--color-tone-"):
                out.append(f"{place}: {name} is a tone token, which only tokens.css may use [TOKEN-01]")
            elif name not in tokens and name not in doc.page_properties:
                out.append(f"{place}: var({name}) is neither a token in tokens.css nor a page property in §5.2 [U2]")
        value = bare(d.value)
        for hit in ctx.ct.RAW_HEX.findall(value) + ctx.ct.RAW_FUNCTION.findall(value):
            out.append(f"{place}: color literal {hit!r} in {d.prop}: use a color token [U2]")
        for word in re.findall(r"(?<![\w-])([a-z]+)(?![\w(-])", value.lower()):
            if word in NAMED_COLORS:
                out.append(f"{place}: color name {word!r} in {d.prop}: use a color token [U2]")
        for m in NUMBER.finditer(value):
            if not number_allowed(m.group(0), d.prop, doc.exceptions):
                out.append(f"{place}: {m.group(0)} in {d.prop} is not a token and not in the §5.2 exceptions table [U2]")
    for prelude, line in ctx.media:
        for m in ctx.ct.RAW_LENGTH.finditer(prelude):
            if ctx.ct.norm(m.group(0)) not in breakpoints:
                out.append(f"{PAGE} line {line}: media query value {m.group(0)} is not a --breakpoint-* value [LAYOUT-02]")
    script = ctx.page.script
    for m in re.finditer(r"\.style\.([A-Za-z]+)\s*=\s*([\"'])", script.code):
        literal = next((s for start, s in script.strings if start == m.end() - 1), "")
        for hit in NUMBER.findall(literal):
            if not re.fullmatch(r"-?0*\.?0+[a-z%]*", hit.lower()):
                out.append(f"{PAGE} line {script.line(m.start())}: the script sets style.{m.group(1)} to {literal!r}: read it from a token [U2]")
        if ctx.ct.RAW_HEX.findall(literal) or ctx.ct.RAW_FUNCTION.findall(literal):
            out.append(f"{PAGE} line {script.line(m.start())}: the script sets a color literal: use a token [U2]")
    return out


# ---------------------------------------------------------------- c. self-contained

LOADING_TAGS = {"img", "iframe", "object", "embed", "audio", "video", "picture", "source", "track",
                "image", "frame", "frameset", "applet", "base", "portal"}
LOADING_ATTRS = {"src", "srcset", "data", "poster", "action", "formaction", "background", "manifest",
                 "ping", "xlink:href"}
FORBIDDEN_API = {
    "network": r"\bfetch\s*\(|\bXMLHttpRequest\b|\bWebSocket\b|\bEventSource\b|\bsendBeacon\b|"
               r"\bRTCPeerConnection\b|\bimportScripts\b|\bimport\s*\(|\b(?:Shared)?Worker\s*\(|"
               r"\bserviceWorker\b|\bwindow\.open\b|\blocation\.(?:assign|replace|href)\b",
    "storage": r"\blocalStorage\b|\bsessionStorage\b|\bindexedDB\b|\.cookie\b|\bcaches\b|"
               r"\bopenDatabase\b|\bnavigator\.storage\b",
}


def check_self_contained(ctx):
    out, page = [], ctx.page
    stylesheets = 0
    for n in page.nodes:
        place = f"{PAGE} line {n.line}"
        if n.tag in LOADING_TAGS:
            out.append(f"{place}: <{n.tag}> loads or points at another resource [§5.1]")
        for attr in LOADING_ATTRS & set(n.attrs):
            if n.tag != "object" or attr != "data":
                out.append(f"{place}: <{n.tag} {attr}> loads another resource [§5.1]")
        if n.tag == "link":
            if (n.get("rel") or "").lower() == "stylesheet" and n.get("href") == CSS:
                stylesheets += 1
            else:
                out.append(f"{place}: <link rel=\"{n.get('rel')}\" href=\"{n.get('href')}\"> loads another file; only {CSS} is allowed [§5.1]")
        elif n.tag == "meta" and (n.get("http-equiv") or "").lower() == "refresh":
            out.append(f"{place}: <meta http-equiv=\"refresh\"> loads another page [§5.1]")
        elif n.get("href") is not None and not n.get("href").startswith("#"):
            out.append(f"{place}: <{n.tag} href=\"{n.get('href')}\"> leaves the page; links must point inside it [§5.1]")
        if n.tag == "script" and n.get("src") is not None:
            out.append(f"{place}: <script src> loads a script; the page's script is inline [§5.1]")
    if stylesheets != 1:
        out.append(f"{PAGE}: the page must load {CSS} exactly once by relative path; found {stylesheets} [§5.1]")
    for m in re.finditer(r"\b[a-z][a-z0-9+.-]*://[^\s\"'<>)]*", page.text, re.I):
        if m.group(0) != SVG_NAMESPACE:
            out.append(f"{PAGE} line {page.text.count(chr(10), 0, m.start()) + 1}: URL {m.group(0)!r}; the only URL allowed is the SVG namespace [§5.1]")
    for d in ctx.decls:
        if re.search(r"\burl\(|@import", d.value):
            out.append(f"{d.where} line {d.line}: {d.prop} loads a resource with url() [§5.1]")
    if "@import" in "".join(n.text() for n in page.nodes if n.tag == "style"):
        out.append(f"{PAGE}: the <style> element uses @import [§5.1]")
    if page.script_count > 1:
        out.append(f"{PAGE}: {page.script_count} scripts; §5.1 allows one inline script [§5.1]")
    for kind, pattern in FORBIDDEN_API.items():
        for m in re.finditer(pattern, page.script.code):
            out.append(f"{PAGE} line {page.script.line(m.start())}: the script uses the {kind} API {m.group(0).strip()!r} [§5.1]")
    return out


# ---------------------------------------------------------------- d. structure

IDREF_ATTRS = ("aria-labelledby", "aria-describedby", "aria-controls", "aria-owns", "aria-flowto",
               "aria-details", "aria-errormessage", "aria-activedescendant", "for", "list", "form", "headers")
SECTIONING = {"article", "aside", "main", "nav", "section"}
FOCUSABLE = {"button", "input", "select", "textarea", "summary"}


def landmark_role(n):
    if n.get("role"):
        return n.get("role")
    if n.tag in ("header", "footer"):
        if any(a.tag in SECTIONING for a in n.ancestors()):
            return None
        return "banner" if n.tag == "header" else "contentinfo"
    return {"main": "main", "nav": "navigation", "aside": "complementary"}.get(n.tag)


def focusable(n):
    if n.get("tabindex") is not None:
        return not n.get("tabindex").strip().startswith("-")
    if n.tag == "a":
        return n.get("href") is not None
    return n.tag in FOCUSABLE and n.get("disabled") is None


def matches(node, selector):
    """Whether a selector of tags, classes, child and descendant combinators selects a node. Anything else is no match."""
    parts = re.findall(r">|[^\s>]+", selector)
    if not parts or not all(p == ">" or re.fullmatch(r"[a-z][a-z0-9]*(?:\.[\w-]+)*|(?:\.[\w-]+)+", p) for p in parts):
        return False

    def fits(n, compound):
        tag, *classes = compound.split(".")
        return (not tag or n.tag == tag) and set(classes) <= set(n.classes())

    def climb(n, rest):
        if not rest:
            return True
        if rest[-1] == ">":
            return n.parent is not None and fits(n.parent, rest[-2]) and climb(n.parent, rest[:-2])
        return any(fits(a, rest[-1]) and climb(a, rest[:-1]) for a in n.ancestors())

    return fits(node, parts[-1]) and climb(node, parts[:-1])


STEP_NAMED = re.compile(r"\b(?:Code for|Edit|Editing) step (\d+)|\bstep_(\d+)\.py")


def check_code_cells(ctx):
    """Each code line has a row of its own, and a cell names one step."""
    out = []
    grids = [s.strip() for d in ctx.decls if d.prop == "display" and d.value == "grid" for s in split_top(d.selector)]
    for holder in {id(n.parent): n.parent for n in ctx.page.nodes if "ln" in n.classes()}.values():
        if not any(matches(holder, s) for s in grids):
            out.append(f"{PAGE} line {holder.line}: <{holder.tag}> holds numbered code lines but no rule makes it a grid, so they run together on one line [CODE-01]")
    for figure in ctx.page.nodes:
        if figure.tag != "figure" or figure.get("data-component") != "code-cell":
            continue
        named = set()
        for n in figure.walk():
            for text in [n.get("aria-label") or "", n.get("data-tooltip") or ""] + [c for c in n.children if isinstance(c, str)]:
                named |= {a or b for a, b in STEP_NAMED.findall(text)}
        if len(named) > 1:
            out.append(f"{PAGE} line {figure.line}: the code cell names steps {', '.join(sorted(named))}; one cell shows one step's code [§4.4]")
    return out


def check_structure(ctx):
    out, page = [], ctx.page
    for line, message in page.errors:
        out.append(f"{PAGE} line {line}: {message} [§5.2]")
    for value, nodes in page.ids.items():
        if len(nodes) > 1:
            lines = ", ".join(str(n.line) for n in nodes)
            out.append(f"{PAGE} lines {lines}: id \"{value}\" is used {len(nodes)} times [§5.2]")
    for n in page.nodes:
        for attr in IDREF_ATTRS:
            for ref in (n.get(attr) or "").split():
                if ref not in page.ids:
                    out.append(f"{PAGE} line {n.line}: {attr}=\"{ref}\" points at no id [§5.2]")
        for attr in ("href", "xlink:href"):
            href = n.get(attr)
            if href is not None and href.startswith("#") and href[1:] not in page.ids:
                out.append(f"{PAGE} line {n.line}: <{n.tag} {attr}=\"{href}\"> points at no id [§5.2]")
    script = page.script
    for m in re.finditer(r"getElementById\(\s*([\"'])", script.code):
        literal = next((s for start, s in script.strings if start == m.end() - 1), None)
        if literal is not None and literal not in page.ids:
            out.append(f"{PAGE} line {script.line(m.start())}: the script looks up id \"{literal}\", which does not exist [§5.2]")
    headings = [n for n in page.nodes if re.fullmatch(r"h[1-6]", n.tag)]
    previous = 0
    for n in headings:
        level = int(n.tag[1])
        if previous == 0 and level != 1:
            out.append(f"{PAGE} line {n.line}: the first heading is <{n.tag}>, not <h1> [§5.2]")
        elif level > previous + 1 and previous:
            out.append(f"{PAGE} line {n.line}: <{n.tag}> follows <h{previous}> and skips a level [§5.2]")
        previous = level
    if sum(1 for n in headings if n.tag == "h1") != 1:
        out.append(f"{PAGE}: the page must have one <h1> [§5.2]")
    roles = {}
    for n in page.nodes:
        role = landmark_role(n)
        if role:
            roles.setdefault(role, []).append(n)
    for role in ctx.doc.landmarks:
        found = roles.get(role, [])
        if not found:
            out.append(f"{PAGE}: no {role} landmark, which §5.2 lists [§5.2]")
        elif role in ("banner", "main", "contentinfo") and len(found) > 1:
            out.append(f"{PAGE}: {len(found)} {role} landmarks; there must be one [§5.2]")
    main = roles.get("main", [None])[0]
    first = next((n for n in page.nodes if focusable(n)), None)
    if main is None or first is None or first.tag != "a" or first.get("href") != "#" + (main.get("id") or ""):
        out.append(f"{PAGE}: the first focusable element must be a skip link to the main landmark [§5.2]")
    return out + check_code_cells(ctx)


# ---------------------------------------------------------------- e. direction

PHYSICAL_PROP = re.compile(r"^(?:left|right|(?:margin|padding|scroll-margin|scroll-padding|border)-(?:left|right)(?:-.*)?|"
                           r"border-(?:top|bottom)-(?:left|right)-radius|overscroll-behavior-x)$")
PHYSICAL_VALUE_PROPS = {"text-align", "float", "clear", "justify-content", "justify-items", "justify-self", "caption-side"}
TEXT_WRITES = re.compile(r"\.(textContent|innerText|innerHTML|outerHTML)\s*=(?!=)|\binsertAdjacent(?:HTML|Text)\s*\(|\bdocument\.write\s*\(")


def direction_of(text_holder, cell):
    """True when the text sits in an element with dir="auto" at the cell or inside it."""
    node = text_holder
    while node is not None:
        if (node.get("dir") or "").lower() == "auto":
            return True
        if node is cell:
            return False
        node = node.parent
    return False


def check_direction(ctx):
    out, page = [], ctx.page
    for fig in page.nodes:
        if fig.tag != "figure" or fig.get("data-component") not in ("result-table", "chart-card"):
            continue
        for cell in fig.walk():
            if cell.tag not in ("th", "td"):
                continue
            number = "n" in cell.classes() and cell.tag == "td"
            if cell.tag == "th" and "n" in cell.classes() and (cell.get("dir") or "").lower() == "auto":
                out.append(f"{PAGE} line {cell.line}: a numeric column's header takes dir=\"auto\" on an element inside it, "
                           f"so it stays right-aligned [TYPE-07]")
            for text, holder in cell.texts():
                if not text.strip():
                    continue
                inside = direction_of(holder, cell)
                if number and inside:
                    out.append(f"{PAGE} line {cell.line}: number cell \"{text.strip()}\" carries dir=\"auto\"; numbers keep the UI's direction [TYPE-07]")
                elif not number and not inside:
                    out.append(f"{PAGE} line {cell.line}: \"{text.strip()[:40]}\" in a {fig.get('data-component')} sample has no dir=\"auto\" on its cell or inside it [TYPE-07]")
                break
    script = page.script
    helpers = {}
    for name in ("dataText", "uiText"):
        helpers[name] = script.function_body(name)
        if helpers[name] is None:
            out.append(f"{PAGE} script: no function {name}(); the script must write text only through dataText() and uiText() [TYPE-07]")
    body = helpers.get("dataText")
    if body and not re.search(r"setAttribute\(\s*\"dir\"\s*,\s*\"auto\"\s*\)", script.text[body[0]:body[1]]):
        out.append(f"{PAGE} line {script.line(body[0])}: dataText() does not set dir=\"auto\" [TYPE-07]")
    for m in TEXT_WRITES.finditer(script.code):
        if any(b and b[0] <= m.start() < b[1] for b in helpers.values()):
            continue
        rest = script.text[m.end():m.end() + 4].lstrip()
        if m.group(1) == "innerHTML" and rest.startswith(('""', "''")):
            continue
        out.append(f"{PAGE} line {script.line(m.start())}: the script writes text with {m.group(0).strip()} instead of dataText() or uiText() [TYPE-07]")
    if not any(d.prop == "unicode-bidi" and d.value == "plaintext" and '[dir="auto"]' in d.selector and "text" in d.selector
               for d in ctx.decls):
        out.append(f"{PAGE} <style>: no rule gives SVG text with dir=\"auto\" unicode-bidi: plaintext; SVG ignores dir [TYPE-07]")
    for d in ctx.decls:
        place = f"{d.where} line {d.line}"
        if PHYSICAL_PROP.match(d.prop):
            out.append(f"{place}: {d.prop} is physical; use its logical property [TYPE-07]")
        elif d.prop in PHYSICAL_VALUE_PROPS and re.search(r"\b(left|right)\b", d.value):
            out.append(f"{place}: {d.prop}: {d.value} is physical; use start or end [TYPE-07]")
    return out


# ---------------------------------------------------------------- f. motion

def check_motion(ctx):
    out, used = [], {}
    for d in ctx.decls:
        place = f"{d.where} line {d.line}"
        if d.prop in ("transition", "animation"):
            for part in split_top(d.value):
                if part in ("none", ""):
                    continue
                if TIME.search(bare(part)):
                    out.append(f"{place}: {d.prop} \"{part}\" has a raw time; use a --motion-duration-* token [MOTION-01]")
                if "var(--motion-duration-" not in part:
                    out.append(f"{place}: {d.prop} \"{part}\" takes no --motion-duration-* token [MOTION-01]")
                if "var(--motion-easing-" not in part:
                    out.append(f"{place}: {d.prop} \"{part}\" takes no --motion-easing-* token [MOTION-01]")
        elif d.prop in ("transition-duration", "animation-duration", "transition-delay", "animation-delay"):
            for part in split_top(d.value):
                if not re.fullmatch(r"var\(--motion-duration-[\w-]+\)", part):
                    out.append(f"{place}: {d.prop}: {part} is not a --motion-duration-* token [MOTION-01]")
        elif d.prop in ("transition-timing-function", "animation-timing-function"):
            for part in split_top(d.value):
                if not re.fullmatch(r"var\(--motion-easing-[\w-]+\)", part):
                    out.append(f"{place}: {d.prop}: {part} is not a --motion-easing-* token [MOTION-01]")
        if d.prop.startswith(("transition", "animation")):
            for name in re.findall(r"var\((--motion-duration-[\w-]+)", d.value):
                used.setdefault(name, f"{place}")
    reduced = ctx.reduced
    for name, place in sorted(used.items()):
        value = reduced.get(name)
        if value is None:
            out.append(f"{CSS}: the reduced-motion block does not set {name}, which {place} uses [MOTION-03]")
        elif not re.fullmatch(r"0(?:\.0+)?(?:ms|s)?", value.strip()):
            out.append(f"{CSS}: the reduced-motion block sets {name} to {value}, not 0ms ({place} uses it) [MOTION-03]")
    script = ctx.page.script
    for m in re.finditer(r"\.animate\s*\(|\brequestAnimationFrame\b", script.code):
        out.append(f"{PAGE} line {script.line(m.start())}: the script animates with {m.group(0).strip()}; motion belongs in CSS with motion tokens [MOTION-01]")
    return out


# ---------------------------------------------------------------- g. cross-references

def check_cross_references(ctx):
    out, ct, texts = [], ctx.ct, ctx.texts
    doc = texts[DOC]
    line = next((l for l in doc.splitlines() if "Prefixes:" in l), "")
    prefixes = sorted(set(re.findall(r"`([A-Z]+)`", line.split("Prefixes:", 1)[-1])) - {"U", "P"}, key=len, reverse=True)
    rules = set(m.group(1) for m in re.finditer(r"^\*\*(U\d+|[A-Z]+-\d{2}) — ", doc, re.M))
    rules |= set(re.findall(r"^### (P\d+) — ", doc, re.M))
    rule_ref = re.compile(r"(?<![\w-])(U\d+|P\d+|(?:" + "|".join(prefixes) + r")-\d{2})(?![\w-])")
    tokens = ctx.tokens
    token_prefixes = {name[2:].split("-")[0] for name in tokens}
    token_ref = re.compile(r"(?<![\w-])--([a-z][a-z0-9]*(?:-[a-z0-9]+)*)(-\*|-\{)?")
    log = texts.get(LOG, "")
    decisions = set(re.findall(r"^## (D-\d{3}) — ", log, re.M))
    index = set(re.findall(r"^\| (D-\d{3}) \|", log, re.M))
    for d in sorted(decisions ^ index):
        where = "index but has no entry" if d in index else "entries but not in the index"
        out.append(f"{LOG}: {d} is in the {where} [D-001]")
    questions = set(re.findall(r"^\| (Q\d+) \|", ct.between(doc, "\n## Appendix C", "\n## "), re.M))
    sections = {"0"} | set(re.findall(r"^#{2,4} (\d+(?:\.\d+)*)[. ]", doc, re.M))
    for name in DOCS:
        text = texts.get(name)
        if text is None:
            continue
        for number, line_text in enumerate(text.splitlines(), 1):
            place = f"{name} line {number}"
            if "**Bad:**" in line_text:
                continue
            for rule in rule_ref.findall(line_text):
                if rule not in rules:
                    out.append(f"{place}: cites {rule}, which is not a rule in {DOC} [§0.1]")
            for m in token_ref.finditer(line_text):
                if m.group(1).split("-")[0] not in token_prefixes:
                    continue
                cited = "--" + m.group(1)
                if m.group(2):
                    if not any(t.startswith(cited + "-") for t in tokens):
                        out.append(f"{place}: cites {cited}-*, which matches no token in {CSS} [§0.1]")
                elif cited not in tokens:
                    out.append(f"{place}: cites {cited}, which is not a token in {CSS} [§0.1]")
            for d in re.findall(r"(?<![\w-])(D-\d{3})(?!\d)", line_text):
                if d not in decisions:
                    out.append(f"{place}: cites {d}, which is not in {LOG} [§0.1]")
            for m in re.finditer(r"(?<![\w-])(Q\d+)(?![\w-])", line_text):
                if re.search(r"\d{4} $", line_text[:m.start()]) or re.match(r" \d{4}", line_text[m.end():]):
                    continue
                if m.group(1) not in questions:
                    out.append(f"{place}: cites {m.group(1)}, which is not in {DOC} Appendix C [§0.1]")
            for s in re.findall(r"§(\d+(?:\.\d+)*)", line_text):
                if s not in sections:
                    out.append(f"{place}: cites §{s}, which is not a section of {DOC} [§0.1]")
    return out


# ---------------------------------------------------------------- running

CHECKS = {
    "a": ("Coverage", check_coverage),
    "b": ("Tokens only", check_tokens_only),
    "c": ("Self-contained", check_self_contained),
    "d": ("Structure", check_structure),
    "e": ("Direction", check_direction),
    "f": ("Motion", check_motion),
    "g": ("Cross-references", check_cross_references),
}


class Context:
    def __init__(self, ct, texts):
        self.ct, self.texts = ct, texts
        self.setup = []
        self.page = Page(texts[PAGE])
        self.doc = Doc(ct, texts, self.setup)
        self.decls, self.media = page_css(self.page)
        blocks = ct.parse_css(texts[CSS], [])
        self.tokens = {}
        for values in [blocks.get(ct.ROOT_BLOCK, {})] + list(blocks.values()):
            for name, value in values.items():
                if name.startswith("--"):
                    self.tokens.setdefault(name, value)
        self.reduced = blocks.get(ct.REDUCED_BLOCK, {})


def run(ct, texts):
    """Every check a–g. Returns (failures, counts)."""
    ctx = Context(ct, texts)
    failures = list(ctx.setup)
    for key, (title, check) in CHECKS.items():
        failures += [f"({key}) {f}" for f in check(ctx)]
    counts = {
        "samples": sum(1 for n in ctx.page.nodes if n.tag == "figure" and n.get("data-component")),
        "components": len(ctx.doc.components),
        "CSS declarations": len(ctx.decls),
        "ids": len(ctx.page.ids),
    }
    return failures, counts


# ---------------------------------------------------------------- self-test

def _replace(old, new, count=1):
    def mutate(text):
        if old not in text:
            raise ValueError(f"cannot break the copy: {old[:60]!r} is not in the file")
        return text.replace(old, new, count)
    return mutate


def _insert_after(anchor, addition):
    return _replace(anchor, anchor + addition)


def _append(addition):
    return lambda text: text + addition


SELF_TEST = [
    # (check, file, what is broken, mutation)
    ("a", PAGE, "a step-list state renamed", _replace('data-component="step-list" data-state="fixed"', 'data-component="step-list" data-state="fixd"')),
    ("a", PAGE, "an unknown component ID", _replace('data-component="file-upload"', 'data-component="file-uploader"')),
    ("a", PAGE, "a chart variant renamed", _replace('data-variant="histogram"', 'data-variant="histo"')),
    ("a", PAGE, "a caption that no longer names its state", _replace("<code>stale</code>", "<code>old</code>")),
    ("b", PAGE, "a hex color in the stylesheet", _insert_after("<style>", "\n.broken { color: #123456; }")),
    ("b", PAGE, "a raw length instead of a space token", _insert_after("<style>", "\n.broken { margin-top: 7px; }")),
    ("b", PAGE, "a var() that is not a token", _insert_after("<style>", "\n.broken { color: var(--color-made-up); }")),
    ("b", PAGE, "a color name in a style attribute", _replace('style="', 'style="color: red; ')),
    ("b", PAGE, "a progress value outside 0 to 1", _replace('style="--value: 0.6"', 'style="--value: 6"')),
    ("c", PAGE, "a second stylesheet", _insert_after(f'<link rel="stylesheet" href="{CSS}">', '\n<link rel="stylesheet" href="extra.css">')),
    ("c", PAGE, "a fetch() in the script", _insert_after('"use strict";', '\n  fetch("data.json");')),
    ("c", PAGE, "localStorage in the script", _insert_after('"use strict";', '\n  localStorage.setItem("theme", "dark");')),
    ("c", PAGE, "an external link", _insert_after('<main id="main" tabindex="-1">', '<a href="https://example.com/">x</a>')),
    ("d", PAGE, "a duplicate id", _insert_after('<main id="main" tabindex="-1">', '<p id="tokens">x</p>')),
    ("d", PAGE, "a reference to a missing id", _insert_after('<main id="main" tabindex="-1">', '<p aria-describedby="no-such-id">x</p>')),
    ("d", PAGE, "a skipped heading level", _insert_after('<h2 id="about">About this page</h2>', "<h4>Skipped</h4>")),
    ("d", PAGE, "the main landmark removed", lambda t: t.replace('<main id="main" tabindex="-1">', '<div id="main" tabindex="-1">', 1).replace("</main>", "</div>", 1)),
    ("d", PAGE, "an icon that is not in the sprite", _replace('<use href="#icon-copy"/>', '<use href="#icon-nope"/>')),
    ("d", PAGE, "code lines that are no longer a grid", _replace(".code-lines > code { display: grid;", ".code-lines { display: grid;")),
    ("d", PAGE, "a code cell that names two steps", _replace('aria-label="Edit step 2"', 'aria-label="Edit step 3"')),
    ("e", PAGE, "a text cell without dir=auto", _replace('<td dir="auto">Zürich</td>', "<td>Zürich</td>")),
    ("e", PAGE, "a number cell with dir=auto", _replace('<td class="n">12,480</td>', '<td class="n" dir="auto">12,480</td>')),
    ("e", PAGE, "a numeric header with dir=auto on its cell", _replace('<th scope="col" class="n"><span dir="auto">Revenue (USD)</span></th>', '<th scope="col" class="n" dir="auto">Revenue (USD)</th>')),
    ("e", PAGE, "a physical margin", _insert_after("<style>", "\n.broken { margin-left: var(--space-2); }")),
    ("e", PAGE, "a chart label written without dataText()", _replace("dataText(label, s.name);", "label.textContent = s.name;")),
    ("f", PAGE, "a transition with a raw duration", _insert_after("<style>", "\n.broken { transition: opacity 150ms var(--motion-easing-standard); }")),
    ("f", PAGE, "an animation without an easing token", _insert_after("<style>", "\n.broken { animation: spin var(--motion-duration-state) linear; }")),
    ("f", CSS, "reduced motion that keeps a duration", lambda t: re.sub(
        r"(prefers-reduced-motion: reduce\)[^}]*?--motion-duration-state:\s*)0ms", r"\g<1>120ms", t, count=1, flags=re.S)),
    ("g", LOG, "a decision that cites a missing decision", _append("\nSee D-999.\n")),
    ("g", DOC, "a rule ID that does not exist", _append("\nAs COLOR-99 says.\n")),
    ("g", "CLAUDE.md", "a token that does not exist", _append("\nUse `--color-made-up`.\n")),
    ("g", DOC, "a question that does not exist", _append("\nSee Q99.\n")),
]


def self_test(ct, texts):
    """Run each check on a broken copy held in memory. Returns (cases, problems)."""
    problems = []
    base = Context(ct, texts)
    baseline = {key: set(check(base)) for key, (title, check) in CHECKS.items()}
    for key, name, what, mutate in SELF_TEST:
        broken = dict(texts)
        try:
            broken[name] = mutate(texts[name])
        except ValueError as err:
            problems.append(f"({key}) {what}: {err}")
            continue
        if broken[name] == texts[name]:
            problems.append(f"({key}) {what}: the copy of {name} did not change")
            continue
        title, check = CHECKS[key]
        new = set(check(Context(ct, broken))) - baseline[key]
        status = "caught" if new else "NOT caught"
        print(f"  ({key}) {title}: {what} in {name} — {status}")
        if not new:
            problems.append(f"({key}) {title} did not fail on a copy with {what}")
    return len(SELF_TEST), problems
