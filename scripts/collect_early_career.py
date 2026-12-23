#!/usr/bin/env python3
"""
Gather candidate North American intern / new-grad software CVs from public GitHub repos.

Usage:
    python3 scripts/collect_early_career.py --cache <dir> [--target 1000] [--max-minutes 60]

Needs an authenticated `gh` CLI and `curl`. Searches and downloads are cached in --cache, so
a stopped run resumes and filter changes can be re-applied without new requests. The cache
holds unredacted files: keep it outside the repo and delete it when you are done.

Accepted CVs go to candidates/ (git-ignored) for review, with emails, phone numbers and
street addresses redacted. Nothing is added to resumes/ or manifest.json.

Rules: bachelor's/master's student or graduate in a software field at a US/Canadian school.
Graduating 2027 or later, or still enrolled with no end date = intern; 2025-2026 = new_grad (at most 24 months full-time work).
PhD and high school students are excluded. One CV per GitHub owner.
"""

import argparse
import collections
import hashlib
import json
import re
import shutil
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "candidates"
MAX_BYTES = 300_000
EXTS = ("tex", "md", "json", "yaml", "yml", "typ")

# ---------------------------------------------------------------- search queries

SCHOOLS = """Georgia Institute of Technology|University of Waterloo|University of Toronto|Purdue University|
University of Illinois|Carnegie Mellon|University of Michigan|University of Texas|UC Berkeley|University of California|
University of Washington|Virginia Tech|University of Maryland|Penn State|Ohio State University|Rutgers University|
Northeastern University|Boston University|New York University|Columbia University|Cornell University|Stanford University|
Arizona State University|University of Arizona|University of Florida|University of Central Florida|Florida State University|
Florida International University|University of South Florida|North Carolina State University|University of North Carolina|
Duke University|University of Virginia|George Mason University|University of Wisconsin|University of Minnesota|
Iowa State University|University of Iowa|Indiana University|Michigan State University|Texas A&M University|Rice University|
University of Houston|Texas State University|University of Colorado|Colorado State University|University of Utah|
Brigham Young University|Oregon State University|University of Oregon|San Jose State University|San Diego State University|
California State University|Cal Poly|University of Southern California|Stony Brook University|University at Buffalo|
Rochester Institute of Technology|Rensselaer Polytechnic|Stevens Institute of Technology|New Jersey Institute of Technology|
Drexel University|Temple University|University of Pittsburgh|University of Pennsylvania|Princeton University|Yale University|
Harvard University|Massachusetts Institute of Technology|University of Massachusetts|Worcester Polytechnic|Tufts University|
University of Connecticut|University of Rochester|Syracuse University|Vanderbilt University|University of Tennessee|
Clemson University|University of South Carolina|University of Georgia|Georgia State University|Kennesaw State University|
Auburn University|University of Alabama|Louisiana State University|University of Kansas|Kansas State University|
University of Missouri|Washington University in St. Louis|University of Nebraska|University of Oklahoma|
Oklahoma State University|University of Kentucky|University of Cincinnati|Case Western Reserve|University of Notre Dame|
Northwestern University|University of Chicago|DePaul University|Illinois Institute of Technology|Johns Hopkins University|
George Washington University|Hunter College|City College of New York|Western Governors University|Oregon Institute|
McGill University|Concordia University|University of British Columbia|Simon Fraser University|University of Alberta|
University of Calgary|McMaster University|University of Ottawa|Carleton University|Queen's University|Western University|
York University|Toronto Metropolitan University|University of Guelph|Wilfrid Laurier University|Ontario Tech University|
University of Victoria|University of Manitoba|University of Saskatchewan|Dalhousie University|Memorial University|
University of New Brunswick|Brock University|University of Windsor|Conestoga College|Seneca College"""
SCHOOL_LIST = [s.strip() for s in SCHOOLS.replace("\n", "").split("|")]


