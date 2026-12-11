"""More explain (10) and essay (30) questions for every topic, with extra for the thinnest topics."""
from bank.anc import X10, E30

J = "2 Judgement on the question, weighing the factors."
_Q = {
    "persian-wars": [("x", "Explain why the Athenians won the battle of Marathon.", ["Miltiades' tactics: strengthened wings, weak centre; hoplite charge (Herodotus 6.111–113).", "Persian cavalry absent?", J]),
                     ("e", "How important was Themistocles to the Greek victory over Persia?", ["Naval law and fleet (483); Salamis strategy (Herodotus 8.75).", "Spartan leadership; Plataea.", "3 Herodotus, Plutarch Themistocles."])],
    "delian-league": [("x", "Explain why the League treasury was moved to Athens in 454 BC.", ["Egyptian disaster; security; Athenian control.", J]),
                      ("e", "How far did Athenian control over the allies increase between 478 and 446 BC?", ["Naxos, Thasos; decrees; cleruchies.", "Peace of Callias?", "3 Thucydides 1.98–101; tribute lists."])],
    "athens-sparta": [("x", "Explain why Sparta dismissed the Athenians from Ithome (c.462 BC).", ["Fear of Athenian 'boldness' (Thucydides 1.102); Cimon's fall.", J]),
                      ("e", "How far was Corinth responsible for the outbreak of war in 431 BC?", ["Corcyra and Potidaea; speeches at Sparta (Thucydides 1.68–71).", "Spartan fear; Athenian actions.", "3 Thucydides."])],
    "archidamian-war": [("x", "Explain why the plague had such a serious effect on Athens.", ["Overcrowding; Pericles' death (429); morale (Thucydides 2.47–54).", J]),
                        ("e", "How important was Brasidas to Sparta in the Archidamian War?", ["Thrace, Amphipolis (424); Spartan aims.", "3 Thucydides 4.78–88, 5.6–11."])],
    "sicily-end": [("x", "Explain why the Sicilian Expedition failed.", ["Nicias's leadership; Alcibiades' recall; Gylippus.", J]),
                   ("e", "How important was Alcibiades in the Peloponnesian War after 421 BC?", ["Mantinea, Sicily, defection, return.", "3 Thucydides 6–8, Plutarch Alcibiades, Xenophon."])],
    "greek-sources": [("x", "Explain how useful inscriptions are for studying the Athenian empire.", ["Tribute lists, Coinage Decree; dating problems.", J]),
                      ("e", "How useful is Herodotus for understanding the Persian Wars?", ["Detail; oral sources; divine causation.", "3 Comparison with Aeschylus, Plutarch."]),
                      ("x", "Explain why Thucydides included speeches in his history.", ["1.22 method; dramatic and analytical purpose.", J])],
    "augustus-power": [("x", "Explain the significance of the First Settlement of 27 BC.", ["Provinces divided; title Augustus; Res Gestae 34.", J]),
                       ("e", "How far did Augustus rely on the army to keep power?", ["Legions; Praetorian Guard; veterans.", "Senate and people.", "3 Tacitus, Dio, Res Gestae."])],
    "augustus-family": [("x", "Explain why Agrippa was important to Augustus.", ["Actium; building; marriage to Julia.", J]),
                        ("e", "How successful was Augustus's moral legislation?", ["Lex Julia (18 BC); Lex Papia Poppaea (AD 9).", "Julia's exile.", "3 Res Gestae, Suetonius, Dio."])],
    "tiberius": [("x", "Explain why Sejanus became so powerful.", ["Prefect of the Guard; Capri; Drusus's death.", J]),
                 ("e", "How far did Tiberius continue Augustus's policies?", ["Frontier policy; senate.", "Differences.", "3 Tacitus, Suetonius."])],
    "gaius": [("x", "Explain why Gaius was popular at the start of his reign.", ["Germanicus's son; games; amnesty.", J]),
              ("e", "How far was Gaius's assassination caused by his treatment of the senate?", ["Humiliations; Praetorians.", "3 Suetonius, Dio, Josephus."]),
              ("x", "Explain why Gaius's relations with the Jews became tense.", ["Statue in the Temple; Philo's embassy.", J])],
    "claudius": [("x", "Explain why Claudius invaded Britain in AD 43.", ["Need for military prestige; Verica's appeal.", J]),
                 ("e", "How successful was Claudius as emperor?", ["Britain; Ostia; aqueducts.", "Messalina; executions.", "3 Tacitus, Suetonius, Lyon tablet."])],
    "nero": [("x", "Explain why the Great Fire of AD 64 damaged Nero's reputation.", ["Rumours; Domus Aurea; Christians blamed.", J]),
             ("e", "How far was Nero's reign a failure?", ["Early years; Seneca and Burrus.", "Later tyranny.", "3 Tacitus, Suetonius, Dio."])],
    "roman-themes": [("x", "Explain why the imperial cult was important to the Julio-Claudians.", ["Loyalty; provinces; deification.", J]),
                     ("e", "How important were the women of the imperial family in the Julio-Claudian period?", ["Livia, Agrippina the Younger.", "3 Tacitus, Suetonius."]),
                     ("x", "Explain how the emperors used building to win support.", ["Augustus's forum; Claudius's aqueducts.", J])],
    "roman-sources": [("x", "Explain how useful Suetonius is for understanding the Julio-Claudian emperors.", ["Biographical; gossip; access to archives.", J]),
                      ("e", "How reliable is the Res Gestae as a source for Augustus's reign?", ["Self-presentation; omissions.", "3 Comparison with Tacitus, Dio."]),
                      ("x", "Explain why Tacitus is hostile to the emperors.", ["Senatorial perspective; Domitian's reign.", J])],
}
QUESTIONS = []
for topic, qs in _Q.items():
    for k, q, pts in qs:
        QUESTIONS.append(X10(topic, q, pts) if k == "x" else E30(topic, q, pts))
