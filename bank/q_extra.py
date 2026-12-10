"""Further explain (10) and essay (30) questions for every topic, so each mock can draw fresh questions."""
from bank.anc import X10, E30

J = "2 Judgement on the question, weighing the factors."
_E = {
    "persian-wars": [("x", "Explain why the Ionian Revolt led to Persian attacks on mainland Greece.", ["Athenian and Eretrian help; the burning of Sardis (Herodotus 5.97–102).", J]),
                     ("x", "Explain how far the stand at Thermopylae helped the Greek cause.", ["Delay and morale; Artemisium in parallel.", J]),
                     ("e", "How far was Spartan leadership the key to Greek success against Persia?", ["Hellenic League command, Thermopylae, Plataea.", "Athens' fleet and Themistocles.", "3 Herodotus, Plutarch."]),
                     ("e", "'Greek victory was due to the mistakes of Xerxes.' How far do you agree?", ["Salamis, divided commands, logistics.", "Greek strengths.", "3 Herodotus 8.68 (Artemisia's advice)."])],
    "delian-league": [("x", "Explain why Naxos revolted from the Delian League.", ["Tribute, Athenian dominance (Thucydides 1.98).", J]),
                      ("x", "Explain the importance of the battle of the Eurymedon.", ["Persian fleet and army defeated (c.466); League purpose achieved?", J]),
                      ("e", "How far did the allies benefit from membership of the Delian League?", ["Security, trade, democracy.", "Tribute, loss of autonomy.", "3 Thucydides, inscriptions, Old Oligarch."]),
                      ("e", "'Athens used the Delian League purely for its own ends.' How far do you agree?", ["Treasury, buildings, cleruchies.", "Continued anti-Persian activity.", "3 Plutarch Pericles 12."])],
    "athens-sparta": [("x", "Explain how far the Megarian Decree caused the Peloponnesian War.", ["Exclusion from harbours; Aristophanes' joke; Pericles' refusal.", J]),
                      ("x", "Explain why the First Peloponnesian War ended.", ["Athenian losses (Egypt, Coronea); Five Years Truce; Thirty Years Peace.", J]),
                      ("e", "How far was Pericles responsible for the outbreak of war in 431 BC?", ["Refusal to revoke the Decree; strategy.", "Sparta's fear; Corinth.", "3 Thucydides 1.140–144, Plutarch."]),
                      ("e", "How effective was the Thirty Years Peace in keeping peace between Athens and Sparta?", ["Samos 440; Corinth's vote.", "Breakdown 433–431.", "3 Thucydides 1.40, 1.115."])],
    "archidamian-war": [("x", "Explain why the Mytilenean revolt of 428 BC worried Athens.", ["Fleet, timing, Spartan aid.", J]),
                        ("x", "Explain how successful Spartan invasions of Attica were.", ["Annual raids; crops; Athens supplied by sea.", J]),
                        ("e", "How far was Cleon a successful leader of Athens?", ["Pylos; Amphipolis death.", "3 Thucydides, Aristophanes' Knights."]),
                        ("e", "'Sparta was the more successful side in the Archidamian War.' How far do you agree?", ["Raids, Brasidas, Plataea (427).", "Pylos, prisoners.", "3 Thucydides."])],
    "sicily-end": [("x", "Explain why the Spartan occupation of Decelea (413 BC) was damaging to Athens.", ["Year-round occupation; slaves fled; silver mines.", J]),
                   ("x", "Explain why the oligarchic coup of 411 BC happened in Athens.", ["Sicily disaster, Alcibiades' promises of Persian aid.", J]),
                   ("e", "How far was Lysander responsible for the Spartan victory?", ["Cyrus, Notium, Aegospotami.", "3 Xenophon, Plutarch Lysander."]),
                   ("e", "'The Sicilian Expedition was the turning point of the Peloponnesian War.' How far do you agree?", ["Losses of men and ships.", "Athens fought on until 404.", "3 Thucydides 7.87; Xenophon."])],
    "greek-sources": [("x", "Explain how far Plutarch is useful for the Athenian empire.", ["Later biographer; preserves earlier material.", J]),
                      ("x", "Explain the usefulness of Aristophanes' comedies for Athenian attitudes to war.", ["Acharnians, Peace, Lysistrata; comic exaggeration.", J]),
                      ("e", "How useful are the ancient sources for understanding Persian perspectives on the wars with Greece?", ["Greek-centred sources; Persian inscriptions (Behistun).", "3 Herodotus, Aeschylus."])],
    "augustus-power": [("x", "Explain why the conspiracy of 23 BC was significant for Augustus.", ["Caepio and Murena; Second Settlement.", J]),
                       ("x", "Explain how far Augustus's control of the provinces strengthened his position.", ["Imperial provinces with legions; governors as legates.", J]),
                       ("e", "How far was the principate a monarchy in disguise?", ["Powers, auctoritas, dynastic plans.", "Republican forms.", "3 Tacitus, Res Gestae, Dio."]),
                       ("e", "How important was the support of the plebs to Augustus?", ["Grain, games, building, tribunician power.", "3 Res Gestae 15–23."])],
    "augustus-family": [("x", "Explain why Julia was exiled in 2 BC.", ["Scandal; moral legislation; politics.", J]),
                        ("x", "Explain the significance of the loss of Varus's legions in AD 9.", ["Teutoburg; end of German expansion.", J]),
                        ("e", "How far was Livia influential in Augustus's reign?", ["Tiberius's mother; rumours (Tacitus 1.3).", "3 Sources."]),
                        ("e", "How successful was Augustus's foreign and frontier policy?", ["Parthian standards (20 BC), Spain, Danube.", "Varus.", "3 Res Gestae 26–33."])],
    "tiberius": [("x", "Explain why Tiberius retired to Capri in AD 26.", ["Sejanus, Livia, dislike of Rome.", J]),
                 ("x", "Explain how serious the maiestas trials were under Tiberius.", ["Informers; Cremutius Cordus.", J]),
                 ("e", "How far did Tiberius try to work with the senate?", ["Early deference; consultation.", "Treason trials.", "3 Tacitus 1–4, Suetonius."]),
                 ("e", "'Tacitus's portrait of Tiberius is unfair.' How far do you agree?", ["Hindsight; innuendo.", "3 Velleius, Dio, inscriptions."])],
    "gaius": [("x", "Explain how far Gaius's illness in AD 37 changed his rule.", ["Philo's account; changes after.", J]),
              ("x", "Explain why Gaius's relations with the senate broke down.", ["Treason trials revived; humiliations.", J]),
              ("e", "How far did Gaius rule as a monarch?", ["Divine claims, Hellenistic style.", "3 Suetonius, Dio, Philo."])],
    "claudius": [("x", "Explain the significance of Agrippina's marriage to Claudius.", ["Nero's adoption; Britannicus sidelined.", J]),
                 ("x", "Explain how successful Claudius's public works were.", ["Aqueducts, Ostia harbour, Fucine Lake.", J]),
                 ("e", "How far did Claudius change the government of the empire?", ["Bureaux, citizenship, Gauls in senate (Lyon tablet).", "3 Tacitus 11.23–25."])],
    "nero": [("x", "Explain why Nero had Agrippina murdered in AD 59.", ["Power struggle; Poppaea.", J]),
             ("x", "Explain the significance of the Pisonian conspiracy of AD 65.", ["Seneca and Lucan's deaths; repression.", J]),
             ("e", "How far did Nero's interest in the arts damage his reputation?", ["Performances, Greece tour.", "3 Tacitus, Suetonius."]),
             ("e", "How successful was Nero's handling of the provinces?", ["Boudica, Armenia, Judaea.", "3 Tacitus 14, Josephus."])],
    "roman-sources": [("x", "Explain the usefulness of Suetonius for the Julio-Claudian emperors.", ["Access to archives; anecdotal.", J]),
                      ("x", "Explain how useful Velleius Paterculus is for the reign of Tiberius.", ["Eyewitness; flattery.", J]),
                      ("e", "How far does material evidence change our view of the Julio-Claudians?", ["Coins, Ara Pacis, inscriptions.", "3 Comparison with literary sources."])],
}
QUESTIONS = []
for slug, items in _E.items():
    for k, q, pts in items:
        QUESTIONS.append(X10(slug, q, pts) if k == "x" else E30(slug, q, pts))

