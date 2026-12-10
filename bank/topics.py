"""OCR AS Ancient History (H007) topic tree: the Greek and Roman period studies, one topic per section of the specification.

Component 1 (H007/01, 1 h 30, 60 marks, 50%): Relations between Greek states and between Greek and non-Greek states, 492–404 BC.
Component 2 (H007/02, 1 h 30, 60 marks, 50%): The Julio-Claudian Emperors, 31 BC–AD 68.
Each paper: Section A – Q1 explain (10 marks) and Q2 passage-based question (20 marks); Section B – one essay from two (30 marks).
The same period studies form Section A of the A level papers H407/11 and H407/21, whose questions are included as extra real questions.
"""

SECTIONS = [
    {"n": 1, "name": "Relations between Greek states and between Greek and non-Greek states, 492–404 BC", "short": "Greek period study", "papers": (1,), "letter": "G", "group": "Component 1: Greek"},
    {"n": 2, "name": "The Julio-Claudian Emperors, 31 BC–AD 68", "short": "Roman period study", "papers": (2,), "letter": "R", "group": "Component 2: Roman"},
]
MODULES = SECTIONS
OPTIONS, OPTION_NAME, OPTION_GROUP, HEADING = {}, {}, {}, {}
REQUIRED_PRACTICALS = []

