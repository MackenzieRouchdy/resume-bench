#!/usr/bin/env python3
"""Convert LaTeX, Typst, JSON, YAML and Markdown CVs to clean Markdown. Used by import_candidates.py."""

import json
import re
import unicodedata

DATE = re.compile(r"(?i)\b(?:19|20)\d\d\b|\b(?:present|expected|ongoing|current)\b|'\d\d\b")
PLACE = re.compile(r"^(?:[A-Z][\w.'\- ]+, ?[A-Z][\w. ]+(?:, ?[A-Z][\w. ]+)?|(?i:remote|hybrid|on-?site)\b.{0,20})$")
REDACTED = r"\[(?:email |phone |address )?redacted\]"


def plain(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"\*+|`", "", s).strip(" |\n")


def one_line(s):
    return re.sub(r"\s+", " ", re.sub(r"\s*\n\s*(?!- )", " ", s)).strip(" |,")


def heading(s):
    return re.sub(r"\s+", " ", re.sub(r"\*+", "", s)).strip(" |,")


def entry(args):
    """One job, degree or project from loose fields: title, organisation, dates, place, then any long text."""
    args = [a.strip() for a in args if a and a.strip(" |\n")]
    dates = place = None
    short, long = [], []
    for a in args:
        if "\n- " in "\n" + a or len(plain(a)) > 170:
            long.append(a)
        elif dates is None and len(plain(a)) < 48 and DATE.search(a):
            dates = heading(a)
        elif place is None and short and PLACE.match(plain(a)):
            place = heading(a)
        else:
            short.append(heading(a))
    if not short:
        short, place = [place or dates or ""], None if place else place
        if short[0] == dates:
            dates = None
    head = " — ".join(short[:2]) + (f" ({dates})" if dates else "")
    extra = " | ".join(([place] if place else []) + short[2:])
    return f"\n\n### {head}\n\n" + (extra + "\n\n" if extra else "") + "\n\n".join(long) + "\n"


# ------------------------------------------------------------------ LaTeX

DROP = {"vspace": 1, "hspace": 1, "setlength": 2, "addtolength": 2, "color": 1, "fontsize": 2, "pagestyle": 1, "input": 1,
        "thispagestyle": 1, "label": 1, "includegraphics": 1, "raisebox": 1, "definecolor": 3, "hypersetup": 1, "rule": 2,
        "titlespacing": 4, "titleformat": 5, "textcolor": 1, "resizebox": 2, "faIcon": 1, "parbox": 1, "colorbox": 1,
        "usepackage": 1, "geometry": 1, "fontfamily": 1, "newsavebox": 1, "sbox": 2, "usebox": 1, "wd": 0, "multicolumn": 2,
        "columnbreak": 0, "moderncvstyle": 1, "moderncvcolor": 1, "phantom": 1, "hyphenation": 1, "cline": 1, "include": 1,
        "setcounter": 2, "setstretch": 1, "linespread": 1, "pdfbookmark": 2, "fontspec": 1, "photo": 1, "quote": 0,
        "enlargethispage": 1, "stepcounter": 1, "phone": 1, "email": 1, "address": 1, "mobile": 1, "hphantom": 1,
        "vphantom": 1, "pdfinfo": 1, "bibliography": 1, "bibliographystyle": 1, "nocite": 1, "faicon": 1, "seticon": 1, "extrainfo": 0}
SYMBOLS = {"textbar": "|", "vert": "|", "mid": "|", "textbullet": "•", "bullet": "•", "cdot": "·", "sim": "~", "times": "×",
           "textasciitilde": "~", "rightarrow": "→", "to": "→", "Rightarrow": "→", "approx": "≈", "LaTeX": "LaTeX",
           "TeX": "TeX", "textemdash": "—", "textendash": "–", "ldots": "…", "dots": "…", "geq": "≥", "leq": "≤", "ge": "≥",
           "le": "≤", "pm": "±", "textdegree": "°", "circ": "°", "mu": "μ", "alpha": "α", "beta": "β", "lambda": "λ",
           "epsilon": "ε", "textbackslash": "\\", "textasciicircum": "^", "textregistered": "®", "texttrademark": "™",
           "space": " ", "quad": " ", "qquad": " ", "enspace": " ", "newline": "\n", "par": "\n\n", "newpage": "\n",
           "hfill": " | ", "AND": " | ", "sep": " | ", "textperiodcentered": "·", "diamond": "·", "ss": "ß", "o": "ø",
           "O": "Ø", "aa": "å", "l": "ł", "L": "Ł", "i": "i", "ae": "æ", "uparrow": "↑", "downarrow": "↓", "infty": "∞",
           "star": "", "bigstar": "", "tabularnewline": "\n", "cr": "\n", "linebreak": "\n", "break": "\n", "Delta": "Δ",
           "dag": "†", "S": "§", "textdollar": "$", "textunderscore": "_", "textpercent": "%", "slash": "/", "gg": "≫",
           "breakhere": "", "textquotesingle": "'", "textgreater": ">", "textless": "<", "log": "log", "bigskip": "\n\n",
           "medskip": "\n\n", "smallskip": "\n", "hfil": " | ", "vfill": "\n", "pi": "π", "tau": "τ", "sigma": "σ"}