def build_queries():
    """Queries most likely to pay off first: graduation dates, then one per school."""
    dates = ["May 2027", "May 2026", "May 2028", "December 2026", "December 2027", "May 2025", "June 2026",
             "June 2027", "April 2026", "April 2027", "December 2025", "May 2029", "April 2028", "June 2028",
             "August 2026"]
    out = []
    for d in dates:
        for name, ext in (("resume", "tex"), ("resume", "md"), ("cv", "tex"), ("main", "tex")):
            out.append((f'"{d}" "Computer Science" university filename:{name} extension:{ext}', 3))
    for y in ("2026", "2027", "2028", "2029"):
        for ext in ("json", "yaml", "typ"):
            out.append((f'"{y}" "Computer Science" university intern filename:resume extension:{ext}', 3))
            out.append((f'"{y}" "Computer Science" university filename:cv extension:{ext}', 2))
    for ext in ("tex", "md", "json"):
        for s in SCHOOL_LIST:
            out.append((f'"{s}" "Computer Science" filename:resume extension:{ext}', 2))
    return out


# ---------------------------------------------------------------- location

REGIONS = ("Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Hawaii|Idaho|Illinois|Indiana|"
           "Iowa|Kansas|Kentucky|Louisiana|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|"
           "Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|South Carolina|North Dakota|South Dakota|Ohio|"
           "Oklahoma|Oregon|Pennsylvania|Rhode Island|Tennessee|Texas|Utah|Vermont|Virginia|Wisconsin|Wyoming|Ontario|"
           "Qu[eé]bec|British Columbia|Alberta|Manitoba|Saskatchewan|Nova Scotia|New Brunswick|Newfoundland|San Francisco|"
           "Seattle|Boston|Chicago|Toronto|Vancouver|Montr[eé]al|Ottawa|United States|U\\.?S\\.?A|Canada")
ABBR = ("AL|AZ|AR|CA|CO|CT|DC|DE|FL|GA|IL|IN|IA|ID|KS|KY|LA|MA|MD|ME|MI|MN|MO|MS|MT|NC|ND|NE|NH|NJ|NM|NV|NY|OH|OK|OR|"
        "PA|RI|SC|SD|TN|TX|UT|VA|VT|WA|WI|WV|WY|ON|BC|QC|AB|MB|SK|NS|NB|NL")
SHORT = ("Georgia Tech|UIUC|UCLA|UCSD|UCSB|UC (?:San Diego|Davis|Irvine|Santa|Riverside|Merced|Los)|UT (?:Austin|Dallas|"
         "Arlington)|NYU|Stanford|Purdue|Carnegie Mellon|Waterloo|McGill|Cornell|Rutgers|Northeastern|Virginia Tech|"
         "Penn State|Cal Poly|Texas A.{0,3}M|Caltech|MIT(?!-)|Dartmouth|Brown University|Princeton|Harvard|Yale|Rensselaer|RPI")
NA_PLACE = re.compile(rf"\b(?:{REGIONS})\b|[A-Za-z.]{{3,}}, ?(?:{ABBR})\b(?!\w)|\b(?:{SHORT})\b|"
                      + "|".join(re.escape(s) for s in SCHOOL_LIST))
OVERSEAS_CAMPUS = re.compile(r"(?i)abu dhabi|shanghai|qatar|doha|dubai|kunshan|incheon")
OVERSEAS = re.compile(r"(?i)\bnational institute of technology|\bindia\b|\bchina\b|pakistan|bangladesh|nepal|vietnam|"
                      r"singapore|\bkorea\b|germany|france|united kingdom|\bUK\b|nigeria|egypt|t[uü]rkiye|turkey|brazil|"
                      r"rwanda|australia|\biran\b|philippines|indonesia|sri lanka|hong kong|taiwan|\bjapan\b|"
                      r"cambridge university|university of cambridge")

# ---------------------------------------------------------------- text extraction


