"""Revision notes and quick checks for the H007 period studies (quick checks built from the key dates)."""
from bank.notekit import Kit

T = Kit()
NOTES, MCQS = T.NOTES, T.MCQS
EX = ["Section A: Q1 explain (10 marks) and Q2 a passage with 'other sources you have studied' (20 marks).", "Section B: one essay from two (30 marks).",
      "Name ancient sources precisely and evaluate them – who wrote, when, why, and how they knew."]
MI = ["Using sources as decoration rather than evidence.", "Narrating events instead of answering 'how far'.", "Forgetting to evaluate the passage in Q2 against other sources."]


def U(slug, overview, dates, themes, sources):
    T(slug, overview, dates, [("Key themes", themes), ("Sources to use", sources)], EX, MI)


U("persian-wars", "From Darius's first expedition to the victories of 479 BC: how a coalition of Greek states defeated the Persian empire.",
  [("499–494 BC", "Ionian Revolt"), ("490 BC", "battle of Marathon"), ("483 BC", "Themistocles' naval law using the Laurium silver"), ("480 BC", "Thermopylae and Artemisium"),
   ("480 BC", "battle of Salamis"), ("479 BC", "battles of Plataea and Mycale")],
  ["Persian aims and methods.", "Greek unity and medism; the Hellenic League.", "Leadership: Miltiades, Themistocles, Leonidas, Pausanias.", "Reasons for Greek victory."],
  ["Herodotus (books 6–9).", "Aeschylus, Persians (472 BC).", "Plutarch, Themistocles and Aristides.", "The Serpent Column at Delphi."])
U("delian-league", "The Delian League from its foundation to the Thirty Years Peace: from anti-Persian alliance to Athenian empire.",
  [("478/7 BC", "foundation of the Delian League"), ("c.470 BC", "revolt of Naxos"), ("c.466 BC", "battle of the Eurymedon"), ("465–463 BC", "revolt and siege of Thasos"),
   ("454 BC", "treasury moved from Delos to Athens"), ("c.449 BC", "Peace of Callias (disputed)"), ("446 BC", "revolt of Euboea")],
  ["Aims and organisation; tribute.", "Revolts and their suppression.", "Benefits and burdens for allies.", "Cimon and Pericles."],
  ["Thucydides 1.89–118 (the Pentecontaetia).", "Plutarch, Cimon and Pericles.", "Athenian tribute lists; decrees (Chalcis, Erythrae, coinage)."])
U("athens-sparta", "Athens and Sparta from alliance to war: the First Peloponnesian War, the Thirty Years Peace and the causes of the war of 431.",
  [("462 BC", "Athenians dismissed from Ithome"), ("461 BC", "ostracism of Cimon"), ("457 BC", "battle of Tanagra"), ("446/5 BC", "Thirty Years Peace"),
   ("440 BC", "revolt of Samos"), ("433 BC", "Athenian alliance with Corcyra; battle of Sybota"), ("432 BC", "revolt of Potidaea; Spartan assembly votes for war"),
   ("431 BC", "Theban attack on Plataea; Archidamus invades Attica")],
  ["Rivalry and cooperation.", "The role of allies: Corinth, Megara, Argos.", "Causes of the Peloponnesian War: truest cause and grievances."],
  ["Thucydides book 1 (speeches at Sparta and Athens).", "Plutarch, Pericles.", "Aristophanes, Acharnians (on the Megarian Decree)."])
U("archidamian-war", "The first ten years of the Peloponnesian War, to the Peace of Nicias.",
  [("431 BC", "first Spartan invasion of Attica"), ("430 BC", "outbreak of the plague in Athens"), ("429 BC", "death of Pericles"), ("428–427 BC", "revolt of Mytilene"),
   ("425 BC", "Pylos and Sphacteria"), ("424 BC", "Brasidas takes Amphipolis; Athenian defeat at Delium"), ("422 BC", "deaths of Cleon and Brasidas at Amphipolis"), ("421 BC", "Peace of Nicias")],
  ["Strategy: Periclean defence versus Spartan invasion.", "Control of the empire.", "Leaders: Pericles, Cleon, Brasidas, Nicias.", "Why peace in 421."],
  ["Thucydides books 2–5.", "Aristophanes (Knights, Peace).", "Plutarch, Nicias."])
U("sicily-end", "From the Peace of Nicias to the surrender of Athens: Mantinea, Melos, Sicily, Persian intervention and Aegospotami.",
  [("418 BC", "battle of Mantinea"), ("416 BC", "Athenian siege of Melos"), ("415 BC", "Sicilian Expedition sails"), ("413 BC", "Athenian defeat in Sicily; Spartans fortify Decelea"),
   ("411 BC", "oligarchic coup of the Four Hundred"), ("406 BC", "battle of Arginusae"), ("405 BC", "battle of Aegospotami"), ("404 BC", "surrender of Athens")],
  ["Athenian imperialism after 421.", "Causes of the Sicilian disaster.", "Persian gold and Spartan sea power.", "Why Athens lost."],
  ["Thucydides books 5–8.", "Xenophon, Hellenica 1–2.", "Plutarch, Alcibiades and Lysander."])
U("greek-sources", "The writers and evidence for the period: how to use and evaluate them.",
  [("c.484 BC", "birth of Herodotus"), ("472 BC", "Aeschylus' Persians performed"), ("c.430 BC", "Herodotus' Histories in circulation"), ("424 BC", "Thucydides exiled after Amphipolis"),
   ("411 BC", "Thucydides' narrative breaks off"), ("c.AD 100", "Plutarch writes his Parallel Lives")],
  ["Herodotus: inquiry, oral sources, divine causation.", "Thucydides: method, speeches, Periclean sympathy.", "Plutarch: moral biography.", "Inscriptions and archaeology."],
  ["Thucydides 1.20–22 (method).", "Herodotus 7.152 (reporting what is said).", "Tribute lists."])