BOLD = {"textbf", "bfseries", "bf"}
ITALIC = {"textit", "emph", "textsl", "itshape", "it", "em"}
ACCENTS = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303", "=": "\u0304", ".": "\u0307",
           "c": "\u0327", "v": "\u030c", "u": "\u0306", "H": "\u030b", "k": "\u0328", "r": "\u030a"}
LISTS = {"itemize", "enumerate", "description", "compactitem", "highlights", "cvitems", "tightemize", "list"}


def group(s, i, a="{", b="}"):
    """Content of the bracketed group opening at s[i], and the index after it."""
    depth, j = 0, i
    while j < len(s):
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == a:
            depth += 1
        elif s[j] == b:
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)


def skip(s, i):
    while i < len(s) and s[i] in " \t\n":
        i += 1
    return i


def wrap(mark, s):
    core = s.strip()
    if not core or "\n" in core or "*" in core or not re.search(r"\w", core):
        return s
    return s[:len(s) - len(s.lstrip())] + mark + core + mark + s[len(s.rstrip()):]


class Latex:
    def __init__(self, raw):
        raw = re.sub(r"(?<!\\)%[^\n]*\n?[ \t]*", "", raw.replace("\r\n", "\n"))
        raw = re.sub(r"\\begin\{comment\}[\s\S]*?\\end\{comment\}", "", raw)
        self.macros, self.envs, self.stack, self.depth = {}, {}, [], 0
        source = self.read_definitions(raw)
        parts = source.split("\\begin{document}", 1)
        pre = parts[0] if len(parts) > 1 else ""
        self.body = parts[-1].split("\\end{document}")[0]
        self.name = ""
        for src in (pre, self.body):
            m = re.search(r"\\(?:name|cvname|author|fullname)\s*(?=\{)", src)
            if m and not self.name:
                first, j = group(src, m.end())
                k = skip(src, j)
                last = group(src, k)[0] if k < len(src) and src[k] == "{" and "\n\n" not in src[j:k] else ""
                self.name = plain(one_line(self.render(first + " " + last)))
        self.links = []
        for net in ("linkedin", "github"):
            m = re.search(rf"\\(?:social\[{net}\]|{net})\s*\{{([^{{}}\\]+)\}}", source)
            if m:
                self.links.append(f"{net.capitalize()}: {m.group(1).strip()}")

    def read_definitions(self, s):
        out, i = [], 0
        rx = re.compile(r"\\(?:(re|provide)?newcommand|providecommand|DeclareRobustCommand|(New|Renew)DocumentCommand|"
                        r"(?:re)?(newenvironment)|def)(?![A-Za-z])\*?")
        while m := rx.search(s, i):
            out.append(s[i:m.start()])
            j = skip(s, m.end())
            word = m.group(0)
            if word.startswith("\\def"):
                n = re.match(r"\\([A-Za-z@]+)((?:#\d)*)\s*", s[j:])
                if not n or s[j + n.end():j + n.end() + 1] != "{":
                    i = m.end()
                    continue
                body, i = group(s, j + n.end())
                self.macros[n.group(1)] = (len(n.group(2)) // 2, None, body)
                continue
            if j < len(s) and s[j] == "{":
                name, j = group(s, j)
            else:
                n = re.match(r"\\[A-Za-z@]+", s[j:])
                if not n:
                    i = m.end()
                    continue
                name, j = n.group(), j + n.end()
            name, count, default = name.strip().lstrip("\\"), 0, None
            j = skip(s, j)
            if "DocumentCommand" in word:
                spec, j = group(s, j)
                spec = re.sub(r"\{[^}]*\}", "", spec)
                count = len(re.findall(r"[mo]|O", spec))
                default = "" if spec.strip()[:1] in "oO" and spec.strip() else None
            else:
                if s[j:j + 1] == "[":
                    n, j = group(s, j, "[", "]")
                    count = int(n) if n.strip().isdigit() else 0
                    j = skip(s, j)
                if s[j:j + 1] == "[":
                    default, j = group(s, j, "[", "]")
                    j = skip(s, j)
            j = skip(s, j)
            if s[j:j + 1] != "{":
                i = j
                continue
            body, j = group(s, j)
            if m.group(3):
                j = skip(s, j)
                if s[j:j + 1] == "{":
                    _, j = group(s, j)
                self.envs[name] = (count, default, body)
            else:
                self.macros[name] = (count, default, body)
            i = j
        out.append(s[i:])
        return "".join(out)

    def args(self, s, i, count, default=None):
        got = []
        if default is not None and count:
            j = skip(s, i)
            if s[j:j + 1] == "[":
                v, i = group(s, j, "[", "]")
                got.append(v)
            else:
                got.append(default)
        while len(got) < count:
            j = skip(s, i)
            if s[j:j + 1] == "{":
                v, i = group(s, j)
            elif s[j:j + 1] == "\\":
                m = re.match(r"\\(?:[A-Za-z@]+|.)", s[j:])
                v, i = (m.group(), j + m.end()) if m else ("", j + 1)
            elif j < len(s) and count - len(got) == count and count == 1:
                v, i = s[j], j + 1
            else:
                break
            got.append(v)
        return got, i

    def loose_args(self, s, i):
        got = []
        while True:
            j = skip(s, i)
            if "\n\n" in s[i:j] or s[j:j + 1] not in ("{", "["):
                return got, i
            if s[j] == "[":
                if got:
                    return got, i
                _, i = group(s, j, "[", "]")
            else:
                v, i = group(s, j)
                got.append(v)

    def expand(self, body, args):
        return re.sub(r"#(\d)", lambda m: args[int(m.group(1)) - 1] if int(m.group(1)) <= len(args) else "", body)

    def bullet(self):
        if self.stack:
            self.stack[-1] = True
        return "\n" + "  " * max(0, sum(self.stack) - 1) + "- "

    def looks_like_entry(self, args):
        shown = [plain(one_line(a)) for a in args]
        return len([a for a in shown if a]) >= 2 and any(len(a) < 48 and DATE.search(a) for a in shown)

    def link(self, url, text):
        url = re.sub(r"\\([_#%&~])", r"\1", url).strip()
        text = one_line(text)
        if "redacted" in url or url.startswith(("mailto:", "tel:")):
            return "" if "redacted" in text or len(plain(text)) < 12 else text
        if not re.match(r"[a-z]+://", url):
            url = "https://" + url if re.match(r"[\w-]+(\.[\w-]+)+", url) else ""
        if not plain(text) or not url:
            return url or text
        return f"[{plain(text)}]({url.replace(' ', '%20')})"

    def command(self, name, s, i):
        r = self.render
        if name in ("section", "cvsection", "resumesection", "sectiontitle", "cvsect", "subsection", "subsubsection"):
            if s[skip(s, i):skip(s, i) + 1] == "[":
                _, i = group(s, skip(s, i), "[", "]")
            a, i = self.args(s, i, 1)
            title = heading(plain(r(a[0]))) if a else ""
            return (f"\n\n{'###' if name.startswith('sub') else '##'} {title}\n\n" if title else "\n\n"), i
        if name == "item":
            j = skip(s, i)
            label = ""
            if s[j:j + 1] == "[":
                v, i = group(s, j, "[", "]")
                v = one_line(r(v)).strip("•-–*· ")
                label = f"**{plain(v)}** " if re.search(r"\w", v) else ""
            return self.bullet() + label, i
        if name == "begin":
            env, i = self.args(s, i, 1)
            env = env[0].rstrip("*") if env else ""
            if env in self.envs and env not in LISTS:
                n, d, body = self.envs[env]
                a, i = self.args(s, i, n, d)
                shown = [r(x) for x in a]
                if self.looks_like_entry(shown):
                    out = entry(shown)
                elif re.search(r"section", env, re.I) and shown:
                    out = f"\n\n## {heading(plain(shown[0]))}\n\n"
                else:
                    out = "\n" + r(self.expand(body, a))
                if "itemize" in body or "\\begin{list}" in body:
                    if not out.startswith("\n\n###") and "itemize" in body:
                        return out, i
                    self.stack.append(False)
                return out, i
            if env in LISTS or env in self.envs:
                self.stack.append(False)
                j = skip(s, i)
                while s[j:j + 1] == "[":
                    _, i = group(s, j, "[", "]")
                    j = skip(s, i)
                if env == "list":
                    _, i = self.args(s, i, 2)
                return "\n", i
            j = skip(s, i)
            while s[j:j + 1] == "[":
                _, i = group(s, j, "[", "]")
                j = skip(s, i)
            n = {"tabular": 1, "tabularx": 2, "tabulary": 2, "longtable": 1, "minipage": 1, "multicols": 1, "adjustwidth": 2,
                 "adjustbox": 1, "paracol": 1, "rSection": 1, "rSubsection": 4, "cvsection": 1, "supertabular": 1,
                 "wrapfigure": 2, "spacing": 1, "changemargin": 2, "tikzpicture": 0}.get(env, 0)
            if env == "tabular" and s[skip(s, i):skip(s, i) + 1] == "{" and s[i - 2:i] == "*}":
                n = 2
            a, i = self.args(s, i, n)
            if env in ("rSection", "cvsection") and a:
                return f"\n\n## {heading(plain(r(a[0])))}\n\n", i
            if env == "rSubsection":
                self.stack.append(False)
                return entry([r(x) for x in a]), i
            # Only arguments touching \begin{env} belong to it; "{\Huge Name}" on the next line is content.
            if n == 0 and s[i:i + 1] == "{" and env not in ("center", "flushleft", "flushright", "document", "small"):
                a, i = self.loose_args(s, i)
                if a and self.looks_like_entry([r(x) for x in a]):
                    return entry([r(x) for x in a]), i
                if a and not re.fullmatch(r"[lcrpX|@{}\\\w.\d ]*", "".join(a)[:12]):
                    return "\n" + " | ".join(one_line(r(x)) for x in a) + "\n", i
            return "\n", i
        if name == "end":
            env, i = self.args(s, i, 1)
            env = env[0].rstrip("*") if env else ""
            if self.stack and (env in LISTS or env in self.envs or env == "rSubsection"):
                self.stack.pop()
            return "\n", i
        if name in ("href", "hrefWithoutArrow", "link") and (name == "href" or s[skip(s, i):skip(s, i) + 1] == "{"):
            a, i = self.args(s, i, 2)
            return (self.link(a[0], r(a[1])) if len(a) > 1 else ""), i
        if name in ("url", "nolinkurl"):
            a, i = self.args(s, i, 1)
            return (self.link(a[0], a[0]) if a else ""), i
        if name in BOLD | ITALIC and name.startswith(("text", "emph")):
            a, i = self.args(s, i, 1)
            return (wrap("**" if name in BOLD else "*", r(a[0])) if a else ""), i
        if name in ("ifthenelse",):
            a, i = self.args(s, i, 3)
            return (r(a[1]) if len(a) > 1 else ""), i
        if name.startswith("fa") and name[2:3].isupper():
            return "", i
        if name in ACCENTS and s[i:i + 1] == "{":
            a, i = self.args(s, i, 1)
            t = r(a[0]) if a else ""
            return unicodedata.normalize("NFC", t[:1] + ACCENTS[name] + t[1:]) if t else "", i
        if name in SYMBOLS and name not in self.macros:
            if name == "hfill":
                return " | ", i
            return SYMBOLS[name] + (" " if name in ("textbar",) else ""), i
        if name in self.macros and name not in DROP or name.startswith("resume") or name in ("cventry", "cvevent", "cvitem"):
            n, default, body = self.macros.get(name, (None, None, ""))
            if n is None:
                a, i = self.loose_args(s, i)
            else:
                a, i = self.args(s, i, n, default)
            low = name.lower()
            if low.endswith(("start", "end")) and not a:
                if low.endswith("start"):
                    self.stack.append(False)
                elif self.stack:
                    self.stack.pop()
                return "\n", i
            shown = None
            if re.search(r"item$|bullet$|achievement", low) and a and low != "cvitem":
                shown = [one_line(r(x)) for x in a]
                text = shown[0] if len(shown) == 1 or not shown[1] else f"**{plain(shown[0])}:** " + " ".join(shown[1:])
                return self.bullet() + text, i
            if low == "cvitem" and len(a) == 2:
                shown = [one_line(r(x)) for x in a]
                return self.bullet() + (f"**{plain(shown[0])}:** " if plain(shown[0]) else "") + shown[1], i
            if len(a) >= 2:
                saved = list(self.stack)
                shown = [r(x) for x in a]
                self.stack = saved
                if self.looks_like_entry(shown) or re.search(r"heading$|entry$", low):
                    return entry(shown), i
            if self.depth > 14 or not body:
                return " | ".join(one_line(r(x)) for x in a), i
            return r(self.expand(body, a)), i
        if name in DROP:
            j = skip(s, i)
            while s[j:j + 1] == "[":
                _, i = group(s, j, "[", "]")
                j = skip(s, i)
            if DROP[name]:
                _, i = self.args(s, i, DROP[name])
            j = skip(s, i)
            while name == "raisebox" and s[j:j + 1] == "[":
                _, i = group(s, j, "[", "]")
                j = skip(s, i)
            return "", i
        m = re.match(r"\s*=\s*-?[\d.]+\s*(?:pt|em|ex|in|cm|mm)?", s[i:])
        if m:
            return "", i + m.end()
        # Unknown command: keep the words in its arguments.
        a, i = self.loose_args(s, i)
        if len(a) >= 2:
            shown = [r(x) for x in a]
            return (entry(shown) if self.looks_like_entry(shown) else " | ".join(one_line(x) for x in shown)), i
        return (r(a[0]) if a else ""), i

    def render(self, s):
        self.depth += 1
        out, i = [], 0
        if self.depth > 40:
            self.depth -= 1
            return ""
        while i < len(s):
            ch = s[i]
            if ch == "\\":
                m = re.match(r"\\([A-Za-z@]+)\*?", s[i:])
                if m:
                    name = m.group(1)
                    if name in BOLD | ITALIC and not name.startswith(("text", "emph")):
                        rest = self.render(s[i + m.end():])
                        out.append(wrap("**" if name in BOLD else "*", rest))
                        break
                    text, i = self.command(name, s, i + m.end())
                    out.append(text)
                    continue
                nxt = s[i + 1:i + 2]
                i += 2
                if nxt == "\\":
                    m = re.match(r"\*?\s*\[[^\]\n]*\]", s[i:])
                    i += m.end() if m else 0
                    out.append("\n")
                elif nxt in ACCENTS:
                    a, i = self.args(s, i, 1)
                    t = self.render(a[0]) if a else ""
                    out.append(unicodedata.normalize("NFC", t[:1] + ACCENTS[nxt] + t[1:]) if t else "")
                elif nxt in "&%$#_{}":
                    out.append(nxt)
                elif nxt in " ,;:\n":
                    out.append(" ")
                continue
            if ch == "{":
                inner, i = group(s, i)
                out.append(self.render(inner))
            elif ch == "}":
                i += 1
            elif ch == "$":
                j = s.find("$", i + 1)
                if j < 0 or j - i > 200:
                    i += 1
                    continue
                out.append(re.sub(r"[_^](?=\w|\{)", "", self.render(s[i + 1:j])))
                i = j + 1
            elif ch == "~":
                out.append(" ")
                i += 1
            elif ch == "&":
                out.append(" | ")
                i += 1
            elif s.startswith("---", i):
                out.append("—")
                i += 3
            elif s.startswith("--", i):
                out.append("–")
                i += 2
            elif s.startswith("``", i) or s.startswith("''", i):
                out.append('"')
                i += 2
            elif ch == "\n":
                m = re.match(r"\n[ \t]*(\n\s*)?", s[i:])
                out.append("\n\n" if m.group(1) else " ")
                i += m.end()
            else:
                out.append(ch)
                i += 1
        self.depth -= 1
        return "".join(out)

    def markdown(self):
        text = self.render(self.body)
        if self.links and not re.search(r"(?i)linkedin|github\.com", text[:900]):
            text = " | ".join(self.links) + "\n\n" + text
        return text, self.name


# ------------------------------------------------------------------ Typst


def typst(raw):
    raw = re.sub(r"/\*[\s\S]*?\*/", "", raw.replace("\r\n", "\n"))
    raw = re.sub(r"(?m)(?<!:)//[^\n]*", "", raw)
    strings = dict(re.findall(r'(?m)^\s*#let\s+([\w-]+)\s*=\s*"([^"\n]*)"', raw))
    named = re.search(r'\b(?:author|name)\s*:\s*\(?\s*(?:name\s*:\s*)?(?:"([^"]+)"|([\w-]+))', raw)
    name = strings.get("name") or strings.get("author") or ""
    if not name and named:
        name = named.group(1) or strings.get(named.group(2), "")
    contact = [strings[k] for k in ("location", "github", "linkedin", "personal-site", "website") if strings.get(k)]
    out, i = [], 0

    def value(v):
        v = v.strip()
        d = re.match(r"dates-(?:helper|util)\(([\s\S]*)\)$", v)
        if d:
            return " – ".join(re.findall(r'"([^"]*)"', d.group(1)))
        if v[:1] == "[" and v[-1:] == "]":
            return inline(v[1:-1])
        q = re.findall(r'"((?:[^"\\]|\\.)*)"', v)
        return " ".join(q) if q else strings.get(v, "")

    def split_args(s):
        parts, depth, quote, cur = [], 0, False, ""
        for j, c in enumerate(s):
            if c == '"' and s[j - 1:j] != "\\":
                quote = not quote
            if not quote:
                depth += c in "([{"
                depth -= c in ")]}"
                if c == "," and depth == 0:
                    parts.append(cur)
                    cur = ""
                    continue
            cur += c
        return parts + [cur]

    def inline(s):
        s = re.sub(r'#link\("([^"]*)"\)\s*\[([^\]]*)\]', lambda m: "" if "redacted" in m[1] else f"[{m[2].strip()}]({m[1]})", s)
        s = re.sub(r'#link\("([^"]*)"\)', lambda m: "" if "redacted" in m[1] else m[1], s)
        s = re.sub(r"#(?:h|v|line|pagebreak|colbreak)\([^)]*\)", " | ", s)
        s = re.sub(r"#[\w.-]+(?:\([^()]*\))?\[([^\[\]]*)\]", r"\1", s)
        s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"**\1**", s)
        s = re.sub(r"(?<!\w)_([^_\n]+)_(?!\w)", r"*\1*", s)
        return re.sub(r"\\([^\w\s])", r"\1", s).replace("---", "—").replace("--", "–")

    while m := re.compile(r"(?m)^[ \t]*#([\w.-]+)").search(raw, i):
        out.append(inline(raw[i:m.start()]))
        j, fn = m.end(), m.group(1)
        if fn in ("let", "show", "set", "import", "include"):
            depth = 0
            while j < len(raw) and (raw[j] != "\n" or depth > 0):
                depth += raw[j] in "([{"
                depth -= raw[j] in ")]}"
                j += 1
            i = j
            continue
        args = []
        if raw[j:j + 1] == "(":
            inner, j = group(raw, j, "(", ")")
            args = [a for a in split_args(inner) if a.strip()]
        blocks = []
        while raw[j:j + 1] == "[":
            b, j = group(raw, j, "[", "]")
            blocks.append(inline(b))
        fields = {}
        for n, a in enumerate(args):
            k = re.match(r"\s*([\w-]+)\s*:(?!//)", a)
            fields[k.group(1) if k else str(n)] = value(a[k.end():] if k else a)
        fields = {k: v for k, v in fields.items() if v and k not in ("consistent", "size", "weight", "fill", "font", "style")}
        order = ("title", "position", "role", "activity", "name", "institution", "company", "degree", "dates", "date")
        vals = [fields[k] for k in order if k in fields] + [v for k, v in fields.items() if k not in order]
        if fn == "link":
            out.append(inline(raw[m.start():j]))
        elif len(vals) >= 2:
            out.append(entry(vals) + "\n" + "\n".join(blocks) + "\n")
        else:
            out.append("\n" + " | ".join(vals) + "\n".join(blocks) + "\n")
        i = j
    out.append(inline(raw[i:]))
    text = re.sub(r"(?m)^[ \t]*(=+)[ \t]*(.+)$", lambda m: f"\n{'#' * max(2, len(m[1]))} {m[2]}\n", "".join(out))
    return " | ".join(contact) + "\n\n" + text, name