def strip_comments(raw, ext):
    if ext == "tex":
        return re.sub(r"(?<!\\)%[^\n]*", "", raw)
    if ext in ("yaml", "yml"):
        return re.sub(r"(?m)^\s*#[^\n]*", "", raw)
    if ext == "typ":
        return re.sub(r"(?m)(?<!:)//[^\n]*", "", raw)
    return re.sub(r"<!--[\s\S]*?-->", "", raw)


def json_lines(v, depth=0):
    if isinstance(v, dict):
        for k, x in v.items():
            if isinstance(x, (dict, list)):
                if depth == 0:
                    yield f"\n## {k}"
                yield from json_lines(x, depth + 1)
            elif x not in (None, ""):
                yield f"{k}: {x}" if depth <= 1 else str(x)
    elif isinstance(v, list):
        for x in v:
            yield from json_lines(x, depth + 1)
            if depth <= 1:
                yield ""
    elif v not in (None, ""):
        yield str(v)


def to_text(raw, ext):
    """Readable plain text, with section headings as '## Heading' lines."""
    raw = strip_comments(raw.replace("\r\n", "\n"), ext)
    if ext == "json":
        try:
            return "\n".join(json_lines(json.loads(raw)))
        except (ValueError, RecursionError):
            return ""
    if ext in ("yaml", "yml"):
        return re.sub(r"(?m)^( {0,4})([A-Za-z_ ]+):\s*$", r"\n## \2", raw)
    if ext == "typ":
        return re.sub(r"(?m)^\s*=+\s*(.+)$", r"\n## \1", raw)
    if ext == "tex":
        body = raw.split("\\begin{document}", 1)[-1]
        body = re.sub(r"\\(?:cv|res(?:ume)?)?(?:sub)*section\w*\*?\s*(?:\[[^\]]*\])?\s*\{((?:[^{}]|\{[^{}]*\})*)\}",
                      r"\n## \1\n", body, flags=re.I)
        body = re.sub(r"\\begin\{\w*section\w*\}\s*\{([^{}]*)\}", r"\n## \1\n", body, flags=re.I)
        body = re.sub(r"\\href\s*\{([^{}]*)\}\s*\{", r"\1 {", body)
        body = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])?", "\n", body)
        body = re.sub(r"\\(?:vspace|hspace|setlength|fontsize|color|textcolor)\*?\s*\{[^}]*\}", " ", body)
        body = body.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_").replace("\\#", "#").replace("\\$", "$")
        body = body.replace("\\\\", "\n").replace("~", " ")
        body = re.sub(r"\\item\b", "\n- ", body)
        body = re.sub(r"\\[A-Za-z@]+\*?(?:\[[^\]]*\])?", " ", body)
        body = re.sub(r"\}\s*\{", " | ", body)
        body = re.sub(r"[{}$]", " ", body)
        return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n\n", body)).strip()
    text = re.sub(r"<(?!https?:|mailto:)[^>\n]+>", " ", raw)
    return re.sub(r"(?m)^\s*\*\*([A-Z][A-Za-z &]{3,40})\*\*:?\s*$", r"## \1", text)


HEADING = re.compile(r"(?m)^\s*(?:#{1,4}\s+(.+)|([A-Z][A-Z &/]{5,40}))\s*$")
OTHER_SECTION = re.compile(r"(?i)experience|employment|\bwork\b|project|skill|certif|award|honou?rs|publication|leadership|"
                           r"activit|volunteer|summary|objective|technologies|technical|interest|language|reference|involvement")


def section(text, want, stop):
    """Text under the first heading matching `want`, up to the next heading matching `stop`."""
    start = None
    for m in HEADING.finditer(text):
        title = m.group(1) or m.group(2)
        if start is None:
            if re.search(want, title[:40]):
                # Some templates put the first entry on the heading line: keep it.
                start = m.end() if len(title) < 60 else m.start()
        elif re.search(stop, title) and len(title) < 60:
            return text[start:m.start()]
    return text[start:start + 3000] if start is not None else ""


# ---------------------------------------------------------------- classification

