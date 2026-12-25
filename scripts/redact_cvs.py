#!/usr/bin/env python3
"""
Redact emails, phone numbers, street addresses and birth dates in CVs already in the dataset.

Usage:
    python3 scripts/redact_cvs.py [--first 1] [--last 1000] [--check]

Rewrites resumes/raw/ and resumes/text/ in place and updates char_count and sha256 in manifest.json.
Originals keep their layout and get "[... redacted]" markers; the Markdown versions drop the details, as
import_candidates.py does. Running it twice changes nothing. --check only reports, and exits 1 if
anything would change. PDFs need PyMuPDF (pip install pymupdf).
"""

import argparse
import base64
import hashlib
import json
import re
from pathlib import Path

from collect_early_career import BIRTH, DOC_KEY, EMAIL, MACRO, PHONE, POSTCODE

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "manifest.json"
MARK = r"\[(?:email |phone |address )?redacted\]"

# Spelled-out, escaped, URL-encoded and HTML-encoded emails that EMAIL does not cover. A plain "at" needs "dot"
# or an email label, so "engineer at Booking.com" is left alone.
EMAIL_ODD = re.compile(r"[\w.+-]+(?:\s+dot\s+[\w-]+)*\s+at\s+[\w-]+\s+dot\s+(?:com|org|net|io|dev|edu)\b"
                       r"|[\w.+-]+\s*[`(\[]\s?(?:at|@)\s?[`)\]]\s*[\w-]+(?:\s*(?:\.|[(\[]\s?dot\s?[)\]])\s*[\w-]+)+"
                       r"|(?<=mail: )[\w.+-]+ at [\w-]+\.\w+|(?<=mail: \*)[\w.+-]+ at [\w-]+\.\w+"
                       r"|[\w.+\\-]+(?:@|%40)[\w-]+(?:\\?\.[\w-]+)+|(?:&#x?[0-9a-f]+;){8,}", re.I)
# Git remotes, package versions, "Developer @ Company.com" and Mastodon handles.
NOT_EMAIL = re.compile(r"(?i)^git@|@v?\d+(?:\.\d+)*$|\s@|@\s|\.social$|@(?:mastodon|hachyderm|fosstodon|xoxo|noitl|subspacelink|pixelfed)\.")
TEL = re.compile(r"(?i)(tel:(?://)?|wa\.me/|callto:|(?:phone|mobile|tel)=)[+\d(][+\d().\-\s%]{5,}\d")
BASE64 = re.compile(r"\b[A-Za-z0-9+/]{12,}={1,2}")
# Local formats: a number right after a phone label or icon, or grouped digits with a leading 0.
LABEL_PHONE = re.compile(r"(?i)((?:\b(?:phone|mobile|tel|telephone|cell|whatsapp|gsm|contact no)\b\.?|\b[mtp]:|[📞📱☎✆]\ufe0f?|fa-?(?:phone|mobile)\w*)[\s:*_|}\]){\\~/-]{0,20})"
                         r"((?:\(?\+?|\\\+)\d(?:[\d \t().\-–/~]|\\[,;: ]){5,22}\d)(?![\w/])")
LOCAL_PHONE = re.compile(r"(?<![\w/.=%\-])\(?0[1-9]\d{0,3}\)?[ .\-/]{1,3}\d{2,4}(?:[ .\-]\d{2,4}){1,4}(?![\w/.\-])|(?<![\w/.=%\-])0[1-9]\d{8,9}(?![\w/.\-])"
                         r"|(?<![\w/])\(\d{3}\)[ ·]{0,3}\d{2,4}[ ·\-]{1,3}\d{3,6}(?:[ \-]\d{3,4})?(?!\w)|\(\+\d{1,3}\)[ \t·.\-\d]{8,}\d")
IS_DATE = re.compile(r"(?:19|20)\d\d(?!\d)")
STREET = re.compile(r"\b\d{1,6}[A-Z]?[ ~]+(?:[NSEW]\.?[ ~]+)?(?:[A-Z0-9][\w.']*[ ~]+){1,4}(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|LN|"
                    r"Drive|Court|Ct|Circle|Cir|(?<!\dst )(?<!\dnd )(?<!\drd )(?<!\dth )Place|Way|Terrace|Parkway|Pkwy|Crescent|Cres|Highway|Hwy|"
                    r"STREET|AVENUE|AVE|ROAD|RD|BLVD|LANE|DRIVE|COURT)\b\.?(?:,?[ ~]*(?:Apt|Unit|Suite|Ste|#)\.?[ ~]*[\w-]+)?")
