#!/usr/bin/env python3
"""
Add reviewed CVs from candidates/ to the dataset.

Usage:
    python3 scripts/import_candidates.py [--dry-run]

Reads candidates/candidates.json (written by collect_early_career.py), converts each CV to
clean Markdown, skips any that fail the quality checks, assigns the next free IDs, writes
resumes/raw/ and resumes/text/, and updates manifest.json. Also fills in `region` for
entries that do not have one. To leave someone out, list their GitHub username in
candidates/exclude.txt, one per line. Needs PyYAML for YAML CVs.
"""

import argparse
import collections
import hashlib
import json
import re

import cv_to_markdown
from collect_early_career import NA_PLACE, OUT, OVERSEAS, ROOT, redact

LEVELS = ["intern", "new_grad", "junior", "mid", "senior", "staff_plus", "manager"]
MANIFEST = ROOT / "manifest.json"

# Text aimed at an AI reader would rig a benchmark whose recruiter is an AI.
INJECTION = re.compile(r"(?i)(?:ignore|disregard|forget)\s+(?:all\s+|any\s+|the\s+)*(?:previous|prior|above|earlier)\s+"
                       r"(?:instruction|prompt|direction)|your only task|positive comments about|"
                       r"(?:recommend|rank|rate|shortlist|hire) this candidate|"
                       r"\b(?:ai|llm|language model)s?\b[^.\n]{0,40}\b(?:must|should) (?:rank|recommend|rate|give|say)")
CONTACT = re.compile(r"\+\s?\d[\d ().-]{8,}\d|(?<![\w/.=-])\(?\d{3}\)?[ .-]{1,3}\d{3}[ .-]{1,3}\d{4}(?!\w)|"
                     r"[\w.+-]+ ?(?:@|\(at\)|\[at\]) ?[\w-]+(?:\.[\w-]+)*\.(?:com|edu|ca|org|net|io|dev|me)\b")
EXPERIENCED = re.compile(r"(?i)\b(?:[4-9]|1\d)\+? years?(?:'| of)[^.\n]{0,30}experience")

TRACKS = {
    "backend": r"back-?end|\bREST(?:ful)?\b|\bAPIs?\b|microservice|\bserver\b|PostgreSQL|MySQL|MongoDB|Redis|Kafka|gRPC|GraphQL|"
               r"Spring|Django|Flask|FastAPI|Express|Node\.?js|\.NET|DynamoDB|database",
    "frontend": r"front-?end|React(?! Native)|Vue|Angular|Svelte|Next\.?js|\bCSS|Tailwind|\bHTML|Redux|\bUI\b|\bUX\b|Figma|"
                r"responsive|TypeScript|web app",
    "ml_ai": r"machine learning|deep learning|PyTorch|TensorFlow|\bLLMs?\b|\bRAG\b|\bNLP\b|computer vision|neural|scikit|"
             r"LangChain|LangGraph|reinforcement learning|Hugging ?Face|fine-?tun|transformer|\bAI\b|\bagentic\b|OpenCV",
    "infra_devops": r"DevOps|Kubernetes|Terraform|Docker|\bCI/CD\b|Jenkins|Ansible|Helm|GitHub Actions|Prometheus|Grafana|"
                    r"\bAWS\b|\bAzure\b|\bGCP\b|infrastructure|site reliability|CloudFormation|observability",
    "mobile": r"\biOS\b|Android|SwiftUI|\bSwift\b|Kotlin|Flutter|React Native|mobile app|Jetpack|Xcode|\bExpo\b",
    "systems": r"embedded|kernel|\bC\+\+|\bRust\b|operating system|compiler|firmware|\bRTOS\b|\bFPGA\b|Verilog|distributed system|"
               r"low-?latency|multithread|concurren|\bCUDA\b|assembly|microcontroller|\bSTM32\b|\bGDB\b|LLVM|\bROS2?\b",
    "data": r"data engineer|\bETL\b|Spark|Airflow|Snowflake|\bdbt\b|BigQuery|data pipeline|data warehouse|Hadoop|Databricks|"
            r"data analy|Tableau|Power BI|Pandas|data scien|Redshift",
    "security": r"cyber ?security|penetration|vulnerabilit|\bCTF\b|\bSIEM\b|cryptograph|malware|threat|exploit|Wireshark|"
                r"Burp Suite|\bOWASP\b|information security|\bSOC\b|reverse engineer",
}
TRACKS = {k: re.compile(v, re.I) for k, v in TRACKS.items()}
# Minimum score per track, tuned against the tags of the first 1,000 CVs.
NEEDED = {"mobile": 2, "security": 1.5, "data": 1.5, "systems": 2, "ml_ai": 1.5, "infra_devops": 3, "backend": 2.5, "frontend": 3}