# ------------------------------------------------------------------ JSON / YAML

TITLE = ("position", "title", "role", "jobTitle", "institution", "school", "university", "name", "label", "degree",
         "studyType", "area", "field", "company", "organization", "organisation", "employer", "entity", "network",
         "language", "issuer", "awarder", "publisher")
START = ("startDate", "start_date", "start", "from")
END = ("endDate", "end_date", "end", "to", "until")
WHEN = ("date", "dates", "period", "duration", "releaseDate", "graduation", "graduationDate", "year", "time")
SKIP = {"date_of_birth", "dateOfBirth", "birthDate", "dob", "zip", "zip_code", "zipCode", "postal_code", "id", "icon", "image", "picture", "photo", "logo", "email", "phone", "address", "postalCode", "design", "locale",
        "$schema", "meta", "rendercv_settings", "theme", "color", "fluency_level", "settings", "email_address"}


def nice(k):
    k = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", str(k)).replace("_", " ").replace("-", " ").strip()
    return k[:1].upper() + k[1:]


def scalar(v):
    s = re.sub(r"\s+", " ", str(v)).strip()
    return re.sub(r"\\([&%$#_])", r"\1", re.sub(r"\\textbf\{([^{}]*)\}", r"**\1**", s))


def flat(v):
    if isinstance(v, dict):
        return ", ".join(x for x in (flat(y) for k, y in v.items() if k not in SKIP) if x)
    if isinstance(v, list):
        return ", ".join(x for x in map(flat, v) if x)
    return "" if v in (None, "", True, False) or "redacted" in str(v) else scalar(v)