STREET_INTL = re.compile(r"\b(?:[A-ZÄÖÜ][\wäöüß]*(?:[ -]))?(?:[A-ZÄÖÜ][\wäöüß]*(?:str\.|stra(?:ß|ss)e)|Str\.|Stra(?:ß|ss)e)[ ~]*\d{1,4}[a-z]?\b(?:(?:,[ ~]*|\s*\n[|\s]*)\d{5}\b)?"
                         r"|\b\d{1,4}(?:bis|ter)?,?[ ~]+(?i:rue|avenue|boulevard|chemin|all[ée]e|impasse)[ ~]+(?:(?i:de la|de|du|des|d')[ ~]*)?[A-ZÉ][\wéèêà'-]+(?:[ ~]+[A-ZÉ][\wéèêà'-]+){0,2}"
                         r"|\b\d{1,5},[ ~]*(?:[A-Z][\w.']*[ ~]+){1,4}(?:Street|Road|Avenue|Lane|Close|Drive)\b"
                         r"|\b(?i:p\.? ?o\.? ?box)[ ~]+\d+|\b\d{4}[A-Z]{2}(?= [A-Z][a-z]{3,}\b)")
BOLD_ADDRESS = re.compile(r"(?i)(\*\*(?:[a-z]+ )?address:?\*\*:?[ \t]*)[^\n|]*\d[^\n|]*")
BORN = re.compile(r"(?i)(\bborn\b[^\n\d]{0,60}?(?:on |, )?|(?:date|place)[^\n|]{0,12}of birth\W{1,8})((?:\d{1,2}(?:st|nd|rd|th)?(?: of)? \w+,? \d{4}|\d{1,2}[./-]\d{1,2}[./-]\d{4}|\w+ \d{1,2},? \d{4}))")
KEYS = r'phone|telephone|mobile|cell|address|street|postalcode|postal_code|postal code|zip|zipcode|zip_code|zip code'
FIELD = re.compile(rf'(?im)^([ \t]*(?:[#%/-]+[ \t]*)?(["\']?)(?:{KEYS})\2[ \t]*:[ \t]*)("(?:[^"\\\n]|\\.)+"|\'[^\'\n]+\'|[^\s"\'{{\[|>#&*,][^\n|]*?(?=[ \t]*(?:,?[ \t]*$|\|)))')
INLINE = re.compile(rf'(?i)([{{,]\s*"(?:{KEYS})"\s*:\s*)("(?:[^"\\\n]|\\.)+"|\d+)')


def field(m):
    key, value = m[1].lower(), m[3]
    # "Mobile: React Native" in a skills list is not a phone number.
    if re.search(r"phone|mobile|cell", key) and len(re.findall(r"\d", value)) < 6:
        return m[0]
    return m[0] if "redacted]" in value else m[1] + '"[redacted]"'


def email(m):
    return m[0] if NOT_EMAIL.search(m[0]) else "[email redacted]"


def phone(m):
    # "05.2009-11.2012" and "05-05-2023" are dates; a number right after 8f" is part of an ID.
    before = m.string[max(0, m.start() - 2):m.start()]
    dates = IS_DATE.search(m[0]) and re.fullmatch(r"\(?\d{1,2}[.\-/ ]+(?:\d{1,2}[.\-/ ]+)?\d{4}(?:\D+[\d.\-/ ]*)?", m[0])
    return m[0] if dates or re.fullmatch(r"[0-9a-f]\"", before) else "[phone redacted]"


def base64_email(m):
    try:
        found = re.search(rb"@[\w-]+\.\w", base64.b64decode(m[0]))
    except ValueError:
        return m[0]
    return "[email redacted]" if found else m[0]