_T = [
    ("G1", "persian-wars", "The Persian Wars, 492–479 BC", 1, "Darius's expedition and Marathon (490); Xerxes' invasion: Thermopylae, Artemisium, Salamis (480), Plataea and Mycale (479); the Hellenic League, medism, and why the Greeks won.",
     ["marathon", "thermopylae", "salamis", "plataea", "xerxes", "darius", "medism", "medise", "hellenic league", "persian war", "artemisium", "mycale", "leonidas", "themistocles", "miltiades", "ionian revolt", "persia"]),
    ("G2", "delian-league", "The Delian League and the Athenian Empire, 478–446 BC", 1, "The foundation of the Delian League under Aristides; tribute, revolts (Naxos, Thasos), the move of the treasury (454); from alliance to empire; Cimon and the Eurymedon.",
     ["delian league", "athenian empire", "tribute", "naxos", "thasos", "cimon", "eurymedon", "aristides", "treasury", "allies", "empire", "oppressive", "cleruch", "coinage decree", "pausanias"]),
    ("G3", "athens-sparta", "Athens and Sparta, 478–431 BC", 1, "Relations between Athens and Sparta after the Persian Wars; the First Peloponnesian War (c.460–446); the Thirty Years Peace (446/5); Samos; the causes of the Peloponnesian War – Corcyra, Potidaea, the Megarian Decree.",
     ["thirty years", "first peloponnesian", "corcyra", "potidaea", "megarian", "outbreak", "causes of the peloponnesian", "samos", "ithome", "helot revolt", "tanagra", "outbreak of the peloponnesian war", "growth of athenian power", "megarian decree"]),
    ("G4", "archidamian-war", "The Archidamian War and the Peace of Nicias, 431–421 BC", 1, "Periclean strategy; the plague; Mytilene; Pylos and Sphacteria; Brasidas in Thrace; Amphipolis; the Peace of Nicias (421) and its failures.",
     ["archidamian", "plague", "mytilene", "pylos", "sphacteria", "brasidas", "amphipolis", "cleon", "nicias", "peace of nicias", "periclean strategy", "plataea in 427", "strategy suggested by pericles", "pericles"]),
    ("G5", "sicily-end", "The Sicilian Expedition and the end of the war, 421–404 BC", 1, "Alcibiades and Mantinea (418); Melos (416); the Sicilian Expedition (415–413); Decelea; Persian gold and the Ionian War; Arginusae; Aegospotami (405) and Athens' surrender (404).",
     ["sicilian", "sicily", "syracuse", "alcibiades", "melos", "melian", "mantinea", "decelea", "ionian war", "lysander", "aegospotami", "arginusae", "tissaphernes", "cyrus", "404", "surrender", "ultimate victory", "long war", "411"]),
    ("G6", "greek-sources", "Greek sources and historians", 1, "Herodotus and Thucydides – purpose, methods, reliability; Plutarch, Xenophon, Diodorus; inscriptions such as the tribute lists and decrees; drama and other material evidence.",
     ["herodotus", "thucydides", "plutarch", "xenophon", "inscription", "reliab", "source"]),
    ("R1", "augustus-power", "Augustus: power and the settlements, 31 BC–AD 14", 2, "Actium (31 BC); the First Settlement (27 BC) and the name Augustus; the Second Settlement (23 BC); tribunician power and imperium; the senate, the army and the people; the Res Gestae.",
     ["settlement", "actium", "princeps", "imperium", "tribunician", "res gestae", "senate", "augustus' power", "republic", "27 bc", "23 bc", "constitutional"]),
    ("R2", "augustus-family", "Augustus: family, succession, image and Rome", 2, "Marcellus, Agrippa, Gaius and Lucius, Tiberius; the moral legislation and Julia; building, religion and the image of the princeps; the provinces and frontiers; the disaster in Germany (AD 9).",
     ["succession", "agrippa", "marcellus", "gaius and lucius", "julia", "livia", "moral legislation", "image", "building", "propaganda", "varus", "family", "heir"]),
    ("R3", "tiberius", "Tiberius, AD 14–37", 2, "Accession and relations with the senate; Germanicus and Piso; Sejanus and his fall (AD 31); retirement to Capri; treason trials; Tiberius's reputation in Tacitus and Suetonius.",
     ["tiberius", "sejanus", "germanicus", "piso", "capri", "maiestas", "treason"]),
    ("R4", "gaius", "Gaius (Caligula), AD 37–41", 2, "Popular accession; illness and change; relations with the senate and the elite; extravagance, divine pretensions, the British and German expeditions; assassination by the praetorian guard.",
     ["gaius", "caligula"]),
    ("R5", "claudius", "Claudius, AD 41–54", 2, "Accession by the praetorians; the invasion of Britain (AD 43); freedmen (Narcissus, Pallas); Messalina and Agrippina; administration, public works and citizenship; death and Nero's succession.",
     ["claudius", "messalina", "narcissus", "pallas", "freedmen", "britain", "agrippina"]),
    ("R6", "nero", "Nero, AD 54–68", 2, "The 'quinquennium'; Seneca and Burrus; the murder of Agrippina; the Great Fire (AD 64) and the Christians; the Golden House; the Pisonian conspiracy; Boudica; revolts in 68 and Nero's fall.",
     ["nero", "seneca", "burrus", "fire", "pisonian", "boudica", "golden house", "domus aurea", "galba", "vindex"]),
    ("R7", "roman-themes", "Themes across the dynasty: Rome, the people, religion and the imperial family", 2, "Across 31 BC–AD 68: how emperors kept the plebs content (grain, games, building), religion and the imperial cult, the influence of imperial women, the senate and the praetorians, and how reigns began and ended.",
     ["people of rome", "ordinary people", "plebs", "religion", "imperial cult", "imperial women", "women", "city of rome", "emperors of this period", "julio-claudian emperors", "reigns"]),
    ("R8", "roman-sources", "Roman sources and historians", 2, "Tacitus, Suetonius, Cassius Dio, Velleius Paterculus, the Res Gestae; coins, inscriptions and buildings; bias, purpose and the senatorial tradition.",
     ["tacitus", "suetonius", "dio", "velleius", "coin", "reliab", "source"]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)

PAPERS = {
    1: {"code": "H007/01", "name": "Component 1", "long": "Greek period study", "marks": 60, "time": "1 hour 30 minutes", "minutes": 90, "weight": "50% of AS level",
        "sections": (1,), "layout": "Section A: Q1 explain (10) and Q2 passage (20). Section B: one essay from two (30)."},
    2: {"code": "H007/02", "name": "Component 2", "long": "Roman period study", "marks": 60, "time": "1 hour 30 minutes", "minutes": 90, "weight": "50% of AS level",
        "sections": (2,), "layout": "Section A: Q1 explain (10) and Q2 passage (20). Section B: one essay from two (30)."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