BAD_PATH = re.compile(r"(?i)template|example|sample|fixture|(?:^|/)tests?/|dummy|demo|tailored|generated|/outputs?/|prompt|"
                      r"node_modules|theme|cover.?letter|scholarship|job_?description")
PLACEHOLDER = re.compile(r"(?i)john doe|jane doe|jake ryan|jake@su|lorem ipsum|\byour name\b|first ?name last ?name|"
                         r"@example\.(?:com|org)|123-456-7890|\b555[-. ]\d{4}|you are an? (?:expert|ai|helpful)|\[company|"
                         r"\[your |university name|company name|\{\{ ?[a-z_.]+ ?\}\}|<<[a-z_ ]+>>|richard hendriks")
HIGH_SCHOOL = re.compile(r"(?i)high school|secondary school|\bacademy\b|\bAP (?:coursework|computer|calculus)|\bSAT\b|weighted")
COLLEGE_DEGREE = re.compile(r"(?i)bachelor|master|associate(?:'?s)? (?:of|in|degree)|undergraduate|\bb\.? ?(?:s|a|sc|eng|math|cs|comp|tech)\b|"
                            r"\bm\.? ?(?:s|sc|eng|cs)\b|honou?rs (?:computer|b)|co-?op")
MBA = re.compile(r"(?i)\bMBA\b|master of business")
PHD = re.compile(r"(?i)\bph\.? ?d\b|doctor of philosophy|doctoral|doctorate")
DEGREE = re.compile(r"(?i)bachelor|master|associate|\bb\.? ?s\.? ?(?:c|e)?\b|\bb\.? ?a\.?(?:sc)?\b|\bb\.?(?:eng|math|cs|comp|tech)\b|"
                    r"\bm\.? ?s\.? ?(?:c|e)?\b|\bm\.?eng\b|\bmcs\b|honou?rs|diploma|undergraduate|major|baccalaur|\bco-?op\b")
FIELD = re.compile(r"(?i)comput(?:er|ing|ational)|software|informatics|data science|artificial intelligence|machine learning|"
                   r"information (?:technology|systems|science)|cyber ?security|electrical (?:and|&) comp|\bEECS\b|\bCSE?\b|"
                   r"robotics|web development|game (?:design|development)|human-computer")
MONTHS = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
MONTHS.update(winter=1, spring=5, summer=8, fall=9, autumn=9)
MON = (r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|winter|spring|summer|fall|autumn)[a-z]*\.?,?\s*'?")
DATE = rf"(?:{MON}\s*20\d\d|\d{{1,2}}/20\d\d|20\d\d-\d\d(?:-\d\d)?|20\d\d)"
RANGE = re.compile(rf"(?i)({DATE})\W{{0,12}}(?:to|until|through|enddate:?)?\W{{0,6}}({DATE}|present|current|now|ongoing)")
STUDENT_JOB = re.compile(r"(?i)intern|co-?op\b|assistant|\bTA\b|tutor|teaching|research|student|fellow|volunteer|freelance|"
                         r"part.?time|undergrad|grader|club|president|lead(?:er)?ship|ambassador|instructor|contributor|member")
CS_JOB = re.compile(r"(?i)engineer|developer|programmer|analyst|architect|consultant|devops|administrator|scientist")
SENIOR = re.compile(r"(?i)\b(?:senior|sr\.?|staff|principal|lead) (?:software|backend|frontend|full|data|devops|engineer|developer)")
ONGOING = re.compile(r"(?i)(?:-\d\d){0,2}\W{0,15}(?:end[-_ ]?date\W{0,6})?(?:present|current|now|ongoing)\b")
NOW = 2026 * 12 + 12


def month_index(s):
    s = s.lower()
    if re.match(r"present|current|now|ongoing", s):
        return NOW
    year = int(re.search(r"20\d\d", s).group())
    name = re.match(r"[a-z]+", s)
    if name:
        month = next((v for k, v in MONTHS.items() if name.group().startswith(k)), 6)
    else:
        num = re.match(r"(\d{1,2})/", s) or re.search(r"20\d\d-(\d\d)", s)
        month = int(num.group(1)) if num else 6
    return year * 12 + month