_TH = [
    ("x", "Explain the methods the Julio-Claudian emperors used to keep the people of Rome content.", ["Grain distributions, games, congiaria, building and water supply.", J]),
    ("x", "Explain how far the imperial cult strengthened the emperors' position.", ["Divus Julius, Augustus's genius, provincial cult (Pergamum); restraint in Rome.", J]),
    ("e", "How far did the Julio-Claudian emperors depend on the support of the praetorian guard?", ["Sejanus; Gaius's murder; Claudius's accession; Nero's fall.", "3 Tacitus, Suetonius, Dio."]),
    ("e", "'The imperial women were the real power behind the Julio-Claudian emperors.' How far do you agree?", ["Livia, Agrippina the Elder and Younger, Messalina.", "3 Tacitus's hostile portraits; coins of Agrippina."]),
    ("e", "How far did the senate's power decline between 31 BC and AD 68?", ["Augustus's settlements; treason trials; Claudius and Nero.", "3 Tacitus, Dio, Velleius."]),
    ("e", "To what extent was military success essential to the credibility of the Julio-Claudian emperors?", ["Actium, Germany, Britain, Armenia.", "3 Res Gestae, coins, Tacitus."]),
]
for k, q, pts in _TH:
    QUESTIONS.append(X10("roman-themes", q, pts) if k == "x" else E30("roman-themes", q, pts))