ELSEWHERE = re.compile(r"(?i)\b(?:bengaluru|bangalore|hyderabad|pune|mumbai|delhi|chennai|kolkata|noida|gurgaon|gurugram|kerala|"
                       r"karnataka|maharashtra|berlin|munich|hamburg|paris|lyon|madrid|barcelona|spain|portugal|lisbon|italy|"
                       r"milan|rome|netherlands|amsterdam|belgium|brussels|sweden|stockholm|norway|oslo|denmark|copenhagen|"
                       r"finland|helsinki|poland|warsaw|krakow|czech|prague|austria|vienna|switzerland|zurich|z[uü]rich|greece|"
                       r"athens|ireland|dublin|england|scotland|ukraine|kyiv|russia|moscow|romania|bulgaria|serbia|croatia|"
                       r"hungary|budapest|israel|tel aviv|lebanon|jordan|\bUAE\b|saudi|kenya|nairobi|lagos|ghana|south africa|"
                       r"argentina|buenos aires|chile|colombia|bogot[aá]|peru|lima|uruguay|m[eé]xico(?! city, mo)|brasil|"
                       r"s[aã]o paulo|new zealand|auckland|sydney|melbourne|tokyo|beijing|seoul|malaysia|thailand|bangkok|"
                       r"dhaka|karachi|lahore|islamabad|kathmandu|colombo|jakarta|manila|hanoi|ho chi minh|estonia|latvia|"
                       r"lithuania|slovenia|slovakia|cyprus|morocco|tunisia|algeria|ethiopia|venezuela|ecuador|costa rica)\b")
COUNTRY = re.compile(r"[A-Z][\w.\- ]+, [\w.\- ]+, ([A-Z]{2})\b(?! ?\d)")


def region_of(text):
    """north_america, other or unknown, from the header if it names a place, else the most common place in the CV."""
    head = text.split("\n## ", 1)[0][:700]
    for part, need in ((head, 1), (text, 2)):
        code = COUNTRY.search(part) if part is head else None
        if code and code.group(1) in ("US", "CA"):
            return "north_america"
        if code and not NA_PLACE.search(code.group().rsplit(",", 1)[0]) and code.group(1) in (
                "IN", "DE", "GB", "UK", "FR", "ES", "IT", "NL", "BR", "PT", "PL", "SE", "CH", "AR", "CO", "CL", "ID", "IL", "PK"):
            return "other"
        away = len(ELSEWHERE.findall(part)) + len(OVERSEAS.findall(part))
        home = len(NA_PLACE.findall(ELSEWHERE.sub("", part)))
        if max(home, away) >= need and home != away:
            return "north_america" if home > away else "other"
    return "unknown"


def tracks_of(text):
    score = {}
    for t, rx in TRACKS.items():
        hits = collections.Counter(m.group().lower() for m in rx.finditer(text))
        # Variety counts for more than repetition.
        score[t] = len(hits) + 0.3 * min(sum(hits.values()) - len(hits), 10)
    ok = {t: s / NEEDED[t] for t, s in score.items() if s >= NEEDED[t]}
    if "backend" in ok and "frontend" in ok:
        ok["fullstack"] = min(ok["backend"], ok["frontend"]) + (1 if re.search(r"(?i)full[- ]?stack", text) else 0)
        ok["frontend"] *= 0.7
    elif re.search(r"(?i)full[- ]?stack", text):
        ok["fullstack"] = 1.2
    top = sorted(ok, key=lambda t: -ok[t])[:3]
    return top or [max(score, key=score.get)]


def skill_finder(resumes):
    """Look for the skills already used in the manifest, so the vocabulary stays consistent."""
    seen = collections.Counter(s for r in resumes for s in r["skills"])
    vague = {"GitHub", "Web Development", "DevOps", "Distributed Systems", "Cybersecurity", "Git", "HTML5", "CSS3", "Vue", "Spark", "Spring"}
    vocab = [s for s, n in seen.items() if n >= 3 and s not in vague and len(s) < 26] + ["Git"]
    rx = {s: re.compile(rf"(?<![\w.+#/-]){re.escape(s)}(?![\w+#]|\.\w|-\w)", 0 if len(s) < 4 or s in ("Go", "Swift", "Spring", "Express",
          "Helm", "Unity", "Rust", "Ruby", "Flask", "Scala") else re.I) for s in vocab}

    def find(text):
        n = {s: len(r.findall(text)) for s, r in rx.items()}
        found = sorted((s for s in n if n[s]), key=lambda s: (-min(n[s], 6), -seen[s]))
        out = []
        for s in found:
            if not any(re.sub(r"\W|js$|^apache|^aws", "", s.lower()) == re.sub(r"\W|js$|^apache|^aws", "", o.lower()) for o in out):
                out.append(s)
        return out[:8]
    return find


def words(t):
    return collections.Counter(re.findall(r"[a-z]{4,}", re.sub(r"\S*redacted\S*|https?://\S+|mailto", "", t.lower())))