def redact(s):
    s = MACRO.sub(r"\1{[redacted]}", s)
    s = FIELD.sub(field, s)
    s = INLINE.sub(r'\1"[redacted]"', s)
    s = EMAIL_ODD.sub(email, EMAIL.sub(email, s))
    s = TEL.sub(r"\1[phone redacted]", s)
    s = LABEL_PHONE.sub(lambda m: m[0] if IS_DATE.search(m[2]) and not m[2].startswith("+") and len(re.sub(r"\D", "", m[2])) < 9
                        or re.search(r"(?:19|20)\d\d\D+(?:19|20)\d\d", m[2]) else m[1] + "[phone redacted]", s)
    s = PHONE.sub(phone, LOCAL_PHONE.sub(phone, s))
    s = BASE64.sub(base64_email, s)
    s = STREET_INTL.sub("[address redacted]", STREET.sub("[address redacted]", s))
    s = re.sub(r'("birth"\s*:\s*\{[^}]*?"date"\s*:\s*)"[^"]+"', r'\1"[redacted]"', s)
    s = BOLD_ADDRESS.sub(r"\1[address redacted]", s)
    s = BORN.sub(r"\1[redacted]", s)
    s = BIRTH.sub(r'\1"[redacted]"', s)
    s = POSTCODE.sub(lambda m: m[1] or "[address redacted]", s)
    return DOC_KEY.sub(r"\1", s)


def quote_yaml(s):
    """Quote plain values that now start with a marker and go on: YAML would read the "[" as a list."""
    return re.sub(rf"(?m)^(\s*(?:- )?(?:[\w-]+: +|- ))({MARK}[^\n\"]*[^\s\"\]][^\n\"]*)$", r'\1"\2"', s)


def field_values(raw):
    """Phone numbers, emails and street addresses held in JSON or YAML fields, to drop from the Markdown too."""
    out = []
    for m in re.finditer(r'(?im)^[ \t]*"?(phone|telephone|mobile|email|address|postalcode)"?[ \t]*:[ \t]*["\']?([^"\'\n]+)', raw):
        v = m[2].strip().rstrip(",")
        if "redacted]" not in v and (m[1].lower() == "email" and "@" in v or len(re.findall(r"\d", v)) >= 5
                                     or m[1].lower() == "address" and re.search(r"\d", v)):
            out.append(v)
    return sorted(out, key=len, reverse=True)


