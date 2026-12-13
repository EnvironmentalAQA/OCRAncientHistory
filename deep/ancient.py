"""A* deep dives for OCR A-level Ancient History (H407): battle and power animations, source tables
and model answers that evaluate ancient evidence."""
import random
from _svg import *

random.seed(4)


def _ships(xs, ys, col, n, jitter=0, angle=0):
    out = []
    for i in range(n):
        x = xs[0] + (xs[1] - xs[0]) * (i % max(1, n // 2)) / max(1, n // 2 - 1)
        y = ys[0] if i < n // 2 else ys[1]
        x += random.uniform(-jitter, jitter)
        y += random.uniform(-jitter, jitter)
        a = angle + random.uniform(-jitter * 2, jitter * 2)
        out.append(f'<rect x="{x - 8:.0f}" y="{y - 3:.0f}" width="16" height="6" rx="3" fill="{C[col]}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')
    return "".join(out)


SEA = "#3b82f61a"
SALAMIS = svg(840, 390,
    f'<rect x="0" y="0" width="840" height="390" fill="{SEA}"/>',
    path("M0,0 L840,0 L840,70 C720,90 640,60 540,85 C440,110 330,70 230,90 C150,105 80,80 0,95 Z", "#a0522d", 1.5, fill="#a0522d33"),
    text(330, 40, "ATTICA (mainland)", 13, weight="700", fill=C["brown"]),
    path("M0,390 L0,240 C80,215 170,250 260,232 C350,215 420,250 480,240 C520,270 520,330 560,390 Z", "#a0522d", 1.5, fill="#a0522d33"),
    text(200, 330, "SALAMIS (island)", 13, weight="700", fill=C["brown"]),
    path("M585,200 c18,-10 40,-4 40,10 c0,14 -26,18 -40,10 z", "#a0522d", 1.5, fill="#a0522d33"),
    text(605, 240, "Psyttaleia", 11, cls="mu"),
    text(120, 150, "the straits", 12, cls="mu"),
    g(_ships((200, 440), (196, 206), "blue", 24, 2, 0), text(320, 176, "Greek fleet (Herodotus: 378 ships)", 12, weight="700", fill=C["blue"]), only="1 2 3"),
    g(_ships((680, 800), (150, 230), "red", 30, 6, 0), text(740, 275, "Persian fleet|(far larger)", 12, weight="700", fill=C["red"]), only="1"),
    g(_ships((640, 800), (110, 270), "red", 30, 6, 0), line(700, 300, 560, 360, "red", 2, dash="5 4"), text(700, 330, "squadron sent round Salamis|to block the western channel", 11, "start", weight="700", fill=C["red"]), only="2"),
    g(_ships((430, 620), (115, 160), "red", 34, 15, 180), only="3"),
    g(text(330, 70, "★ Xerxes watches from Mt Aegaleos", 11, weight="700", fill=C["purple"]), s=3),
    g(_ships((240, 470), (175, 195), "blue", 24, 3, 0), _ships((470, 640), (115, 150), "red", 26, 14, 200),
      *[line(260 + i * 60, 172, 280 + i * 60, 150, "blue", 2) for i in range(4)], only="4 5"),
    g(_ships((640, 700), (255, 270), "teal", 6, 2, 0), line(670, 245, 650, 190, "teal", 2.5),
      text(720, 300, "Aeginetans ambush|ships escaping", 11, "start", weight="700", fill=C["teal"]),
      circle(605, 210, 5, "orange", fo=1), text(650, 175, "Aristides' hoplites|land on Psyttaleia", 11, "start", weight="700", fill=C["orange"]), s=5),
)
SALAMIS_CAPS = [
    "<b>September 480 BC</b>. After Thermopylae and the evacuation of Athens, the Greek fleet waits in the narrow straits between Salamis and the mainland. Themistocles argues to fight here rather than retreat to the Isthmus.",
    "<b>The trick</b>: Themistocles sends his slave Sicinnus to tell Xerxes the Greeks are about to flee (Herodotus 8.75). The Persians row all night to block the exits, exhausting their crews.",
    "<b>Dawn</b>: the Persians advance into the narrows, where their numbers cannot be used. Xerxes watches from the shore, so captains crowd forward to be seen. Formation breaks down.",
    "<b>The Greek attack</b>: heavier Greek triremes ram the leading ships; damaged ships fall back into those behind. Aeschylus, who fought there, describes the sea hidden by wrecks and bodies (<i>Persians</i>, 472 BC).",
    "<b>The rout</b>: the Aeginetans ambush ships escaping south; Aristides lands hoplites on Psyttaleia and kills the Persian garrison. Xerxes withdraws to Asia, leaving Mardonius to be beaten at Plataea in 479.",
]


# ---------- Delian League: from alliance to empire ----------
_DL = [
    ("478/7", "League founded:|ships or money", "blue"),
    ("c.470", "Naxos revolts:|‘enslaved’", "orange"),
    ("465–3", "Thasos revolts:|walls, fleet lost", "orange"),
    ("454", "Treasury moved|Delos → Athens", "red"),
    ("c.449", "Peace of Callias?|War with Persia ends", "purple"),
    ("446", "Euboea revolts;|Chalcis decree", "red"),
]


def _dl(i, d, lab, col):
    x = 75 + i * 138
    return g(box(x, 130, 126, 64, lab, col, 11.5), text(x, 82, d, 13, weight="700", fill=C[col]),
             line(x + 64, 130, x + 74, 130, "ink", 2) if i < 5 else "", s=i + 1)


DELIAN = svg(840, 270,
    text(420, 30, "Alliance → empire (Thucydides 1.96–117)", 15, weight="700"),
    *[_dl(i, *d) for i, d in enumerate(_DL)],
    g(f'<rect x="20" y="200" width="800" height="18" rx="9" fill="url(#dlg)"/>',
      '<defs><linearGradient id="dlg"><stop offset="0" stop-color="#3b82f6"/><stop offset="1" stop-color="#e03131"/></linearGradient></defs>',
      text(20, 240, "voluntary alliance against Persia", 12, "start", weight="700", fill=C["blue"]),
      text(820, 240, "Athenian empire (arche)", 12, "end", weight="700", fill=C["red"]), s=6),
)
DELIAN_CAPS = [
    "<b>478/7</b>: after Pausanias' arrogance, the Ionians ask Athens to lead. Allies give <b>ships or money (phoros)</b>, assessed by Aristides at 460 talents; the treasury is on Delos.",
    "<b>c.470, Naxos</b>: the first ally to try to leave is besieged and, in Thucydides' words, the first allied city <b>‘enslaved’ contrary to established custom</b> (1.98). Leaving is no longer an option.",
    "<b>465–463, Thasos</b>: a dispute over mines and trading posts; after a two-year siege Thasos loses its walls and fleet and pays tribute. Thucydides notes most allies chose to pay money rather than serve, so Athens' navy grew while theirs shrank (1.99).",
    "<b>454</b>: the treasury is moved to Athens. From now the tribute lists record a sixtieth given to Athena, the key <b>epigraphic evidence</b>. League money later helps fund the Periclean building programme (Plutarch, <i>Pericles</i> 12).",
    "<b>c.449</b>: fighting with Persia stops (the Peace of Callias, whose existence is debated). If the war is over, what justifies the League? Athens keeps collecting tribute.",
    "<b>446</b>: Euboea revolts and is crushed; the Chalcis decree makes Chalcidians swear loyalty ‘to the Athenian people’. Judgement: the shift was gradual, driven by allies' choices as well as Athenian force.",
]


# ---------- Augustus: accumulating powers ----------
_AUG = [
    ("31–23 BC", "Consul every year", "blue"),
    ("27 BC", "First Settlement: ‘republic restored’;|name Augustus; provinces with most legions", "green"),
    ("23 BC", "Second Settlement: gives up consulship;|tribunician power; imperium maius", "purple"),
    ("19 BC", "Consular powers (Dio)", "teal"),
    ("12 BC", "Pontifex maximus", "orange"),
    ("2 BC", "Pater patriae", "red"),
]


def _ag(i, d, lab, col):
    y = 330 - i * 48
    return g(box(470, y, 520, 40, lab, col, 12), text(190, y, d, 13, "end", weight="700", fill=C[col]), s=i + 1)


AUGUSTUS = svg(840, 380,
    text(470, 30, "Building one-man rule inside republican forms", 15, weight="700"),
    *[_ag(i, *a) for i, a in enumerate(_AUG)],
    line(770, 350, 770, 80, "grey", 2),
    text(790, 215, "auctoritas grows", 12, cls="mu", transform="rotate(-90 790 215)"),
)
AUGUSTUS_CAPS = [
    "After Actium (31 BC) Octavian holds the consulship every year. Powerful, but a very visible break with republican custom.",
    "<b>27 BC</b>: he ‘hands back’ the state to the Senate and people, and in return receives the name <b>Augustus</b> and a ten-year command of Spain, Gaul, Syria and Egypt, where most legions were. Control of the army is preserved.",
    "<b>23 BC</b>: after a serious illness and political tension, he resigns the consulship but gains <b>tribunician power</b> (veto, legislation, sacrosanctity) and imperium maius over provincial governors. Power is now less visible and more secure.",
    "<b>19 BC</b>: Cassius Dio says he received consular powers for life; modern historians debate the details, a good example of how source problems affect the narrative.",
    "<b>12 BC</b>: on Lepidus' death he becomes pontifex maximus, head of state religion. Religious and moral authority reinforce political power.",
    "<b>2 BC</b>: hailed <b>pater patriae</b>. The Res Gestae ends with this honour, presenting his position as freely given by a grateful people, a claim Tacitus treats with irony (<i>Annals</i> 1.2).",
]


DEEP = [
    dict(topic="persian-wars", title="Salamis, step by step",
         intro="Questions on why the Greeks won need <b>precise narrative</b> backed by named sources. Follow the battle in the straits, then use the table to weigh the reasons.",
         blocks=[
             ("anim", "The battle of Salamis, 480 BC", SALAMIS, SALAMIS_CAPS),
             ("table", ["Reason for Greek victory", "Evidence", "Source issue"], [
                 ["Themistocles' strategy and naval law (483)", "200 triremes built from Laurium silver; the Sicinnus message", "Herodotus admires Themistocles' cunning but also reports his greed: Athenian oral tradition is mixed."],
                 ["Geography of the straits", "Persian numbers neutralised in the narrows", "Herodotus' topography is vague; modern reconstructions differ on positions."],
                 ["Persian errors", "Night at sea; crowding to impress Xerxes", "Aeschylus' <i>Persians</i> is an eyewitness but a tragedy written for an Athenian audience."],
                 ["Greek unity (the Hellenic League)", "Spartan command, Athenian ships; Corinthian and Aeginetan contingents", "Herodotus records quarrels between states (e.g. Corinth), showing unity was fragile."],
             ]),
             ("model", "Explain why the Greeks won the battle of Salamis.", 10, [
                 "Identifies a range of reasons (strategy, geography, Persian errors, ship design) and explains each.",
                 "Uses precise detail: the Sicinnus message, the narrows, Xerxes watching from Aegaleos, Psyttaleia.",
                 "Names and assesses sources: Herodotus Book 8 (writing a generation later, from oral sources); Aeschylus' <i>Persians</i> (eyewitness, but drama).",
                 "Links factors: the geography only mattered because Themistocles' strategy forced battle there.",
                 "Reaches a brief judgement about the most important reason.",
             ], "Explain questions reward analysis supported by source-based evidence, not a story of the battle."),
         ]),
    dict(topic="delian-league", title="How an alliance became an empire",
         intro="Step through the turning points, each tied to the ancient evidence an A* answer should name.",
         blocks=[
             ("anim", "From League to arche", DELIAN, DELIAN_CAPS),
             ("table", ["Evidence", "Type", "Strength", "Limitation"], [
                 ["Thucydides 1.89–118 (Pentecontaetia)", "Literary, contemporary", "Analytical, explains causes (allies' choices)", "Brief, chronology uncertain; written with hindsight of the Peloponnesian War"],
                 ["Athenian tribute lists (from 454)", "Epigraphic", "Contemporary, quantitative", "Fragmentary; record the sixtieth to Athena, not total tribute"],
                 ["Decrees (Chalcis, Erythrae, coinage)", "Epigraphic", "Show Athenian control in action", "Dating debated (the ‘three-bar sigma’ problem)"],
                 ["Plutarch, <i>Cimon</i>, <i>Pericles</i>", "Biography, c.AD 100", "Preserves lost sources and anecdotes", "Moralising; written 550 years later"],
             ]),
             ("tip", "For the 20-mark passage question, combine the passage with <b>other sources</b>: e.g. Thucydides on Naxos with the Chalcis decree, then evaluate how each was produced."),
         ]),
    dict(topic="augustus-power", title="Augustus: how the powers stacked up",
         intro="The key debate: <b>republic restored or monarchy disguised?</b> Build the powers up one at a time, then test the sources' claims.",
         blocks=[
             ("anim", "The settlements and Augustus' powers", AUGUSTUS, AUGUSTUS_CAPS),
             ("essay", "‘Augustus restored the Republic.’ How far do you agree? (Two paragraphs)", [
                 ("Augustus himself presents his position as a restoration: in the Res Gestae he claims that after 27 BC he excelled all in <i>auctoritas</i> but had no more official power than his colleagues in each magistracy (RG 34). As an inscription composed by Augustus for public display, this is evidence of the image he wished to project rather than of political reality.", "Uses a precise reference and evaluates provenance and purpose."),
                 ("Tacitus offers the opposite view: Augustus ‘seduced the army with bonuses, the people with cheap corn, and everyone with the sweetness of peace’ (<i>Annals</i> 1.2). Writing under Trajan, a senator with a deep suspicion of autocracy, Tacitus is hostile, yet his point that the army and provinces were in Augustus' hands is confirmed by the 27 BC settlement itself.", "Balances a hostile source, explains its bias, then tests it with the constitutional facts."),
             ], "A top answer reaches a judgement such as ‘the forms of the Republic were restored, but not its substance’, and shows how each source supports or undermines that."),
         ]),
    dict(topic="greek-sources", title="Herodotus vs Thucydides: using the sources",
         intro="Every Ancient History answer is rewarded for <b>evaluating</b> sources, not just naming them.",
         blocks=[
             ("table", ["", "Herodotus", "Thucydides"], [
                 ["Dates", "c.484–425 BC", "c.460–400 BC"],
                 ["Subject", "Persian Wars and their background", "Peloponnesian War (narrative breaks off in 411)"],
                 ["Method", "Oral tradition, autopsy; reports versions he doubts (7.152)", "Seeks accuracy; tests reports; speeches give ‘what was required’ (1.22)"],
                 ["Causation", "Human and divine (dreams, omens, nemesis)", "Human and political (fear of Athenian power, 1.23)"],
                 ["Bias", "Pro-Athenian in places; reliant on informants' traditions", "Admires Pericles; exiled after Amphipolis (424), which gave him access to both sides"],
             ]),
             ("flow", ["Who wrote it, when, and how did they know?", "Why was it written, and for which audience?", "Genre: history, drama, biography, inscription?", "Corroboration: does other evidence agree?", "So: how useful is it for this question?"]),
             ("pitfalls", ["‘Herodotus is biased’ with no explanation of how or why.", "Treating Plutarch as contemporary.", "Ignoring inscriptions and archaeology, which examiners value as independent evidence."]),
         ]),
    dict(topic="roman-sources", title="The Julio-Claudian sources at a glance",
         intro="Learn one strength and one limitation for each writer; examiners expect you to say <b>why</b> a writer takes the view he does.",
         blocks=[
             ("table", ["Source", "Date", "Perspective", "Use it for"], [
                 ["Res Gestae (Augustus)", "AD 14", "Self-presentation by the emperor", "Augustus' official image, honours, building and games"],
                 ["Velleius Paterculus", "c.AD 30", "Served under Tiberius; flattering", "A contemporary, favourable view of Tiberius"],
                 ["Tacitus, <i>Annals</i>", "c.AD 115–120", "Senatorial, hostile to autocracy; claims to write ‘sine ira et studio’", "Analysis of power, Senate–emperor relations, Tiberius and Nero"],
                 ["Suetonius, <i>Lives of the Caesars</i>", "c.AD 121", "Equestrian biographer with access to imperial archives; anecdotal", "Personal detail, organised by theme rather than chronology"],
                 ["Cassius Dio, <i>Roman History</i>", "Early 3rd century AD", "Greek senator writing under the Severans", "Continuous narrative; fills gaps in Tacitus"],
                 ["Seneca, <i>Apocolocyntosis</i>", "AD 54", "Satire written after Claudius' death", "Hostile court view of Claudius"],
                 ["Coins and inscriptions", "Contemporary", "Official messages", "Imperial propaganda: titles, family, victories"],
             ]),
             ("tip", "A strong evaluation sentence: “Tacitus, a senator who had lived under Domitian, saw the principate as a disguise for tyranny, so his account of Tiberius' ‘dissimulation’ may say as much about his own experience as about Tiberius.”"),
         ]),
]
