"""Everything specific to this site (OCR AS Ancient History, H007) that the shared generator in gen/ and tools/ needs."""
import json, os, re
from bank.topics import TOPICS, BY_SLUG, SECTIONS

BOARD, BOARD_SITE = "OCR", "ocr.org.uk"
COPY = "© OCR (Cambridge University Press & Assessment)"
QUAL, SUBJ, CODE = "AS level", "Ancient History", "H007"
TITLE = "OCR AS Ancient History"
BRAND = "OCR Ancient History · H007"
QUALNAME = "OCR AS Level Ancient History (H007)"
PREFIX = "ocranc:"
SLUG = "ancient-history"
MIN_PER_MARK = 1.5                      # 90 minutes for 60 marks
RATE_TEXT = "OCR's rate, 1½ minutes per mark"
MATERIALS_URL = "https://www.ocr.org.uk/qualifications/as-and-a-level/ancient-history-h007-h407-from-2017/assessment/"
SPEC_URL = "https://www.ocr.org.uk/qualifications/as-and-a-level/ancient-history-h007-h407-from-2017/specification-at-a-glance/"
FOOTER_EXTRA = (" Passages in this site's own questions are paraphrases of ancient writers, written for the site and labelled so. OCR removes "
                "copyright passages from its public question papers; those gaps are OCR's.")
SERIES_ORDER = ["JUN25", "JUN24", "JUN23", "JUN22", "NOV21"]
PAPER_NAME = {"01": "H007/01 Greek period study", "02": "H007/02 Roman period study",
              "11": "H407/11 Greek (A level), Section A", "21": "H407/21 Roman (A level), Section A"}
OPTION_WORD = "Section"
PAPER_WORD = "Component"
TOPIC_GROUP_PILL = False
KINDS = ("explain10", "source20", "essay30")
FILE_RE = r"OCR-H[04]07-(01|02|11|21)-(QP|MS|ER)-([A-Z0-9]+)\.pdf$"
COPY_OFFICIAL = True                    # small enough to copy (about 50 files)
QLAB_X = 62
MS_LAST_PAGES = 4

_man = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "official-papers", "manifest.json")
OFFICIAL_URL = {}

TOPIC_PAST_NOTE = ("Every OCR question on this topic from the public AS papers (June 2022 to June 2025) and Section A of the A level papers H407/11 "
                   "and H407/21 (same period studies, November 2021 to June 2025), newest first, with its mark scheme.")
INDEX_HERO = ("Both AS period studies – Relations between Greek states and between Greek and non-Greek states, 492–404 BC, and the Julio-Claudian "
              "Emperors, 31 BC–AD 68 – with revision notes, key dates and sources, quick checks, original exam-style questions (explain, passage and "
              "essay questions) with OCR-style levels mark schemes, every real OCR question sorted by topic, and mock papers built like OCR's.")
INDEX_NOTE = ("The AS has two papers of 1 h 30 each (50% each). The same period studies are Section A of the A level papers, so the A level "
              "questions on them are included as extra real practice.")
INDEX_JUMP = False
GROUP_SUB = {}
PAST_INTRO = ("Every public H007 paper (June 2022 to June 2025) with mark schemes and examiners' reports, plus Section A of the A level papers "
              "H407/11 and H407/21 on the same period studies. Open a paper question by question to see each question and its mark scheme.")
PAST_NOTE = ("OCR removes copyrighted modern passages from its public papers, so some Q2 passages show only the reference. The A level depth "
             "studies (Section B of H407) are not part of the AS and are left out.")
PAST_COMPACT = False
PAST_ROWS = {1: [("01", "AS"), ("11", "A level Section A")], 2: [("02", "AS"), ("21", "A level Section A")]}
MOCKS_INTRO = ("Practice papers built like OCR's: Section A – Question 1, an explanation question (10), and Question 2, a passage-based question (20); "
               "Section B – one essay from two (30). 60 marks in 1 hour 30 minutes.")
MOCK_HOW = "Answer both questions in Section A and ONE question in Section B. Every answer is marked by levels against AO1, AO2 and AO3."
SPEC_NOTE = "Two examined components, each 1 h 30 and 60 marks (50%). No coursework."
SEARCH_PLACEHOLDER = "e.g. Salamis, Delian League, Pylos, Sejanus, Claudius, Tacitus"
BUILDER_EXAMPLE = "Greek period study"
BUILDER_DEFAULT = 60

