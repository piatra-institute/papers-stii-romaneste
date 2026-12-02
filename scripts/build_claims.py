"""Write claims.yaml from the specifications below.

Each specification names a paragraph (or table row) of paper/PAPER.md by a unique substring
(`para`); the builder copies that paragraph verbatim into `passage`, so passages always match
the manuscript. Source claims stay `verified: false`; an independent reviewer judges them.

Usage: python3 scripts/build_claims.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RES = "simulation/output/results.json"
RUN = "catalogue"
COND = "frozen table simulation/data/witnesses.csv; Maiorescu 1866 row excluded as endpoint"


def comp(cid, para, pointer, reported, units):
    return {"id": cid, "kind": "computation", "para": para, "evidence": {
        "file": RES, "run_id": RUN, "pointer": pointer, "reported": str(reported),
        "scale": 1, "decimals": 0, "units": units, "conditions": COND}}


def src(cid, para, citation, locator, note, quote=None, depth="fulltext"):
    ev = {"citation_id": citation, "locator": locator, "depth": depth, "verified": False,
          "verification_note": note}
    if quote:
        ev["quote"] = quote
    return {"id": cid, "kind": "source", "para": para, "evidence": ev}


def other(cid, kind, para, rationale):
    return {"id": cid, "kind": kind, "para": para, "rationale": rationale}


ABS = "is quoted as proof that Romanians always called themselves Romans, dated to a journey"
CLAIM = "The claim defended is the following."
COUNTS = "The frozen table behind the catalogue has 10 rows"
GAPS = "The gap between writing and printing is the most consistent feature"
CORR = "Six corrections to common retellings follow from the catalogue."

SPECS = [
    # Abstract
    comp("abs-n-early", ABS, "/n_early_witnesses", 9, "early witnesses in the catalogue"),
    comp("abs-n-question", ABS, "/question/n", 7, "witnesses recording the question"),
    comp("abs-romanian-words", ABS, "/question/in_romanian_words", 5, "question witnesses giving Romanian words"),
    comp("abs-latin-only", ABS, "/question/latin_only", 2, "question witnesses giving the question only in Latin"),
    comp("abs-outsiders", ABS, "/question/outsiders", 4, "question witnesses who were outsiders"),
    comp("abs-dated", ABS, "/question_print_gap/n_dated", 6, "question witnesses with a dated first printing"),
    comp("abs-century", ABS, "/question_print_gap/n_at_least_century", 4, "question witnesses printed at least 100 years after writing"),
    comp("abs-1780", ABS, "/question_print_gap/earliest_print_year", 1780, "earliest year of first printing among dated question witnesses"),
    other("abs-dates", "interpretation", ABS,
          "Summary of dated findings argued in the body: the journey of 1532 is Della Valle's (pp. 21-22); 1866 is the date of Maiorescu's Junimea preface; about 1473 is Manea-Grgin's dating (p. 110); July 1570 is Dandolo's death (Gullino), after which the surviving recension was written; 1673 to 1674 is Giurescu's dating (pp. L-LI); 1976 is the first printing of Cantemir's text (Tarnauceanu p. 151). 'First' means first among the witnesses catalogued; 'nineteenth century' names the period of the retelling being tested. The 'century' gap is the computed count of witnesses printed at least 100 years after writing."),
    # Introduction
    src("wolf-exchange", "In the first days of his residence in Iași", "wolf1805", "p. 179",
        "Read the scan of vol. I p. 179 (Fraktur): Wolf was asked 'Sti moldovenæschte?' in the first days of his stay in Moldavia, answered that he knew Romanian but not Moldavian, was told it was one ('eine') language, and noted that many words differed from the Romanian usual in Transylvania. 'First days' renders 'in den ersten Tagen'.",
        "Sti moldovenæschte? (Kanst du moldauisch sprechen?) — Ich erwiederte: Rumenæschte stiu; dare moldovenæschte nustiu. (Walachisch kan ich, aber moldauisch kan ich nicht.) — Man sagte mir zwar, daß es eine Sprache sei"),
    other("scope-question", "definition", "The Romanian question *Știi românește?*, \"Do you know Romanian?\", is often treated as an emblem.",
          "Defines the scope: the retellings tested are the dating to 1532 (Della Valle's journey), the placing in the 1860s (Junimea), and the period before the nineteenth century as the window of the catalogue."),
    other("claim-statement", "interpretation", CLAIM,
          "The thesis restates findings argued witness by witness: about 1473 (Nicholas, Manea-Grgin p. 110); recension after 1570 (Gullino; Della Valle pp. 13-14); 1532 is the journey; 1780 the grammar's printing (Pavel p. 1437; computed earliest print year); 1866 Junimea's preface (Maiorescu); 'first' means first among catalogued witnesses; 'fifteenth century' refers to Nicholas's report of about 1473."),
    other("prior-work", "interpretation", "The closest prior work is the history of the idea of Romanian Romanity",
          "Positions the paper against Armbruster (identity verified only), Pop 2000 (read in full), Manea-Grgin 2005 (read), Spoljaric 2019 (identity only) and Boia 2001 (identity only); Pop's title concerns the sixteenth century. 'One' correction refers to Pop's table dates for Della Valle, argued in the Della Valle section."),
    other("def-dates", "definition", "Each witness has up to three dates",
          "Three dates per witness: event, surviving text, first printing; defined for the catalogue."),
    other("def-conditions", "definition", "\"Conditions of possibility\" is used here in a plain sense",
          "Defines a first set of conditions (speakers) and a second (observers and transmission)."),
    # Table rows
    other("row-header", "definition", "| Witness | Language of report | Remove | Surviving text | First printed |",
          "Column 'First printed' gives the first printing established by the sources inspected; 'Surviving text' gives the date or range of the text that survives."),
    src("row-nicholas", "| Nicholas of Modruš | Latin | reported |", "manea2005", "pp. 110, 111 n. 30",
        "Manea-Grgin p. 110 dates De bellis Gothorum to about 1473 ('oko 1473'); n. 30 on p. 111 cites Sabbadini 1915 as the article that made the passage known; Bogrea 1923 pp. 369-370 reprints it from Sabbadini 1915."),
    src("row-andronico", "| Tranquillo Andronico | Latin | copied |", "pop2000", "p. 45",
        "Pop p. 45 quotes 'et nunc se Romanos vocant' citing Armbruster and Holban; no Latin original or dated edition was inspected, so the row records the absence."),
    src("row-vrancic", "| Antun Vrančić | Latin | reported |", "vrancic1944", "p. VI; Szalay 1857 p. XII",
        "Eperjessy p. VI: Wrancius began the work in 1538 or the next year ('a. 1538. vel proximo'); sections 86-182 of book III unrevised. Szalay 1857 p. XII notes an earlier partial printing by Kovachich, not dated by us; the 1857 edition is therefore the latest possible first printing."),
    src("row-dellavalle", "| Francesco della Valle | Italian | reported |", "gullino1986", "Dandolo entry, career at Trent and death",
        "Gullino: Dandolo reached Trent 24 April 1562 and stayed to the end of the council (1563); died 29 July 1570. Della Valle's dedication (Nagy 1857 pp. 13-14) sent the first version to Dandolo at Trent and calls him 'di felice memoria'; Nagy printed the text in 1857."),
    src("row-ureche", "| Grigore Ureche | Romanian | reported |", "picot1878", "pp. XI, XIV",
        "Picot p. XI: Ureche could not begin before 1643 and probably died before 1650; p. XIV: Kogalniceanu first published the chronicle in 1845."),
    src("row-costin", "| Miron Costin | Romanian | reported |", "giurescu1914", "pp. L-LI",
        "Giurescu pp. L-LI places the writing in 1673-74 (1673 to 1674); p. LI: first edited by Kogalniceanu in vol. I of the Letopisete, 1852."),
    src("row-cantemir", "| Dimitrie Cantemir | Latin, quoting Romanian | reported |", "tarnauceanu2019", "p. 151 n. 2",
        "Tarnauceanu p. 151 n. 2: De antiquis redacted probably 1714-1716 (1714 to 1716); first published as a feuilleton in Manuscriptum 1976 and 1977."),
    src("row-elementa", "| Micu and Șincai, *Elementa* | Romanian with Latin | constructed |", "pavel2018", "p. 1437",
        "Pavel II p. 1437: published 1780 at Vienna by Kurzböck; the printing is the composition date for this row."),
    src("row-wolf", "| Andreas Wolf | German, quoting Romanian | heard |", "wolf1805", "pp. VII-VIII, 179",
        "Wolf's preface pp. VII-VIII: first stay in the Moldavian capital from 1780; the encounter (p. 179) happened in the first days of his stay; the book was printed at Hermannstadt in 1805."),
    src("row-maiorescu", "| Titu Maiorescu for Junimea | Romanian | own usage |", "maiorescu1866", "title page and Prefață",
        "Title page: Iassi, Edițiunea și Imprimeria Societății Junimea, 1866; preface uses 'limbei rumăne'."),
    # Nicholas
    src("nicholas-text", "Nicholas, bishop of Modruš, wrote *De bellis Gothorum*", "manea2005", "pp. 110, 130",
        "Read p. 110 (dating 'oko 1473', about 1473, in the first book's opening on territory) and the Latin appendix p. 130 reproducing Mercati's transcription; English rendering is ours.",
        "et cum ignotis congressi, dum linguae explorant comercium, an Romane loqui norint interrogant"),
    src("nicholas-transmission", "The text survives in a fifteenth-century paper codex in Rome", "bogrea1923", "pp. 369-370",
        "Read the scan of both pages: Bogrea cites Sabbadini, Atene e Roma XVIII (1915) pp. 83-85; calls the 'Codex Corsinianus 43,E,3' (sec. XV, fifteenth century) 'inedit'; passage at f. 1v; Nicholas sent to Hungary 1463 by Pius II and saw Vlad as prisoner. Reprinted in 1923.",
        "este extras din cartaceul inedit „Codex Corsinianus 43,E,3“ (sec. XV)"),
    src("nicholas-variants", "The two printed transcriptions differ", "bogrea1923", "p. 370",
        "Compared Bogrea p. 370 ('quamvis lingua quae illyrica est omnes utantur [sc. in ecclesia]') with Manea-Grgin p. 130 ('quamvis Mysorum lingua, quae Illyrica est, omnes utantur'). Two transcriptions compared."),
    other("nicholas-scope", "interpretation", "The witness shows that by the 1470s an outside observer",
          "Inference from the Latin wording (about 1473, Manea-Grgin p. 110): a generalized report, the 1470s being the decade of composition."),
    # Andronico
    src("andronico", "Pop quotes Tranquillo Andronico", "pop2000", "p. 45",
        "Read Pop p. 45 and nn. 50-51 (Armbruster p. 90; Holban, Calatori, first volume, pp. 246-255). The Latin original was not inspected; one search for a dated edition failed.",
        "alleges that Flaccus instituted marriages between Dacians and Romans, the result being the Romanians, who call themselves Romans (... et nunc se Romanos vocant)"),
    # Vrancic
    src("vrancic-context", "raised in Transylvania at the court of his uncle", "vrancic1944", "pp. III, VI; Szalay 1857 p. 120",
        "Eperjessy p. III: educated in Transylvania from age ten by his uncle Ioannes Statilius, bishop of Transylvania; p. VI: began the work in 1538 or the next year and added the third book later. Szalay 1857 p. 120: 'Multa enim propriis oculis sum consequutus, utpote diu in Transsylvania versatus'.",
        "Wrancius, cum hoc opusculum a. 1538. vel proximo scribere aggressus est, tantum duos libros"),
    src("vrancic-selfname", "The self-name comes first.", "vrancic1857", "p. 126; Eperjessy p. 33",
        "Read Szalay p. 126 and Eperjessy p. 33: 'qui se Romanos nominant'. 'First' refers to the order of the paper's exposition.",
        "quippe quibus nec ipsi Valacchi utuntur, qui se Romanos nominant"),
    src("vrancic-question", "The question follows as one of two proofs of Roman origin", "vrancic1857", "p. 135",
        "Read Szalay p. 135 (and Eperjessy p. 38, section 87): two proofs ('duo referam'), the vocabulary and the questions. One of two.",
        "interrogantes quempiam, an sciret Valacchice: scisne, inquiunt Romane? et an Valacchus esset: num Romanus sit? quaerunt"),
    src("vrancic-draft", "The passage belongs to the second part of the third book", "vrancic1944", "pp. VI, 38; Szalay 1857 p. XII",
        "Eperjessy p. VI: sections 86-182 of book III (the second part of the third book) were never revised ('crudo stilo primum composita est'); the passage is section 87 on p. 38. Szalay p. XII mentions Kovachich's printing (Script. min. II, 82). The pairing of the two questions is Vrancic's."),
    # Della Valle
    src("dv-journey", "Francesco della Valle of Padua served Alvise Gritti", "dellavalle1857", "pp. 12-13, 21-23",
        "Read the scans of pp. 22-23 (self-name Romei and the question) and p. 23 (monks: 'al presente si dimandano Romei'); pp. 21-22 the 1532 departure; pp. 12-13 Nagy on the Marciana manuscript; printed 1857. The print runs 'modo' and 'sti' together ('modosti').",
        "si dimandono in lingva loro Romei perche dicono esser venuti anticamj da Roma ad habitar in quel paese, et se alcuno dimanda se sano parlar in la lor lingva valacca dicono a questo modosti Rominest', che vol dire, sai tu Romano"),
    src("dv-dedication", "The dates need correcting.", "dellavalle1857", "pp. 12-14",
        "Read the dedication pp. 13-14: Dandolo 'di felice memoria'; first copy sent 'fin a Trento' while he was orator at the council; the second and third copies for Collalto and Giovanni Gritti (two more copies); the fourth emended for Pisani. Nagy p. 12: copy not older than the seventeenth century. Dates 24 April 1562, 29 July 1570 from Gullino; first version by 1563 inferred.",
        "quando la mandai a quel Clarsmo et Illmo Procurator di bona memoria fin a Trento, al tempo ch'era Orator di questa Sesma Repca nel santo concilio"),
    src("dv-gullino", "The dates need correcting.", "gullino1986", "Dandolo entry, Trent mission and death",
        "Read the DBI entry: named 29 Sept. 1561, arrived at Trent 24 April 1562 ('giunse colà il 24 apr. 62') and stayed to the end of the council; died at Venice 29 July 1570. Hence the first version existed by 1563 and the surviving recension postdates July 1570.",
        "morì a Venezia il 29 luglio 1570"),
    src("dv-pop-table", "The dates need correcting.", "pop2000", "p. 48",
        "Read Pop's table (p. 48): 'Francesco della Valle (? - 1545)', 'Travelogue 1532;1534'. Contradicted by the dedication (1532 journey; author alive after Dandolo's death in 1570)."),
    comp("dv-38", "What the witness shows is the first known rendering", "/dellavalle_journey_to_surviving_recension_min_years", 38,
         "minimum years from the 1532 journey to the surviving recension (after 1570)"),
    other("dv-first", "interpretation", "What the witness shows is the first known rendering",
          "'First' means first among the witnesses catalogued to render the question in Romanian words (Nicholas gives only Latin)."),
    # Ureche
    src("ureche", "Ureche's chronicle of Moldavia is the first Romanian-language witness", "picot1878", "pp. 10, 12, XI, XIV-XV",
        "Picot is the chronicle's nineteenth-century editor (1878). Read Picot pp. XI (not before 1643, probably dead before 1650; mid-seventeenth century, i.e. the 1640s), XIV-XV (Kogalniceanu first published it in 1845; later compilers' additions), and the Cyrillic text pp. 10 and 12, transliterated by us. 'First' means the first Romanian-language witness in the catalogue.",
        "Ашijдерѣ ши лимба, сау граюл ностру, ден мулте лимбй ꙗсте фѫкут ... мѫкарѫ кѫ дела Рѫм не трацем"),
    # Costin
    src("costin-question", "Costin's *De neamul moldovenilor* is the first witness", "giurescu1914", "p. 48",
        "Read the scan of p. 48, lines 1-19 and apparatus: 'Rumân LGI' at lines 16 and 24 (three manuscripts L, G, I). 'First' means first among catalogued witnesses quoting the question as evidence about the writer's own people.",
        "Că săvai ne răspundem acmu Moldoveni, iară nu întrebăm: ştii moldoveneşte? ce: ştii româneşte? adecă râmleneşte."),
    src("costin-dating", "The edition also corrects the usual dating.", "giurescu1914", "pp. XVIII, XLIX-LI",
        "Read pp. XLIX-LI: the work is 'cartea dintâi' (first book) of an unfinished chronicle; written 1673-74 (1673 to 1674); the dating after the return from Poland (1686-91) is rejected. p. XVIII: oldest known copy 25 July 1713. p. LI: first edition Kogalniceanu 1852. Two corrections. Wolf's exchange (about 1780) is a century later. Costin sets the old general name above a regional one.",
        "Alcătuirea cărţii De neamul Moldovenilor trebue pusă, cred, prin anii 1673—74."),
    # Cantemir
    src("cantemir-dating", "Cantemir, prince of Moldavia, repeats the argument", "tarnauceanu2019", "p. 151 n. 2",
        "Read n. 2 p. 151: redacted 'se pare' in 1714-1716 (1714 to 1716); first published as feuilleton in Manuscriptum 1976 and 1977.",
        "redactată, se pare, în perioada 1714–1716"),
    src("cantemir-text", "Cantemir, prince of Moldavia, repeats the argument", "cantemir1976", "pp. 23-24, fol. 152v",
        "Read Manuscriptum 3/1976 pp. 23-24 (PDF pages 25-26): Latin text with folio marker 152v; note 65 on p. 23 ('în românește în text').",
        "non interrogamus «Scis Moldavice?», sed «Știi Românește?» id est, «Scis Romanice?»"),
    other("cantemir-scope", "interpretation", "Cantemir adds the explicit addressee",
          "Not a second independent practice: Cantemir repeats Costin's contrast. Printed only in 1976 (Tarnauceanu p. 151), so no nineteenth-century print influence."),
    # Elementa
    src("elementa-1780", "The first printed grammar of Romanian", "pavel2018", "pp. 30, 1437, 1439",
        "Read Pavel II p. 30 (fifth dialogue, 'A CINCEA VORBIRE / V. DIALOGUS'; first line of the dialogue), p. 1437 (published 1780 at Vienna; first printed grammar), p. 1439 (transcribed from the first edition, pp. 98-100).",
        "Scii Domniea taa Romanesce? Callesne Dominatio Tua Daco-Romanice?"),
    src("elementa-1805", "The first printed grammar of Romanian", "sincai1805", "p. 108",
        "Read the scan of the 1805 edition p. 108: 'Shtíi Domniea taá Romanéſte?' (long s rendered as s) and the same Latin gloss.",
        "Shtíi Domniea taá Romanéste? Callesne Dominatio tua Daco-Romanice?"),
    other("elementa-scope", "interpretation", "This is a constructed witness.",
          "The two Transylvanian scholars are Micu and Sincai (Pavel p. 1437); the reading of their intent is an inference from the dialogue's setting."),
    # Wolf
    src("wolf-residence", "Wolf's preface states that, as a physician", "wolf1805", "pp. VII-VIII, 179",
        "Read the preface pp. VII-VIII: three whole years from 1780 to the end of 1782; then in the last Austro-Russian-Turkish war 1788; 1794 (ten months); from 1795 to February 1797; familiar with Romanian in speaking, reading and writing. p. 179: first days of his stay. Only heard witness; his interlocutors treated the two names as one language.",
        "erstens drei ganzer Jahre (von 1780 bis zu Ende des J. 1782)"),
    src("maiorescu", "The preface of Titu Maiorescu's", "maiorescu1866", "Prefață, first paragraph",
        "Read the Library of Congress scan text: the first sentence of the preface states the society's need in one sentence; title page Iassi 1866.",
        "In Iassi s'a formatu o Societate literară, „Junimea\", pentru a cărei scopuri era neapărat de trebuinţă a se stabili o ortografie a limbei rumăne."),
    # Counts
    comp("c-rows", COUNTS, "/n_rows", 10, "rows in the frozen table"),
    comp("c-early", COUNTS, "/n_early_witnesses", 9, "early witnesses"),
    comp("c-q", COUNTS, "/question/n", 7, "question witnesses"),
    comp("c-self", COUNTS, "/self_name/n", 5, "self-name witnesses"),
    comp("c-rw", COUNTS, "/question/in_romanian_words", 5, "question witnesses in Romanian words"),
    comp("c-lat", COUNTS, "/question/latin_only", 2, "question witnesses in Latin only"),
    comp("c-out", COUNTS, "/question/outsiders", 4, "outsider question witnesses"),
    comp("c-in", COUNTS, "/question/insiders", 3, "insider question witnesses"),
    comp("c-rep", COUNTS, "/question/by_remove/reported", 5, "reported question witnesses"),
    comp("c-heard", COUNTS, "/question/by_remove/heard", 1, "heard question witnesses"),
    comp("c-con", COUNTS, "/question/by_remove/constructed", 1, "constructed question witnesses"),
    comp("c-latin", COUNTS, "/by_report_language/Latin", 4, "early witnesses reported in Latin"),
    comp("c-rom", COUNTS, "/by_report_language/Romanian", 3, "early witnesses reported in Romanian"),
    comp("c-it", COUNTS, "/by_report_language/Italian", 1, "early witnesses reported in Italian"),
    other("c-endpoint", "definition", COUNTS, "The 1866 endpoint is Maiorescu's Junimea preface, kept in the table but excluded from the early witnesses."),
    comp("g-dated", GAPS, "/question_print_gap/n_dated", 6, "question witnesses with dated first printing"),
    comp("g-century", GAPS, "/question_print_gap/n_at_least_century", 4, "question witnesses printed at least 100 years after writing"),
    comp("g-max", GAPS, "/question_print_gap/max_years", 442, "years from writing to first printing, Nicholas"),
    comp("g-zero", GAPS, "/question_print_gap/n_printed_at_composition", 2, "question witnesses printed when written"),
    comp("g-wolf", GAPS, "/wolf_event_to_print_years", 25, "years from Wolf's encounter to printing"),
    comp("g-1780", GAPS, "/question_print_gap/earliest_print_year", 1780, "earliest first-print year"),
    comp("g-dv", GAPS, "/dellavalle_journey_to_surviving_recension_min_years", 38, "minimum years from journey to surviving recension"),
    other("g-first", "definition", GAPS, "'First printed' and 'first printing' mean the earliest printing established by the sources inspected; the 1780 grammar is the year of its first edition (Pavel p. 1437)."),
    # Corrections
    src("corr-bogrea", CORR, "bogrea1923", "p. 369",
        "Bogrea p. 369 cites Sabbadini 1915; Bogrea reprinted the passage in 1923. First correction: Nicholas about 1473 (Manea-Grgin p. 110)."),
    other("corr-list", "interpretation", CORR,
          "Six corrections, each argued above: first, Nicholas about 1473, printed by Sabbadini 1915 and Bogrea 1923; second, Della Valle not a record of 1532, surviving text after July 1570, author alive after 1545 against Pop's table; third, Costin 1673 to 1674 per Giurescu; fourth, Cantemir first printed 1976, so not available to nineteenth-century readers; fifth, Vrancic unrevised and Andronico untraced; sixth, Junimea 1866 orthography."),
    # When and why
    src("why-debate", "The question appears in the record in the 1470s", "pop2000", "p. 45",
        "Pop pp. 39-45 surveys fifteenth- and sixteenth-century Italian authors on Romanian origin; p. 45 on Della Valle and Andronico. The 1470s is the decade of Nicholas's text (about 1473). Costin and Cantemir argue the true name is the Roman one."),
    other("why-conditions", "interpretation", "The conditions of its being asked are visible in the same texts.",
          "First condition: the self-name rendered with Roma-family words (Romanus, Romei, Român/Rumân, Rumenæschte) in the witnesses quoted. Second condition: encounters with strangers (cum ignotis congressi; alienigena; nemernic; Wolf as newcomer)."),
    other("why-did", "interpretation", "What the question did follows from those two conditions.",
          "Inference from the witnesses: the two conditions above; Wolf's interlocutors called the two names one language (p. 179)."),
    other("why-boia", "interpretation", "Boia's warning that origin claims were reshaped",
          "Boia 2001 cited for its well-known thesis (identity verified, text not inspected). The nineteenth and twentieth centuries are the first-print dates computed for the witnesses (1845-1976)."),
    # Side questions
    src("byz-1", "*Who first called the eastern Romans \"Byzantines\"?*", "theodoropoulos2021", "pp. 25, 40",
        "Read the article: p. 25 abstract and opening (the 678 Sacra of Constantine IV; Wolf credited with coining 'Byzantine' in the sixteenth century); p. 40 (Wolf built on 'the empire of Constantinople' and 'the empire of Byzantium'; for him 'the empire of the Greeks'). No single first user: inference from the article's account of earlier usage.",
        "Hieronymus Wolf, who is thought to have coined the modern meaning of the term, did not use the term ‘Byzantine’ having in mind the distinction between Eastern and Western Romans."),
    src("rhom-1", "*Did România take its name from Rhomania?*", "stouraitis2017", "p. 73",
        "Read p. 73: 'The term Rhomaiōn politeia – like the terms Rhomaiōn archê, Rhomaiōn basileia or Romania – was bound to the vision of a territorial empire'. The 1470s and the single-word state name refer to the catalogue.",
        "The term Rhomaiōn politeia – like the terms Rhomaiōn archê, Rhomaiōn basileia or Romania – was bound to the vision of a territorial empire sine fine"),
    other("jun-1", "interpretation", "*Did Junimea found the language around 1860?*",
          "Restates the Maiorescu 1866 preface and the catalogue from the 1470s (Nicholas about 1473); 1860 is the date in the question as posed."),
    other("data-1", "definition", "The frozen witness table, the counting code",
          "Lists the editions inspected: Vrancic and Della Valle 1857, Giurescu 1914, Bogrea 1923, Wolf 1805, Sincai 1805, Picot 1878, Maiorescu 1866, Eperjessy 1944, Manuscriptum 1976, Pavel 2018."),
]


def paragraph(md: str, needle: str) -> str:
    hits = [ln for ln in md.split("\n") if needle in ln]
    if len(hits) != 1:
        raise SystemExit(f"needle matches {len(hits)} paragraphs: {needle!r}")
    return hits[0].strip()


def main() -> int:
    md = (ROOT / "paper" / "PAPER.md").read_text(encoding="utf-8")
    claims = []
    for spec in SPECS:
        c = dict(spec)
        c["passage"] = paragraph(md, c.pop("para"))
        order = ["id", "kind", "passage", "evidence", "rationale"]
        claims.append({k: c[k] for k in order if k in c})
    ledger = {"schema": 1, "coverage": "pending", "reviewed_manuscript_sha256": None, "claims": claims,
              "runs": [{"id": RUN, "required": True, "record": "verification/catalogue.json"}]}
    (ROOT / "claims.yaml").write_text(yaml.safe_dump(ledger, allow_unicode=True, sort_keys=False, width=1000),
                                      encoding="utf-8")
    print(f"{len(claims)} claims written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
