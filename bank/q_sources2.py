"""More passage-based (20-mark) questions, so each mock has a fresh Question 2."""
from bank.anc import SRC

H, T, P, X = "Herodotus, Histories", "Thucydides, History of the Peloponnesian War", "Plutarch", "Xenophon, Hellenica"
TA, SU, DIO, RG = "Tacitus, Annals", "Suetonius, Lives of the Caesars", "Cassius Dio, Roman History", "Augustus, Res Gestae"
K = "1 Precise knowledge of events used to test the passage."
QUESTIONS = [
    SRC("persian-wars", H, "9.71", "Herodotus judges that at Plataea the bravest of the Greeks were the Spartans, though the Tegeans and Athenians also fought well, and names Aristodemus, the survivor of Thermopylae, as fighting most bravely – though some denied him the prize because he sought death to clear his name.",
        "how important were the Spartans to the Greek victory at Plataea?", ["3 Herodotus's sources and Spartan honour culture.", K, "Pausanias's leadership; Athenian role."]),
    SRC("persian-wars", H, "6.112", "Herodotus says the Athenians at Marathon were the first Greeks known to charge the enemy at a run, and the first to face the sight of Median dress and the men wearing it, whose very name had until then terrified the Greeks.",
        "why did the Athenians win at Marathon?", ["3 Herodotus writing two generations later; Athenian memory.", K, "Tactics and Persian cavalry."]),
    SRC("delian-league", T, "1.96", "Thucydides says the Athenians took over the leadership with the allies' consent because of their hatred of Pausanias, and fixed which cities should provide money and which ships, the stated aim being to avenge themselves on the King by ravaging his land.",
        "how far was the Delian League founded as an alliance of equals?", ["3 Thucydides' word 'hegemonia' and later perspective.", K, "Aristides; Delos synod."]),
    SRC("delian-league", T, "1.98", "Thucydides relates that the Naxians were the first allied city to be enslaved contrary to established practice, after they revolted and were besieged; later the same happened to others as circumstances arose.",
        "how far did the Delian League change in its first twenty years?", ["3 Thucydides' language of slavery.", K, "Thasos, treasury move."]),
    SRC("athens-sparta", T, "1.139", "Thucydides reports that the Spartans sent a final embassy saying that peace was possible if the Athenians gave the Greeks their independence, and that above all war could be avoided if the Megarian Decree were revoked.",
        "how far did the Megarian Decree cause the war?", ["3 Diplomacy as presented by Thucydides.", K, "Pericles' speech 1.140."]),
    SRC("archidamian-war", T, "2.52", "Thucydides describes how the crowding of country people into the city during the plague made things worse: they lived in stifling huts in the hot season and died in disorder, bodies lying on one another in the streets and temples.",
        "how far did Periclean strategy contribute to Athens' difficulties in 430–429 BC?", ["3 Thucydides was himself ill with the plague.", K, "Judgement."]),
    SRC("archidamian-war", T, "4.40", "Thucydides says that nothing in the war surprised the Greeks more than the surrender of the Spartans on Sphacteria: no one believed that Spartans would ever give up their arms through hunger or any other necessity.",
        "how significant was Pylos and Sphacteria for the course of the war?", ["3 Thucydides' interest in reversal.", K, "Peace offers; Brasidas response."]),
    SRC("sicily-end", T, "6.24", "Thucydides says that a passion for the voyage fell on everyone alike: the older men thought they would conquer or at least come to no harm, the young longed to see a distant land, and the mass of the people expected pay now and permanent income from new possessions.",
        "why did the Athenians support the Sicilian Expedition?", ["3 Thucydides' critique of democratic decision-making.", K, "Alcibiades, Nicias' speech."]),
    SRC("sicily-end", T, "7.87", "Thucydides judges the Sicilian disaster the greatest event of the war: for the victors the most glorious, for the defeated the most calamitous, as they were utterly destroyed – army, fleet, everything – and few of many returned home.",
        "how far was the Sicilian Expedition decisive in the defeat of Athens?", ["3 Thucydides' rhetoric; Athens fought nine more years.", K, "Decelea, Persia."]),
    SRC("augustus-power", DIO, "53.17", "Cassius Dio says that from this time the power of people and senate passed entirely to Augustus and a monarchy in the strict sense was established, though the forms of the old constitution were preserved.",
        "how much power did Augustus hold after 27 BC?", ["3 Dio writes c.AD 230 under the Severans.", K, "Settlements."]),
    SRC("augustus-family", RG, "8", "Augustus states that by new laws passed on his proposal he brought back many exemplary ancestral practices that were dying out in his time, and himself handed down to posterity many examples to imitate.",
        "how successful was Augustus's attempt to restore traditional values?", ["3 Res Gestae's purpose.", K, "Julia, laws of 18 BC and AD 9."]),
    SRC("tiberius", TA, "1.11", "Tacitus describes the senate's pleas to Tiberius to accept power, and his speech about the burden of empire and his own unfitness for it, words in which there was more dignity than sincerity.",
        "how did Tiberius come to power in AD 14?", ["3 Tacitus's view of hypocrisy.", K, "Agrippa Postumus' death; legions' mutinies."]),
    SRC("gaius", DIO, "59.2", "Dio reports that Gaius at first seemed most democratic, honouring the senate and people, and that he quickly spent the vast sum Tiberius had left in the treasury on shows and gifts.",
        "how far did Gaius's rule change after his accession?", ["3 Dio's later perspective and use of earlier sources.", K, "Illness, treason trials."]),
    SRC("claudius", TA, "11.24", "Tacitus gives a speech in which Claudius argues for admitting leading Gauls to the senate, recalling that Rome had always grown by welcoming foreigners and that what was now old had once been new.",
        "how effective was Claudius as a ruler?", ["3 Compare with the Lyon tablet; Tacitus edits the speech.", K, "Administration; Britain."]),
    SRC("nero", TA, "13.4", "Tacitus reports that Nero's first speech to the senate promised to model himself on Augustus, to keep the household separate from the state and to leave the senate its ancient functions.",
        "how far did Nero's early reign follow Augustus's example?", ["3 Seneca wrote the speech; Tacitus's irony.", K, "Quinquennium."]),
    SRC("nero", SU, "Nero 57", "Suetonius notes that after Nero's death some people decorated his tomb with flowers for a long time and displayed his statues and edicts, as if he were still alive and would soon return.",
        "how unpopular was Nero?", ["3 Suetonius's balanced moment; false Neros.", K, "Plebs versus senate."]),
]