def study_span(near, grad):
    """Start and end month of the latest degree; assumes 4 years (2 for a master's) if no start is given."""
    for m in RANGE.finditer(near):
        a, b = month_index(m.group(1)), month_index(m.group(2))
        if a < b and b // 12 in (grad, grad + 1) and str(grad) in m.group(2):
            return a, b
    masters = re.search(r"(?i)master|\bm\.? ?s\.?c?\b|\bm\.?eng", near)
    return (grad - (2 if masters else 4)) * 12 + 8, grad * 12 + 6


def fulltime_months(text, study):
    """Rough months of professional work outside the latest degree, counting overlaps once."""
    exp = section(text, r"(?i)experience|employment|\bwork\b", r"(?i)education|project|skill|certif|award|leadership|volunteer|"
                                                          r"publication|activit|research|teaching")
    spans, prev = [], 0
    for m in RANGE.finditer(exp):
        around = exp[max(prev, m.start() - 160):m.end() + 120]
        prev = m.end()
        a, b = month_index(m.group(1)), min(month_index(m.group(2)), NOW)
        if b > a and CS_JOB.search(around) and not STUDENT_JOB.search(around):
            spans += [(x, y) for x, y in ((a, min(b, study[0])), (max(a, study[1]), b)) if y > x]
    total, last = 0, 0
    for a, b in sorted(spans):
        total += max(0, b - max(a, last))
        last = max(last, b)
    return total


def classify(raw, ext, path):
    """Return (reason_rejected, None) or (None, details)."""
    if BAD_PATH.search(path):
        return "template/tailored path", None
    text = to_text(raw, ext)
    if PLACEHOLDER.search(text):
        return "placeholder content", None
    if not 900 < len(text) < 30_000:
        return "bad length", None
    if not re.search(r"(?i)experience|projects?\b|employment|\bwork\b", text):
        return "not a CV", None
    edu = section(text, r"(?i)education|academic (?:background|history)|formation", OTHER_SECTION.pattern)
    if len(edu.strip()) < 30:
        return "no education section", None
    years = [m for m in re.finditer(r"\b20[123]\d\b", edu) if int(m.group()) <= 2031]
    if not years:
        return "no graduation date", None
    grad = max(int(m.group()) for m in years)
    if grad < 2025:
        return "graduated before 2025", None
    at = next(m for m in years if int(m.group()) == grad)
    # Look only around the latest education entry, so an earlier degree abroad cannot count.
    window = edu[max(0, at.start() - 280):at.end() + 200]
    if PHD.search(window):
        return "PhD", None
    if HIGH_SCHOOL.search(window) and not COLLEGE_DEGREE.search(window):
        return "high school student", None
    if not DEGREE.search(window):
        return "no bachelor's/master's degree", None
    if not FIELD.search(window):
        return "not a software field", None
    place = NA_PLACE.search(window)
    if not place:
        return "school not in US/Canada", None
    near = edu[max(0, at.start() - 160):at.end() + 60]
    if MBA.search(near):
        return "MBA", None
    # The place nearest the date belongs to this entry; text after a date is usually the next entry.
    def distance(m):
        gap = m.end() - (at.start() - max(0, at.start() - 280))
        return -gap if gap <= 0 else gap + 60
    home = min(distance(m) for m in NA_PLACE.finditer(window))
    away = min((distance(m) for m in OVERSEAS.finditer(window)), default=10**6)
    if OVERSEAS_CAMPUS.search(near) or away < home:
        return "overseas campus", None
    if not re.search(r"(?i)software|develop|python|java|c\+\+|react|\bsql\b", text):
        return "no software content", None
    if SENIOR.search(text):
        return "senior title", None
    # "2025 - Present" is a start date: still a student, graduation year unknown.
    ongoing = bool(ONGOING.match(edu, at.end()))
    level = "intern" if grad >= 2027 or ongoing else "new_grad"
    months = fulltime_months(text, study_span(near, grad))
    if level == "new_grad" and months > 24:
        return "over 24 months full-time", None
    return None, {"level": level, "graduation_year": None if ongoing else grad, "region_signal": place.group(), "fulltime_months": months,
                  "text": text}