def record(d):
    d = {k: v for k, v in d.items() if v not in (None, "", [], {}) and k not in SKIP}
    lists = {k: v for k, v in d.items() if isinstance(v, list)}
    keys = list(d)
    # {"name"/"label"/"category": "Languages", "keywords"/"details"/"items": ...} is a skills row
    words = next((k for k in ("keywords", "details", "items", "skills") if k in d), None)
    if words and len(d) <= 3 and not any(k in d for k in START + END + WHEN):
        label = next((flat(d[k]) for k in keys if k not in (words, "level") and not isinstance(d[k], (list, dict))), "")
        return f"- **{plain(label)}:** {flat(d[words])}\n" if label else f"- {flat(d[words])}\n"
    start = next((flat(d.pop(k)) for k in START if k in d), "")
    end = next((flat(d.pop(k)) for k in END if k in d), "")
    when = next((flat(d.pop(k)) for k in WHEN if k in d), "")
    if start:
        when = f"{start} – {end or 'Present'}"
    elif end:
        when = end
    titles = [flat(d.pop(k)) for k in TITLE if k in d and not isinstance(d[k], (list, dict))]
    titles = list(dict.fromkeys(t for t in titles if t))
    url = next((flat(d.pop(k)) for k in ("url", "link", "website", "github") if isinstance(d.get(k), str)), "")
    place = flat(d.pop("location")) if "location" in d else ""
    if len(d) == 0 and not when and len(titles) <= 2:
        text = " — ".join(titles) or url
        return f"- {text}\n" if text else ""
    head = " — ".join(titles) or url
    out = f"\n### {head}{f' ({when})' if when else ''}\n\n" if head else (f"\n**{when}**\n\n" if when else "")
    line = " | ".join(x for x in (place, url if head != url else "") if x)
    out += line + "\n\n" if line else ""
    for k, v in d.items():
        if k in lists:
            continue
        t = flat(v)
        if t:
            out += (t if k in ("summary", "description", "details", "about") else f"**{nice(k)}:** {t}") + "\n\n"
    for k, v in lists.items():
        if k in d:
            if len(v) > 0 and all(not isinstance(x, (dict, list)) and len(str(x)) < 40 for x in v) and k not in (
                    "highlights", "bullets", "responsibilities", "achievements"):
                out += f"**{nice(k)}:** {flat(v)}\n\n"
            else:
                out += "".join(f"- {flat(x)}\n" for x in v if flat(x)) + "\n"
    return out