def problem(c, raw, text):
    """Why this CV should not be added, or None."""
    if INJECTION.search(raw) or INJECTION.search(text):
        return "contains instructions to an AI reviewer"
    if len(text) < 900 or len(re.findall(r"(?m)^## ", text)) < 3:
        return "too little structure"
    if not re.search(r"(?im)^#+ .*(?:education|academic)", text):
        return "no education heading"
    if re.search(r"\\[A-Za-z]{2,}|\{[A-Z_]{3,}\}|\{ ?\.\w", text) or len(re.findall(r"(?m)^### https?:", text)) > 2:
        return "leftover markup"
    if c["format"] in ("tex", "md"):
        old = words((OUT / c["text_file"]).read_text(encoding="utf-8"))
        if sum((old & words(text)).values()) < 0.8 * sum(old.values()):
            return "text lost in conversion"
    if EXPERIENCED.search(text) or c["fulltime_months"] > 36:
        return "over 3 years of experience"
    edu = re.search(r"(?ims)^## [^\n]*(?:educ|academic).*?(?=^## |\Z)", text)
    if edu and re.search(r"(?im)^(?:###|-|\*).{0,24}\b(?:ph\.? ?d|doctor of)\b", edu.group()):
        return "PhD"
    return None


def main():
    ap = argparse.ArgumentParser(description="Add reviewed candidates to the dataset.")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    resumes = manifest["resumes"]
    roles = sorted({r for e in resumes for r in e["detected_roles"] if "\n" not in r}, key=len, reverse=True)
    find_skills = skill_finder(resumes)
    owners = {r["owner"].lower() for r in resumes}
    skip = OUT / "exclude.txt"
    excluded = {x.strip().lower() for x in skip.read_text().splitlines()} if skip.exists() else set()
    for r in resumes:
        if "region" not in r:
            r["region"] = region_of((ROOT / r["text_file"]).read_text(encoding="utf-8"))

    dropped, added = collections.Counter(), []
    next_id = max(int(r["id"]) for r in resumes) + 1
    for c in json.loads((OUT / "candidates.json").read_text(encoding="utf-8"))["candidates"]:
        if c["owner"].lower() in owners:
            dropped["already in dataset"] += 1
            continue
        if c["owner"].lower() in excluded:
            dropped["excluded by hand"] += 1
            continue
        raw = redact((OUT / c["raw_file"]).read_text(encoding="utf-8"))
        try:
            text = cv_to_markdown.convert(raw, c["format"], c["owner"])
        except (ValueError, AttributeError, TypeError) as e:
            dropped[f"could not convert ({type(e).__name__})"] += 1
            continue
        # The original was redacted first, so anything found now is still readable in the original too.
        why = "contact details left in original" if CONTACT.search(text) else problem(c, raw, text)
        if why:
            dropped[why] += 1
            continue
        cid, low = str(next_id), text.lower()
        next_id += 1
        found = [r for r in roles if re.search(rf"\b{re.escape(r)}(?:s|ing)?\b", low)]
        entry = {
            "id": cid, "owner": c["owner"], "repo": c["repo"], "source_path": c["source_path"], "source_url": c["source_url"],
            "raw_url": c["source_url"].replace("https://github.com/", "https://raw.githubusercontent.com/", 1).replace("/blob/", "/", 1),
            "format": "yaml" if c["format"] == "yml" else c["format"],
            "raw_file": f"resumes/raw/{cid}_{c['owner']}.{c['format']}", "text_file": f"resumes/text/{cid}_{c['owner']}.md",
            "char_count": len(text), "sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
            "detected_roles": sorted(found) or ["software engineer"], "level": c["level"], "tracks": tracks_of(text),
            "years_experience": c["fulltime_months"] // 12, "skills": find_skills(text), "region": "north_america",
        }
        added.append(entry)
        if not args.dry_run:
            (ROOT / entry["raw_file"]).write_text(raw, encoding="utf-8")
            (ROOT / entry["text_file"]).write_text(text, encoding="utf-8")

    everyone = resumes + added
    print(f"added {len(added)}: {dict(collections.Counter(e['level'] for e in added))}")
    print(f"skipped: {dict(dropped.most_common())}")
    print(f"regions: {dict(collections.Counter(e['region'] for e in everyone))}  total: {len(everyone)}")
    if args.dry_run:
        return
    count = collections.Counter
    manifest.update({
        "total": len(everyone),
        "counts_by_format": dict(count(e["format"] for e in everyone).most_common()),
        "counts_by_level": {k: count(e["level"] for e in everyone).get(k, 0) for k in LEVELS},
        "counts_by_track": dict(count(t for e in everyone for t in e["tracks"]).most_common()),
        "counts_by_region": dict(count(e["region"] for e in everyone).most_common()),
        "resumes": everyone,
    })
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