# ---------------------------------------------------------------- redaction

EMAIL = re.compile(r"[\w.+\-\\]+\s?(?:@|\\at\b\{?\}?|\[at\]|\(at\))\s?[\w\-]+(?:(?:\.|\s?\[dot\]\s?|\s?\(dot\)\s?)[\w\-]+)+", re.I)
PHONE = re.compile(r"\(\s*\d{3}\s*\\?\)[\s.\-~–‑‒—]*\d{3}[\s.\-~–‑‒—]*\d{4}(?!\d)|(?<![\w/.\-=])(?:\+?1[\s.\-~]*)?(?:\\?\(\s*\d{3}\s*\\?\)|\d{3})(?:[\s.\-~–‑‒—${}]|\\[,;: ]?)*\d{3}(?:[\s.\-~–‑‒—${}]|\\[,;: ]?)*\d{4}(?![\w\-])"
                   r"|(?<![\d/])(?:\+|\\\+|\$\+\$)\s?\d(?:[\d\s().\-~–‑$/{}]|\\[,;: ]){7,28}\d(?!\w)")
TEL = re.compile(r"(?i)(tel:|wa\.me/|callto:|(?:phone|mobile|tel)=)[+\d().\-\s%]{7,}")
STREET = re.compile(r"\b\d{1,6}\s+(?:[NSEW]\.?\s+)?(?:[A-Z0-9][\w.']*\s+){1,4}(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|"
                    r"Drive|Dr|Court|Ct|Circle|Cir|Place|Pl|Way|Terrace|Ter|Parkway|Pkwy|Crescent|Cres|Highway|Hwy|"
                    r"STREET|ST|AVENUE|AVE|ROAD|RD|BOULEVARD|BLVD|LANE|LN|DRIVE|DR|COURT|CT|WAY|PKWY)\b\.?"
                    r"(?:,?\s*(?:Apt|Unit|Suite|Ste|#)\.?\s*\w+)?")
POSTCODE = re.compile(rf"(\b(?:{ABBR}|{REGIONS})),?[ ~]*\d{{5}}(?:-\d{{4}})?\b|\b[ABCEGHJ-NPRSTVXY]\d[A-Z][ ~]?\d[A-Z]\d\b")
BIRTH = re.compile(r"(?i)((?:date[ _-]?of[ _-]?birth|birth[ _-]?date|\bd\.?o\.?b\b\.?)[\"'*}]*\s*[:=]?[\s{*]*)[\"']?[\w][\w ,./-]{3,18}\d[\"']?")
DOC_KEY = re.compile(r"(https://[\w.-]*(?:googleusercontent|google)\.com/[^\s)\"'}?]*)\?key=[\w-]+")
FIELDS = re.compile(r'(?im)^(\s*"?(?:phone|telephone|mobile|cell|address|street|postalcode|postal_code|postal code|zip|zipcode|zip_code|zip code)"?\s*:\s*)'
                    r'("(?:[^"\\\n]|\\.)*"|\'[^\'\n]*\'|[^\s"\'{\[|>][^\n,]*)')
MACRO = re.compile(r"(\\(?:address|phone|mobile|homephone|telephone|email)\s*(?:\[[^\]]*\])?\s*)\{[^{}]*\}")