def block(v):
    if isinstance(v, list):
        if v and all(not isinstance(x, (dict, list)) and len(str(x)) < 40 for x in v):
            return flat(v) + "\n"
        return "".join(record(x) if isinstance(x, dict) else f"- {flat(x)}\n" for x in v)
    if isinstance(v, dict):
        if any(isinstance(x, (list, dict)) for x in v.values()):
            return "".join(f"- **{nice(k)}:** {flat(x)}\n" if not isinstance(x, list) or not any(isinstance(y, dict) for y in x)
                           else f"\n### {nice(k)}\n\n" + block(x) for k, x in v.items() if k not in SKIP and flat(x))
        return record(v) if any(k in v for k in TITLE + START) else "".join(
            f"- **{nice(k)}:** {flat(x)}\n" for k, x in v.items() if k not in SKIP and flat(x))
    return flat(v) + "\n"


def structured(data):
    data = data.get("resume", data) if isinstance(data, dict) and isinstance(data.get("resume"), dict) else data
    if not isinstance(data, dict):
        return "", ""
    cv = data.get("cv") if isinstance(data.get("cv"), dict) else data
    basics = next((cv[k] for k in ("basics", "personal", "personalInfo", "personal_info", "contact", "header", "profile", "info",
                                   "about") if isinstance(cv.get(k), dict)), {})
    source = {**{k: v for k, v in cv.items() if not isinstance(v, (list, dict))}, **basics}
    name = flat(source.get("name") or source.get("fullName") or source.get("full_name") or "")
    contact, summary = [], ""
    for k in ("label", "headline", "title"):
        if flat(source.get(k)):
            contact.append(flat(source[k]))
            break
    for k in ("location", "url", "website", "github", "linkedin"):
        v = source.get(k)
        if k == "location" and isinstance(v, dict):
            v = [v.get("city"), v.get("region"), v.get("countryCode")]
        if flat(v):
            contact.append(flat(v))
    for p in (source.get("profiles") or []) + (cv.get("social_networks") or []) if isinstance(source.get("profiles") or [], list) else []:
        if isinstance(p, dict):
            contact.append(f"{flat(p.get('network'))}: {flat(p.get('url') or p.get('username'))}")
    summary = flat(source.get("summary") or source.get("objective") or "")
    out = " | ".join(dict.fromkeys(c for c in contact if c)) + "\n\n" + (f"## Summary\n\n{summary}\n\n" if summary else "")
    sections = cv.get("sections") if isinstance(cv.get("sections"), dict) else cv
    for k, v in sections.items():
        if v is basics or k in SKIP or k == "social_networks" or (sections is cv and not isinstance(v, (list, dict))) or not flat(v):
            continue
        out += f"\n## {nice(k)}\n\n{block(v)}\n"
    return out, name


