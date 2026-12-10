"""Download every public OCR AS Ancient History (H007) question paper, mark scheme and examiners' report, plus the
A level (H407) papers whose Section A sets the same period studies, from ocr.org.uk into official-papers/.

H007/01 Relations between Greek states and between Greek and non-Greek states, 492-404 BC (Greek period study)
H007/02 The Julio-Claudian Emperors, 31 BC-AD 68 (Roman period study)
H407/11-13 (Sparta / Athens / Macedon and the Greek world): Section A is the same Greek period study;
H407/21-23 (Republic and empire / The eleven Caesars / Emperors and empire): Section A is the same Roman period study.
Only H407/11 and H407/21 are fetched (their Section A is shared with 12/13 and 22/23); tools/past.py keeps Section A.
Clean names:

    OCR-H007-{01|02}-{QP|MS|ER}-{NOV21|JUN22..JUN25}.pdf · OCR-H407-{11|21}-{QP|MS|ER}-{SERIES}.pdf
    OCR-H007-{01|02}-SAM.pdf, OCR-H407-{11|21}-SAM.pdf (question paper + mark scheme in one)

Usage: python tools/fetch_ocr.py    (re-runnable: skips files already present)
"""
import os, re, json, sys, urllib.request
sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.ocr.org.uk"
PAGE = BASE + "/qualifications/as-and-a-level/ancient-history-h007-h407-from-2017/assessment/"
SPEC = BASE + "/Images/313556-specification-accredited-as-level-gce-ancient-history-h007.pdf"
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}
KINDS = [("question-paper", "QP"), ("mark-scheme", "MS"), ("examiners-report", "ER")]
UNITS = [("relations-between-greek-states", "H007", "01"), ("julio-claudian", "H007", "02"), ("greek-history", "H007", "01"), ("roman-history", "H007", "02"),
         ("sparta-and-the-greek-world", "H407", "11"), ("republic-and-empire", "H407", "21")]


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=240).read()


def manifest(html):
    out, series = {}, None
    for m in re.finditer(r'<h4 id="([^"]*)"[^>]*><span>([^<]*)</span></h4>|<a href="(/Images/[^"]+\.pdf)"', html, re.S):
        if m.group(1):
            sm = re.match(r"(\d{4}) - (June|November) series", m.group(2))
            series = ("JUN" if sm.group(2) == "June" else "NOV") + sm.group(1)[2:] if sm else ("SAM" if m.group(2).startswith("Sample") else None)
            continue
        low = m.group(3).lower()
        if not series:
            continue
        unit = next(((q, c) for k, q, c in UNITS if k in low), None)
        if not unit:
            continue
        if series == "SAM":
            if "h007" in low or "h407-11" in low or "h407-21" in low:
                name = f"OCR-{unit[0]}-{unit[1]}-SAM.pdf"
                out.setdefault(name, {"name": name, "url": BASE + m.group(3), "series": "SAM"})
            continue
        kind = next((v for k, v in KINDS if k in low), None)
        if kind:
            name = f"OCR-{unit[0]}-{unit[1]}-{kind}-{series}.pdf"
            out.setdefault(name, {"name": name, "url": BASE + m.group(3), "series": series})
    return sorted(out.values(), key=lambda r: r["name"])


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = manifest(get(PAGE).decode("utf-8", "replace"))
    rows.append({"name": "OCR-H007-SPEC.pdf", "url": SPEC})
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["name"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["name"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:30s} {len(data) // 1024:6d} KB")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