U("augustus-power", "How Octavian became Augustus and built a lasting system of one-man rule within republican forms.",
  [("31 BC", "battle of Actium"), ("27 BC", "First Settlement; name Augustus"), ("23 BC", "Second Settlement; tribunician power"), ("19 BC", "consular powers granted (Dio)"),
   ("12 BC", "Augustus becomes pontifex maximus"), ("2 BC", "title pater patriae"), ("AD 14", "death of Augustus")],
  ["Constitutional powers and auctoritas.", "Senate, equites, army and people.", "Republic restored or monarchy disguised?"],
  ["Res Gestae.", "Tacitus, Annals 1.1–10.", "Suetonius, Augustus.", "Cassius Dio 51–56; coins."])
U("augustus-family", "Augustus's family, the succession, moral legislation, building and image.",
  [("23 BC", "death of Marcellus"), ("18 BC", "Julian laws on marriage and adultery"), ("17 BC", "Secular Games"), ("12 BC", "death of Agrippa"), ("9 BC", "Ara Pacis dedicated"),
   ("2 BC", "exile of Julia"), ("AD 4", "adoption of Tiberius"), ("AD 9", "loss of Varus's legions in Germany")],
  ["Succession plans.", "Image: building, religion, literature, coins.", "Frontiers and provinces."],
  ["Res Gestae.", "Suetonius, Augustus 28–29, 63–65.", "Ara Pacis; Prima Porta statue.", "Horace and Virgil."])
U("tiberius", "Tiberius's principate: senate, family, Sejanus and Capri.",
  [("AD 14", "accession of Tiberius"), ("AD 19", "death of Germanicus"), ("AD 20", "trial of Piso"), ("AD 23", "death of Drusus"), ("AD 26", "Tiberius retires to Capri"),
   ("AD 31", "fall of Sejanus"), ("AD 37", "death of Tiberius")],
  ["Relations with the senate.", "Sejanus.", "Treason trials.", "Reputation."],
  ["Tacitus, Annals 1–6.", "Suetonius, Tiberius.", "Velleius Paterculus 2.", "SC de Pisone patre (inscription)."])
U("gaius", "The short reign of Gaius (Caligula).",
  [("AD 37", "accession of Gaius"), ("AD 37", "Gaius's serious illness"), ("AD 39", "expedition to the Rhine"), ("AD 40", "the channel 'campaign' against Britain"),
   ("AD 40", "Philo's embassy from Alexandria"), ("AD 41", "assassination of Gaius")],
  ["Popularity and its loss.", "Autocracy and divinity.", "Assassination."],
  ["Suetonius, Gaius.", "Cassius Dio 59.", "Philo, Embassy to Gaius.", "Seneca."])
U("claudius", "Claudius: accession, Britain, freedmen and wives.",
  [("AD 41", "Claudius made emperor by the praetorians"), ("AD 43", "invasion of Britain"), ("AD 48", "speech on Gallic senators; death of Messalina"), ("AD 49", "marriage to Agrippina"),
   ("AD 50", "adoption of Nero"), ("AD 54", "death of Claudius")],
  ["Accession and legitimacy.", "Administration and freedmen.", "Wives and succession."],
  ["Tacitus, Annals 11–12.", "Suetonius, Claudius.", "Lyon tablet.", "Seneca, Apocolocyntosis."])
U("nero", "Nero: the quinquennium, murders, the Fire and the fall of the dynasty.",
  [("AD 54", "accession of Nero"), ("AD 55", "death of Britannicus"), ("AD 59", "murder of Agrippina"), ("AD 60–61", "Boudica's revolt"), ("AD 64", "Great Fire of Rome"),
   ("AD 65", "Pisonian conspiracy"), ("AD 68", "revolt of Vindex and Galba; death of Nero")],
  ["Advisers and early promise.", "Family murders.", "Fire and Golden House.", "Fall."],
  ["Tacitus, Annals 13–16.", "Suetonius, Nero.", "Cassius Dio 61–63.", "Coins."])
U("roman-sources", "The literary and material sources for the Julio-Claudians and how to evaluate them.",
  [("AD 14", "Res Gestae set up at the Mausoleum"), ("AD 30", "Velleius Paterculus publishes his history"), ("c.AD 115", "Tacitus writes the Annals"), ("c.AD 121", "Suetonius' Lives of the Caesars"),
   ("c.AD 230", "Cassius Dio writes his Roman History")],
  ["Senatorial bias.", "Propaganda and image.", "Material evidence."],
  ["Tacitus 1.1 ('sine ira et studio').", "Suetonius' rubrics.", "Coins and inscriptions."])
U("roman-themes", "Themes that run through the whole period: Rome and its people, religion, the imperial family and the institutions of the principate.",
  [("29 BC", "temple of Divus Julius dedicated"), ("22 BC", "Augustus takes charge of the grain supply"), ("2 BC", "Forum of Augustus and temple of Mars Ultor dedicated"),
   ("AD 41", "praetorians make Claudius emperor"), ("AD 50", "Agrippina named Augusta"), ("AD 64", "rebuilding of Rome after the Great Fire")],
  ["Bread and circuses: grain, games, building.", "Religion and the imperial cult.", "Imperial women.", "Senate, equites, praetorians and armies."],
  ["Res Gestae 15–24.", "Tacitus on Livia and Agrippina.", "Suetonius on games and building.", "Coins and inscriptions."])