def drop_marks(text):
    """Remove markers, and the links and labels left empty by them, touching only the lines that have one."""
    out = []
    for ln in text.split("\n"):
        if not re.search(MARK, ln):
            out.append(ln)
            continue
        ln = re.sub(r"\[@?" + MARK + r"\]\(<?(https?:[^()\s>]*)>?\)", lambda m: m[0] if re.search(MARK, m[1]) else f"<{m[1]}>", ln)
        ln = re.sub(r"(?<!!)\[([^\[\]]+)\]\(https?:(?!//wa\.me)[^()\s]*" + MARK + r"[^()\s]*\)", r"\1", ln)
        ln = re.sub(r"!?\[(?:[^\[\]]|" + MARK + r")*\]\((?:[^()\s]|" + MARK + r")*" + MARK + r"[^)]*\)", "", ln)
        ln = re.sub(MARK + r"[ \t]*\((?:mobile|home|work|cell)?\)", "[redacted]", ln, flags=re.I)
        ln = re.sub(r"\*\*" + MARK + r"\*\*|<(\w+)>" + MARK + r"</\1>", "", ln)
        ln = re.sub(r"<?(?:mailto:|tel:(?://)?)?[\"']?" + MARK + r"[\"']?>?", "", ln)
        ln = re.sub(r"(?i)(^|[|•·,(])[ \t]*(?:[-*][ \t]+)?[*_]*(?:e-?mail|phone(?: number)?|tel|telephone|mobile|cell|address|date of birth)[*_📧📱📞\ufe0f]*[ \t]*:*[*_]*[ \t]*(?=$|[|•·,)])", r"\1", ln)
        ln = re.sub(r"(,|📍)[ \t]*,", r"\1", ln)
        ln = re.sub(r"[📞📱☎✆📧✉]\ufe0f?[ \t]*(?=$|[|•·])", "", ln)
        ln = re.sub(r"(?:[ \t]*[|•·][ \t]*){2,}", " | ", ln)
        ln = re.sub(r"^[ \t]*[|•·,][ \t]*(?=\S)|[ \t]*[|•·,][ \t]*$", "", ln) if not re.match(r"\s*\|.*\|\s*$", ln) else ln
        if re.search(r"\w", ln):
            out.append(ln.rstrip())
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def redact_pdf(path):
    """Delete matching text and links from a PDF. Returns the new bytes, or None if nothing matched."""
    import fitz
    doc, hits = fitz.open(path), 0
    for page in doc:
        for link in page.get_links():
            uri = link.get("uri") or ""
            if uri.lower().startswith(("mailto:", "tel:")) or redact(uri) != uri:
                page.delete_link(link)
                hits += 1
        chars = []
        for block in page.get_text("rawdict")["blocks"]:
            for line in block.get("lines", []):
                chars += [(c["c"], c["bbox"]) for span in line["spans"] for c in span["chars"]] + [("\n", None)]
        text = "".join(c for c, _ in chars)
        boxes = []
        for rx in (EMAIL, EMAIL_ODD, TEL, PHONE, LABEL_PHONE, LOCAL_PHONE, STREET, STREET_INTL, BIRTH, POSTCODE):
            for m in rx.finditer(text):
                if rx in (EMAIL, EMAIL_ODD) and NOT_EMAIL.search(m[0]):
                    continue
                if rx in (PHONE, LOCAL_PHONE) and phone(m) == m[0]:
                    continue
                boxes += [b for c, b in chars[m.start(2 if rx is LABEL_PHONE else 0):m.end()] if b and c.strip()]
        for x0, y0, x1, y1 in boxes:
            # Shrink each box so that lines above and below survive.
            inset = (y1 - y0) * 0.25
            page.add_redact_annot(fitz.Rect(x0, y0 + inset, x1, y1 - inset), fill=False)
        if boxes:
            page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
            hits += len(boxes)
    meta = doc.metadata
    clean = {k: redact(v) if isinstance(v, str) else v for k, v in meta.items()}
    if clean != meta:
        doc.set_metadata(clean)
        hits += 1
    xmp = doc.get_xml_metadata()
    if xmp and EMAIL.search(xmp):
        doc.del_xml_metadata()
        hits += 1
    return doc.tobytes(garbage=4, deflate=True, no_new_id=True) if hits else None


def main():
    ap = argparse.ArgumentParser(description="Redact contact details in CVs already in the dataset.")
    ap.add_argument("--first", type=int, default=1)
    ap.add_argument("--last", type=int, default=1000)
    ap.add_argument("--check", action="store_true", help="report only; exit 1 if anything would change")
    args = ap.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    changed = []
    for e in manifest["resumes"]:
        if not args.first <= int(e["id"]) <= args.last:
            continue
        raw_path, text_path = ROOT / e["raw_file"], ROOT / e["text_file"]
        old_raw, old_text = raw_path.read_bytes(), text_path.read_bytes()
        if raw_path.suffix == ".pdf":
            raw = redact_pdf(raw_path) or old_raw
        else:
            # surrogateescape keeps any bytes that are not UTF-8 exactly as they were
            raw = redact(old_raw.decode("utf-8", "surrogateescape"))
            if raw_path.suffix in (".yaml", ".yml"):
                raw = quote_yaml(raw)
            raw = raw.encode("utf-8", "surrogateescape")
        marked = old_text.decode("utf-8")
        if raw_path.suffix in (".json", ".yaml", ".yml"):
            for v in field_values(old_raw.decode("utf-8", "replace")):
                marked = marked.replace(v, "[redacted]")
        marked = redact(marked)
        text = drop_marks(marked).encode("utf-8")
        for path, old, new in ((raw_path, old_raw, raw), (text_path, old_text, text)):
            if new != old:
                changed.append(path)
                if not args.check:
                    path.write_bytes(new)
        e["char_count"], e["sha256"] = len(text.decode("utf-8")), hashlib.sha256(raw).hexdigest()
    print(f"{len(changed)} files {'need redaction' if args.check else 'redacted'}")
    if args.check:
        for p in changed:
            print(p.relative_to(ROOT))
        return 1 if changed else 0
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