# ------------------------------------------------------------------ Markdown and shared cleanup


def markdown(raw):
    raw = raw.replace("\r\n", "\n")
    front = re.match(r"\s*---\n([\s\S]*?)\n---\s*\n", raw)
    name = ""
    if front:
        raw = raw[front.end():]
    raw = re.sub(r"<!--[\s\S]*?-->|<style[\s\S]*?</style>|<script[\s\S]*?</script>|\{%[\s\S]*?%\}|\{:[^}\n]*\}", "", raw)
    raw = re.sub(r'<a [^>]*href="([^"]*)"[^>]*>([\s\S]*?)</a>', lambda m: f"[{re.sub('<[^>]+>', '', m[2]).strip()}]({m[1]})", raw)
    raw = re.sub(r"(?i)<h([1-6])[^>]*>([\s\S]*?)</h\1>", lambda m: f"\n{'#' * int(m[1])} {re.sub('<[^>]+>', '', m[2]).strip()}\n", raw)
    raw = re.sub(r"(?i)<li[^>]*>", "\n- ", raw)
    raw = re.sub(r"(?i)</?(?:br|p|div|tr|ul|ol|table)\b[^>]*>", "\n", raw)
    raw = re.sub(r"</?[a-zA-Z][^>\n]*>(?<!https)", lambda m: m[0] if re.match(r"<https?:", m[0]) else " ", raw)
    raw = raw.replace("&nbsp;", " ").replace("&amp;", "&").replace("\\newpage", "")
    return re.sub(r"(?m)^(#{1,6})(?=[^#\s])", r"\1 ", raw), name


