"""Fuller exam-focused notes for every H007 topic: what each question type rewards, debates and interpretations to argue with,
key terms, a model essay plan and where marks are lost.  Our own words throughout.  These extend notes_anc.py (build.py appends
sections, keys, mistakes and examples to the existing notes for each topic)."""
from gen.model import Note

TOP = ("Writing for Level 5", [
    "**10-mark explain (AO1 5, AO2 5):** two or three precise, explained reasons or factors, with dates, names and numbers, and a **judgement** on which mattered most.",
    "**20-mark source question (AO1 5, AO3 15):** most marks are for **using and evaluating the passage and other ancient sources** – who wrote it, when, why, for whom, and how that shapes what it says.",
    "**30-mark essay (AO1 10, AO2 10, AO3 10):** a sustained argument with a judgement in the introduction and conclusion; every paragraph uses an ancient source and comments on its reliability.",
    "Name the source precisely (Thucydides 1.23, Tacitus Annals 1.2, Res Gestae 34) – precise references show detailed knowledge.",
    "Weigh factors against each other: 'more important than', 'only possible because', 'in the short term… but in the long term'."])


def N(topic, debates, keys, mistakes, plan):
    q, steps = plan
    return Note(topic, [TOP, ("Debates and interpretations to argue with", debates)], keys=keys, mistakes=mistakes, examples=[(q, steps)])