def redact(s):
    s = MACRO.sub(r"\1{[redacted]}", s)
    s = FIELDS.sub(r'\1"[redacted]"', s)
    s = EMAIL.sub("[email redacted]", s)
    s = TEL.sub(r"\1[phone redacted]", s)
    s = PHONE.sub("[phone redacted]", s)
    s = STREET.sub("[address redacted]", s)
    s = BIRTH.sub(r'\1"[redacted]"', s)
    s = POSTCODE.sub(lambda m: m.group(1) or "[address redacted]", s)
    return DOC_KEY.sub(r"\1", s)


# ---------------------------------------------------------------- network


def key(s):
    return hashlib.sha256(s.encode()).hexdigest()[:24]


class Searcher:
    """Code search allows 10 requests a minute, so space them out and back off when told to."""

    def __init__(self, cache):
        self.cache, self.last, self.gap, self.blocked = cache, 0.0, 7.0, 0

    def cached(self, q, page):
        return (self.cache / f"s_{key(f'{q}|{page}')}.json").exists()

    def page(self, q, page):
        f = self.cache / f"s_{key(f'{q}|{page}')}.json"
        if f.exists():
            return json.loads(f.read_text())
        for attempt in range(4):
            time.sleep(max(0, self.gap - (time.time() - self.last)))
            self.last = time.time()
            p = subprocess.run(["gh", "api", "-i", "-X", "GET", "search/code", "-f", f"q={q}", "-f", "per_page=100", "-f",
                                f"page={page}"], capture_output=True, text=True)
            head, _, body = p.stdout.replace("\r\n", "\n").partition("\n\n")
            if p.returncode == 0:
                self.blocked = 0
                d = json.loads(body)
                res = {"total": d["total_count"], "items": [
                    {"url": i["html_url"], "path": i["path"], "repo": i["repository"]["full_name"],
                     "owner": i["repository"]["owner"]["login"]} for i in d["items"] if not i["repository"].get("fork")]}
                f.write_text(json.dumps(res))
                return res
            if "rate limit" in p.stderr.lower() or "HTTP 403" in p.stderr or "HTTP 429" in p.stderr:
                # Wait as long as GitHub asks, and slow down from then on.
                after = re.search(r"(?im)^retry-after:\s*(\d+)", head)
                wait = int(after.group(1)) + 5 if after else 60 * 2 ** attempt
                self.gap = min(self.gap * 1.3, 20)
                print(f"rate limited, waiting {wait}s: {p.stderr.strip()[:160]}", flush=True)
                if wait > 900:
                    break
                time.sleep(wait)
            elif "HTTP 5" in p.stderr or "HTTP 408" in p.stderr:
                time.sleep(5)
            else:
                print(f"search failed: {q}: {p.stderr.strip()[:160]}", flush=True)
                return None
        self.blocked += 1
        print(f"search gave up after retries: {q}", flush=True)
        return None


def raw_url(url):
    raw = url.replace("https://github.com/", "https://raw.githubusercontent.com/", 1).replace("/blob/", "/", 1)
    return quote(raw, safe="/:%")


def download(cache, item, offline=False):
    f = cache / f"d_{key(item['url'])}"
    if not f.exists():
        if offline:
            return item, None
        p = subprocess.run(["curl", "-sSf", "--proto", "=https", "-m", "15", "--max-filesize", str(MAX_BYTES), "--",
                            raw_url(item["url"])], capture_output=True)
        if p.returncode:
            return item, None
        f.write_bytes(p.stdout)
    return item, f.read_bytes().decode("utf-8", "replace")


# ---------------------------------------------------------------- main