def clean(text):
    text = re.sub(r"\[[^\[\]]*(?:\[[^\]]*\])?[^\[\]]*\]\((?:mailto:|tel:)?" + REDACTED + r"[^)]*\)", "", text)
    text = re.sub(r"<?(?:mailto:|tel:)?" + REDACTED + ">?", "", text)
    text = re.sub(r"(?im)(?:^|(?<=[|•·]))[ \t]*[-*]*[ \t]*\**(?:e-?mail|phone|tel|mobile|cell|address)\**[ \t]*:?\**[ \t]*(?=$|[|•·])", "", text)
    text = re.sub(r"\]\{\.[\w. -]+\}", "]", text).replace("$\\times$", "×").replace("\\times", "×")
    text = re.sub(r"(?m)^(.*linkedin.*)$", lambda m: re.sub(r"(?<![\w/.])(?:envelope|phone|globe|code)(?= |$)", "", m[1]), text, count=1)
    text = re.sub(r"\[\s*\]\([^)]*\)", "", text).replace("\u00a0", " ").replace("\u200b", "").replace("\t", " ")
    text = re.sub(r"(?m)^\s*[-*•]\s*$", "", text)
    lines = []
    for ln in text.split("\n"):
        if not re.match(r"\s*\|.*\|\s*$", ln) or not re.search(r"\w", ln):
            ln = re.sub(r"(?:[ \t]*\|[ \t]*){2,}", " | ", ln)
            ln = re.sub(r"^([ \t]*(?:- )?)[|•·,\s]+(?=\S)", r"\1", ln) if not ln.lstrip().startswith("- ") else ln
            ln = re.sub(r"[ \t]*[|•·]?[ \t]*$", "", ln)
        ln = re.sub(r"(?<=\S)[ \t]{2,}", " ", ln)
        ln = re.sub(r"[ \t]+([,;.])(?=\s|$)", r"\1", ln)
        lines.append(ln if ln.lstrip().startswith("- ") else ln.strip())
    text = "\n".join(lines)
    text = re.sub(r"(?:\b\d+(?:\.\d+)? ?pt\b ?){2,}|(?:\b\d+(?:\.\d+)?pt){2,}\b|(?<!\S)\*{4}(?!\S)", "", text)
    text = re.sub(r"(?m)^(#{1,6} .*)$", r"\n\1\n", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def looks_like_name(s):
    return bool(s) and len(s) < 50 and 1 <= len(s.split()) <= 6 and not re.search(
        r"\d|[@/:=]|(?i:resume|résumé|curriculum|education|experience|engineer|developer|summary|university)", s)


def with_name(text, name, fallback):
    """Put the person's name first as the only '# ' heading."""
    if len(re.findall(r"(?m)^## ", text)) < 3:
        text = re.sub(r"(?m)^\*\*([A-Z][A-Za-z &/]{3,40})\*\*:?$", r"## \1", text)
    head, sep, rest = text.partition("\n## ") if not text.startswith("## ") else ("", "\n## ", text[3:])
    lines = [ln for ln in head.split("\n") if ln.strip()]
    if not looks_like_name(name):
        name = ""
        for ln in lines[:4]:
            first, *others = re.split(r"\s+[|•·—–]\s+", re.sub(r"^#+\s*", "", ln))
            if looks_like_name(plain(first)):
                name = plain(first)
                break
    kept = []
    for ln in lines:
        bare = re.sub(r"^#+\s*", "", ln)
        first, *others = re.split(r"\s+[|•·—–]\s+", bare)
        if name and plain(first).lower() == name.lower():
            bare = " | ".join(others)
        if bare.strip():
            kept.append(bare if not ln.startswith("###") else ln)
    if name.isupper():
        name = name.title()
    contact = " | ".join(kept) if kept and all(len(plain(k)) < 120 for k in kept) and len(kept) < 9 else "\n\n".join(kept)
    rest = re.sub(r"(?m)^# ", "## ", rest)
    return f"# {name or fallback}\n\n{contact}\n\n" + (f"## {rest}" if sep else "")


def convert(raw, ext, fallback_name):
    if ext == "tex" or "\\begin{document}" in raw:
        text, name = Latex(raw).markdown()
    elif ext == "typ":
        text, name = typst(raw)
    elif ext == "json":
        text, name = structured(json.loads(raw))
    elif ext in ("yaml", "yml"):
        import yaml
        text, name = structured(yaml.safe_load(raw.replace(": [email redacted]", ": ''").replace(": [phone redacted]", ": ''")))
    else:
        text, name = markdown(raw)
        if not re.search(r"(?m)^## ", text):
            text = re.sub(r"(?m)^#{3,} ", "## ", text) if re.search(r"(?m)^#{3,} ", text) else re.sub(
                r"(?m)^\*\*([A-Z][A-Za-z &]{3,40})\*\*:?\s*$", r"## \1", text)
            if len(re.findall(r"(?m)^# ", text)) > 2:
                text = re.sub(r"(?m)^# ", "## ", text).replace("## ", "# ", 1)
    return clean(with_name(clean(text), name, fallback_name))