NOTES = [
    N("persian-wars", [
        "Was the Greek victory due to Greek strengths (hoplite warfare, the Athenian navy, Themistocles) or Persian mistakes (Xerxes at Salamis, divided command)?",
        "Herodotus frames the war as freedom against despotism – a Greek, partly Athenian, perspective writing a generation later.",
        "Spartan contribution: Herodotus sometimes presents Sparta as slow (Marathon, delays before Plataea) – reflecting later Athenian–Spartan rivalry?",
        "Medism: many Greek states (Thebes, Thessaly, Argos neutral) did not resist – unity was limited."],
        [("Medism", "Siding with the Persians (the Medes)."), ("Hellenic League", "The alliance of Greek states against Persia in 481 BC, led by Sparta."),
         ("Hoplite", "Heavily armed Greek infantryman fighting in a phalanx.")],
        ["Relying on Herodotus's numbers for the Persian army (he gives over 1.7 million) without comment."],
        ("Plan: 'Greek victory was due to Athens.' How far do you agree? (30)", [
            "Introduction: Athens decisive at sea (Salamis) but Sparta led on land and the League – partly agree.",
            "Athens: Marathon (490), Themistocles' fleet from Laurium silver, Salamis (480) – Herodotus 7.144, 8.",
            "Sparta: command of the League, Thermopylae, Plataea (479) – Herodotus 9; Herodotus's Athenian sympathies.",
            "Persian errors: fighting in the straits, divided leadership after Salamis.",
            "Conclusion: Salamis made Plataea possible, so Athens' role was the turning point, but victory needed both."])),
    N("delian-league", [
        "From alliance to empire: when did the League become an Athenian empire – Naxos (c.470), the treasury move (454), or the Coinage Decree?",
        "Thucydides' 'pentekontaetia' (1.89–118) is brief and Athens-centred; inscriptions (tribute lists) fill gaps.",
        "Were allies oppressed or did many (especially democrats) benefit from Athenian protection and trade?",
        "The Old Oligarch gives a hostile, contemporary view of Athenian control."],
        [("Phoros", "Tribute paid by League members."), ("Cleruchy", "A settlement of Athenian citizens on allied land."),
         ("Athenian Tribute Lists", "Inscriptions recording one-sixtieth of tribute dedicated to Athena.")],
        ["Treating Thucydides' brief account as complete; ignoring inscriptions."],
        ("Plan: How far was the Delian League an Athenian empire by 446 BC? (30)", [
            "Introduction: largely yes – control through tribute, garrisons and decrees, though some allies still benefited.",
            "Force: Naxos, Thasos, Euboea (446); Thucydides 1.98–101.",
            "Money and symbols: treasury to Athens (454); tribute used for buildings (Plutarch Pericles 12).",
            "Counter: Eurymedon, protection from Persia, democratic allies' loyalty.",
            "Conclusion: by 446 the allies were subjects in practice."])),
    N("athens-sparta", [
        "Thucydides' 'truest cause' (1.23): Spartan fear of growing Athenian power – versus the immediate grievances (Corcyra, Potidaea, Megara).",
        "Was war inevitable after the Thirty Years Peace, or did Pericles choose it?",
        "Aristophanes (Acharnians) mocks the Megarian Decree as the cause – comedy, but evidence of popular opinion.",
        "Corinth's role in pushing Sparta to war (Thucydides 1.68–71)."],
        [("Thirty Years Peace", "446/5 BC treaty between Athens and Sparta."), ("Megarian Decree", "Athenian exclusion of Megara from imperial harbours and the agora."),
         ("Prophasis", "Thucydides' word for the true, underlying cause.")],
        ["Listing causes without deciding which mattered most."],
        ("Plan: How far was Spartan fear the main cause of the Peloponnesian War? (30)", [
            "Introduction: the most important long-term cause, but it needed Corinthian pressure and Athenian actions to trigger war.",
            "Fear: Athenian growth after 478; Thucydides 1.23, 1.88.",
            "Triggers: Corcyra (433), Potidaea (432), Megarian Decree.",
            "Pericles' refusal to compromise (Thucydides 1.140–144).",
            "Conclusion: fear made war likely; Athenian choices made it happen in 431."])),
    N("archidamian-war", [
        "Pericles' strategy (stay behind walls, use the fleet) – sound or disastrous after the plague?",
        "Cleon: Thucydides' hostility (he was exiled after Amphipolis) shapes the portrait.",
        "Pylos and Sphacteria (425): the capture of Spartiates shocked Greece.",
        "The Peace of Nicias (421): a stalemate rather than a victory."],
        [("Periclean strategy", "Avoiding land battle, relying on sea power and the empire."), ("Demagogue", "A popular leader, often used as an insult."),
         ("Spartiate", "A full Spartan citizen.")],
        ["Accepting Thucydides' view of Cleon without considering his bias."],
        ("Plan: How successful was Athens in the Archidamian War? (30)", [
            "Introduction: partly successful – survived and won Pylos, but lost Amphipolis and suffered the plague.",
            "Successes: Pylos, Mytilene recovered, empire held.",
            "Failures: plague (430), Delium (424), Brasidas in Thrace.",
            "Sources: Thucydides' view of Cleon; Aristophanes.",
            "Conclusion: a draw – the Peace of Nicias reflects both sides' exhaustion."])),
    N("sicily-end", [
        "Thucydides calls the Sicilian Expedition the greatest disaster – but Athens fought on for nine more years.",
        "Alcibiades: brilliant or destructive? His defection advised Sparta to fortify Decelea.",
        "Persian money for Sparta's fleet (Cyrus and Lysander) – the decisive factor?",
        "Xenophon's Hellenica is a less analytical source than Thucydides."],
        [("Decelea", "Fort in Attica occupied by Sparta from 413 BC."), ("The Four Hundred", "Oligarchic regime in Athens in 411 BC."),
         ("Aegospotami", "Final Athenian naval defeat, 405 BC.")],
        ["Ending the narrative at Sicily – the Ionian War is examined too."],
        ("Plan: How far was Persian support the reason Sparta won? (30)", [
            "Introduction: decisive, because it gave Sparta a fleet, but Athenian mistakes mattered too.",
            "Persian money: Tissaphernes, then Cyrus funding Lysander.",
            "Athenian errors: Sicily, Arginusae generals executed (406).",
            "Spartan leadership: Lysander at Notium and Aegospotami.",
            "Conclusion: without Persian gold Sparta could not have won at sea."])),
    N("greek-sources", [
        "Herodotus: wide-ranging, uses oral tradition, includes divine causation; 'father of history' and 'father of lies'.",
        "Thucydides: claims accuracy (1.22), but speeches are reconstructed; an Athenian general exiled in 424.",
        "Plutarch: writing 500 years later, moralising biographer; preserves lost sources.",
        "Inscriptions and Aristophanes add contemporary but partial evidence."],
        [("Historiography", "The writing of history and the study of how it is written."), ("Speeches in Thucydides", "Reconstructions of 'what was appropriate' (1.22)."),
         ("Oral tradition", "Stories passed down by word of mouth.")],
        ["Calling a source 'biased' without explaining how and why it matters."],
        ("Plan: How reliable is Thucydides as a source for the Peloponnesian War? (30)", [
            "Introduction: highly reliable in method, but limited by personal involvement and reconstructed speeches.",
            "Method: 1.22, eyewitnesses, contemporary.",
            "Limits: Cleon, Pericles' idealised funeral oration; exile.",
            "Comparison: Plutarch, Aristophanes, inscriptions.",
            "Conclusion: the best source, but must be cross-checked."])),
    N("augustus-power", [
        "Republic restored or monarchy disguised? Augustus's own Res Gestae claims restoration; Tacitus sees a façade.",
        "The settlements of 27 and 23 BC gave him legal powers (proconsular imperium, tribunicia potestas).",
        "Control of the army was the real base of power.",
        "Syme's 'Roman Revolution' view: a faction seizing power."],
        [("Princeps", "'First citizen' – Augustus's preferred title."), ("Auctoritas", "Personal prestige and influence."),
         ("Tribunicia potestas", "Powers of a tribune, held from 23 BC.")],
        ["Taking the Res Gestae at face value."],
        ("Plan: How far did Augustus restore the Republic? (30)", [
            "Introduction: in form, yes; in substance, no.",
            "Republican forms: senate, magistrates, elections.",
            "Real power: army, provinces, tribunicia potestas.",
            "Sources: Res Gestae 34 vs Tacitus Annals 1.2.",
            "Conclusion: a monarchy disguised as a restoration."])),
    N("augustus-family", [
        "Succession: repeated deaths (Marcellus, Gaius, Lucius) forced Augustus to adopt Tiberius.",
        "Livia's role: hostile rumours in Tacitus versus her public image.",
        "Moral legislation (18 BC, AD 9) and Julia's exile.",
        "Image and building: the Ara Pacis, Forum of Augustus, 'marble city'."],
        [("Lex Julia", "Augustus's laws on marriage and adultery."), ("Ara Pacis", "Altar of Augustan Peace, 9 BC."),
         ("Adoption", "Legal method of choosing an heir.")],
        ["Treating rumours of Livia poisoning heirs as fact."],
        ("Plan: How successful was Augustus in planning the succession? (30)", [
            "Introduction: ultimately successful – Tiberius succeeded peacefully – though plans repeatedly failed.",
            "Plans: Marcellus, Agrippa, Gaius and Lucius.",
            "Tiberius: adoption AD 4, powers shared.",
            "Sources: Tacitus 1.3, Suetonius.",
            "Conclusion: success through persistence rather than design."])),
    N("tiberius", [
        "Tacitus's portrait: a hypocrite who concealed vices until Sejanus fell – written with hindsight.",
        "Velleius Paterculus is a contemporary but flattering source.",
        "Sejanus's rise and fall (AD 31) – how far did Tiberius lose control?",
        "Administration: Tiberius was careful with finance and provinces."],
        [("Maiestas", "Treason against the emperor or Roman people."), ("Praetorian Guard", "Elite imperial guard."),
         ("Delatores", "Informers who brought prosecutions.")],
        ["Ignoring evidence of good administration."],
        ("Plan: How far was Tiberius a successful emperor? (30)", [
            "Introduction: competent administrator, but failed politically with senate and Sejanus.",
            "Success: finance, provinces.",
            "Failures: Capri, maiestas, Sejanus.",
            "Sources: Tacitus vs Velleius.",
            "Conclusion: successful as an administrator, unsuccessful as a leader."])),
    N("gaius", [
        "The hostile tradition (Suetonius, Seneca) presents him as mad; modern historians see a young autocrat testing limits.",
        "His illness in AD 37 – a turning point or a later invention?",
        "Relations with the senate broke down; he was assassinated by the Praetorians in AD 41.",
        "Sources are fragmentary: Tacitus's account is lost."],
        [("Autocrat", "A ruler with absolute power."), ("Damnatio memoriae", "Condemnation of memory."),
         ("Philo", "Jewish writer and eyewitness to Gaius's court.")],
        ["Accepting stories of madness without question."],
        ("Plan: 'Gaius was mad.' How far do you agree? (30)", [
            "Introduction: the evidence suggests autocracy more than insanity.",
            "Hostile stories: Suetonius.",
            "Rational explanations: power, inexperience.",
            "Sources: Philo, Seneca, Dio; Tacitus lost.",
            "Conclusion: the 'mad' image reflects senatorial hostility."])),
    N("claudius", [
        "Seen by sources as dominated by wives and freedmen – senatorial prejudice?",
        "Achievements: conquest of Britain (AD 43), harbour at Ostia, aqueducts.",
        "Relations with the senate: Lyon tablet speech on Gallic senators.",
        "Death and Agrippina's role."],
        [("Freedmen", "Former slaves, such as Narcissus and Pallas."), ("Lyon tablet", "Inscription of Claudius's speech."),
         ("Apocolocyntosis", "Seneca's satire on Claudius's deification.")],
        ["Ignoring Claudius's achievements."],
        ("Plan: How far was Claudius controlled by others? (30)", [
            "Introduction: influence existed, but he was an active ruler.",
            "Freedmen and wives.",
            "Achievements and initiatives.",
            "Sources: Tacitus, Suetonius, the Lyon tablet.",
            "Conclusion: sources exaggerate his weakness."])),
    N("nero", [
        "Good early years (Seneca and Burrus) versus later tyranny.",
        "The Great Fire (AD 64) and the Domus Aurea.",
        "Popularity with the people versus senatorial hostility.",
        "Revolts (Vindex, Galba) and suicide in AD 68."],
        [("Quinquennium Neronis", "Nero's supposed good first five years."), ("Domus Aurea", "Nero's Golden House."),
         ("Pisonian conspiracy", "AD 65 plot against Nero.")],
        ["Treating the sources' moral judgements as facts."],
        ("Plan: Why did Nero fall from power? (30)", [
            "Introduction: loss of senate and army support.",
            "Fire and building.",
            "Conspiracy and executions.",
            "Military revolts.",
            "Conclusion: losing the army was decisive."])),
    N("roman-themes", [
        "Changing relations between emperors and senate.",
        "Role of the people: grain, games, building.",
        "Imperial cult and religion.",
        "Women of the imperial family."],
        [("Imperial cult", "Worship of the emperor or his genius."), ("Panem et circenses", "Bread and circuses."),
         ("Dynasty", "A ruling family.")],
        ["Writing about one emperor in a dynasty-wide question."],
        ("Plan: How far did the emperors depend on the people? (30)", [
            "Introduction: increasingly important.",
            "Augustus: grain, games.",
            "Nero: popularity.",
            "Sources: Res Gestae, Suetonius, Tacitus.",
            "Conclusion: the people mattered, but the army mattered more."])),
    N("roman-sources", [
        "Tacitus: senatorial, writing under later emperors; hostile to the principate.",
        "Suetonius: biographer interested in personal detail and gossip.",
        "Dio: later Greek historian, useful for structure.",
        "Res Gestae: Augustus's own propaganda."],
        [("Annals", "Tacitus's history of the Julio-Claudians."), ("Res Gestae", "Augustus's account of his achievements."),
         ("Propaganda", "Material designed to persuade.")],
        ["Saying 'biased' without explaining how."],
        ("Plan: How reliable is Tacitus for the Julio-Claudians? (30)", [
            "Introduction: detailed but hostile.",
            "Strengths: senatorial records.",
            "Weaknesses: innuendo.",
            "Comparison: Suetonius, Dio.",
            "Conclusion: reliable on events, less on motives."])),
]
MCQS = []