TECH = {
    "intro": "How H007 answers are marked by levels of response against AO1 (knowledge), AO2 (analysis and judgement) and AO3 (ancient sources).",
    "aos": [("AO1", "demonstrate knowledge and understanding of the key features and characteristics of the historical periods studied."),
            ("AO2", "analyse and evaluate historical events and historical periods to arrive at substantiated judgements of key concepts such as causation, consequence, continuity, change, similarity, difference and significance."),
            ("AO3", "use, analyse and evaluate ancient sources within their historical context to make judgements and reach conclusions about historical events and periods.")],
    "aos_note": "Q1 (10): AO1 5 + AO2 5. Q2 (20): AO1 5 + AO3 15 – the passage and other ancient sources. Essays (30): AO1, AO2 and AO3 together, marked in five levels.",
    "types": [("Explain how far / why… [10]", "A focused explanation with precise knowledge and at least one ancient source used as evidence; reach a judgement on 'how far'."),
              ("On the basis of this passage and other sources you have studied, how… [20]", "Interpret the passage, test it against other ancient sources, and evaluate their reliability and purpose."),
              ("How far… / To what extent… / '…' How far do you agree? [30]", "A sustained argument using and evaluating a range of ancient sources (Herodotus, Thucydides, Plutarch; Tacitus, Suetonius, Dio, the Res Gestae, coins and inscriptions).")],
    "sections": [("Using ancient sources well", "<ol><li>Name the source precisely (author, work, book).</li><li>Say what it shows and why it says it – the author's purpose, date, audience and evidence.</li>"
                  "<li>Compare it with another source; agreement and disagreement both help a judgement.</li><li>Use sources as evidence for an argument, not as decoration.</li></ol>")],
}


def paper_of(code):
    return 1 if code in ("01", "11") else 2


def keep_item(paper, c):
    return paper in ("01", "02") or c["q"] <= 3          # H407: Section A (the period study) only


def check_paper(paper, series, qs):
    marks = [c["marks"] for c in qs]
    want = [10, 20, 30, 30] if paper in ("01", "02") else [30, 30, 20]
    return marks == want, f"{marks} (expect {want})"


_BOILER = re.compile(r"you must (?:use|consider|analyse).*", re.I | re.S)


def past_topics(it, paper):
    sec = paper_of(paper)
    text = " ".join(s.get("text", "") for s in it.get("subs", [])) or it.get("text", "")
    text = _BOILER.sub("", (it.get("stem") or "") + " " + text).lower()
    src = "greek-sources" if sec == 1 else "roman-sources"
    if re.search(r"how useful|evidence|the sources fail|sources provide|reliab", text):
        return [src]
    if sec == 1:
        if re.search(r"\b(?:479|478|477)\b.*\b44[5-6]\b", text):
            return ["athens-sparta" if "sparta" in text else "delian-league"]
        if re.search(r"\b49[0-2]\b.*\b479\b", text):
            return ["persian-wars"]
    best, score = None, 0
    for t in TOPICS:
        if t["module"] != sec or t["slug"].endswith("sources"):
            continue
        s = sum(text.count(k) * (3 if " " in k else 1) for k in t["kw"])
        if s > score:
            best, score = t["slug"], s
    return [best] if best else [src]


def mock_plan(n):
    return [(1, None, n), (2, None, n)]


def mock_layout(paper, option, n):
    code = f"H007/0{paper}"
    long = "Relations between Greek states and between Greek and non-Greek states, 492–404 BC" if paper == 1 else "The Julio-Claudian Emperors, 31 BC–AD 68"
    tops = [t["slug"] for t in TOPICS if t["module"] == paper]
    base = {"id": f"P{paper}-{n:02d}", "setname": f"Set {n:02d}", "code": code, "long": long, "footer": f"{code} practice set {n:02d}",
            "title": f"{code} {'Greek' if paper == 1 else 'Roman'} period study", "seed": 300 * paper, "total": 60, "minutes": 90,
            "time": "1 hour 30 minutes", "sub": f"AS Ancient History · practice set {n:02d} · 60 marks"}
    base["plan"] = [{"head": "Section A – answer both questions", "qid": "Q1", "kind": "explain10", "k": 1, "topics": tops, "title": ""},
                    {"qid": "Q2", "kind": "source20", "k": 1, "topics": tops, "title": ""},
                    {"head": "Section B – answer ONE question", "qid": "Q3", "kind": "essay30", "k": 2, "topics": tops, "title": "Essay", "distinct": True}]
    return base