def main():
    ap = argparse.ArgumentParser(description="Gather candidate North American intern/new-grad CVs for review.")
    ap.add_argument("--cache", required=True, type=Path, help="folder outside the repo for unredacted downloads")
    ap.add_argument("--target", type=int, default=1000)
    ap.add_argument("--max-minutes", type=float, default=60)
    ap.add_argument("--offline", action="store_true", help="re-filter cached files only")
    args = ap.parse_args()
    cache = args.cache.resolve()
    if cache == ROOT or ROOT in cache.parents:
        ap.error("--cache must be outside the repo: it holds unredacted files")
    cache.mkdir(parents=True, exist_ok=True)

    taken = {r["owner"].lower() for r in json.loads((ROOT / "manifest.json").read_text())["resumes"]}
    seen, owners, people, hashes = set(), set(), set(), set()
    stats, kept = collections.Counter(), []
    stage = OUT.with_name("candidates.new")
    # Both folders are this script's own output; candidates/ is replaced only once the run ends.
    if stage.exists():
        shutil.rmtree(stage)
    (stage / "candidates" / "raw").mkdir(parents=True)
    (stage / "candidates" / "text").mkdir()
    base = stage / "candidates"

    def handle(item, raw):
        owner = item["owner"].lower()
        if raw is None:
            stats["download failed"] += 1
            return
        if owner in owners:
            stats["duplicate owner"] += 1
            return
        ext = item["path"].rsplit(".", 1)[-1].lower()
        reason, info = classify(raw, ext, item["path"])
        if reason:
            stats[reason] += 1
            return
        text = info.pop("text")
        contacts = {e.lower() for e in re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", text)}
        contacts |= {m.lower() for m in re.findall(r"linkedin\.com/in/[\w%-]+", text)}
        digest = hashlib.sha256(re.sub(r"\W+", "", text).lower().encode()).hexdigest()
        if digest in hashes or contacts & people:
            stats["duplicate person"] += 1
            return
        owners.add(owner)
        hashes.add(digest)
        people.update(contacts)
        name = f"{item['owner']}"
        (base / "raw" / f"{name}.{ext}").write_text(redact(raw), encoding="utf-8")
        (base / "text" / f"{name}.md").write_text(redact(text).strip() + "\n", encoding="utf-8")
        kept.append({"owner": item["owner"], "repo": item["repo"], "source_path": item["path"], "source_url": item["url"],
                     "format": ext, "raw_file": f"raw/{name}.{ext}", "text_file": f"text/{name}.md", **info})
        stats["ACCEPTED"] += 1

    search, start, done = Searcher(cache), time.time(), 0
    queries = build_queries()
    stopped = "queries exhausted"
    with ThreadPoolExecutor(8) as pool:
        for q, pages in queries:
            if len(kept) >= args.target:
                stopped = "target reached"
                break
            if (time.time() - start) / 60 > args.max_minutes:
                stopped = "time limit"
                break
            if search.blocked >= 3:
                stopped = "rate limited"
                break
            for page in range(1, pages + 1):
                if args.offline and not search.cached(q, page):
                    break
                res = search.page(q, page)
                if not res:
                    break
                fresh = []
                for it in res["items"]:
                    if it["url"] in seen or it["path"].rsplit(".", 1)[-1].lower() not in EXTS:
                        continue
                    seen.add(it["url"])
                    if it["owner"].lower() in taken:
                        stats["already in dataset"] += 1
                    elif it["owner"].lower() in owners:
                        stats["duplicate owner"] += 1
                    elif BAD_PATH.search(it["path"]):
                        stats["template/tailored path"] += 1
                    else:
                        fresh.append(it)
                for it, raw in pool.map(lambda x: download(cache, x, args.offline), fresh):
                    handle(it, raw)
                if res["total"] <= page * 100:
                    break
            done += 1
            if done % 10 == 0:
                print(f"{(time.time() - start) / 60:5.1f} min  {done}/{len(queries)} queries  {len(seen)} files  "
                      f"{len(kept)} accepted", flush=True)

    summary = {"stopped": stopped, "queries_run": done, "files_seen": len(seen), "accepted": len(kept),
               "by_level": dict(collections.Counter(k["level"] for k in kept)), "outcomes": dict(stats.most_common())}
    (base / "candidates.json").write_text(json.dumps({"summary": summary, "candidates": kept}, indent=2) + "\n")
    if OUT.exists():
        shutil.rmtree(OUT)
    base.rename(OUT)
    stage.rmdir()
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
