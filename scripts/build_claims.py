"""Write claims.yaml from the specifications below.

Each specification names a paragraph (or table row) of paper/PAPER.md by a unique substring
(`para`); the builder copies that paragraph verbatim into `passage`, so passages always match
the manuscript. Source claims stay `verified: false`; an independent reviewer judges them.

Usage: python3 scripts/build_claims.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RES = "simulation/output/results.json"
RUN = "catalogue"
COND = "frozen table simulation/data/witnesses.csv; Maiorescu 1866 row excluded as endpoint"


def comp(cid, sent, pointer, reported, units):
    return {"id": cid, "kind": "computation", "sent": sent, "evidence": {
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
CLAIM = "In this set the question is first recorded in Latin"
PRIOR = "The texts themselves are known."
CORR = "The catalogue corrects six points in common retellings"
CONTEXT = "Three texts bear on the witnesses without recording the question."


def date(cid, sent, wid, field, value):
    return comp(cid, sent, f"/dates/{wid}/{field}", value, f"{field} of {wid} in the frozen table")


SPECS = [
    # Abstract (computations are bound sentence by sentence)
    comp("abs-n", "This paper studies a set of 7 texts", "/n_witnesses", 7, "witnesses in the set"),
    date("abs-1805", "This paper studies a set of 7 texts", "wolf", "first_print", 1805),
    comp("abs-romanian-words", "In this set, 5 texts give the question", "/in_romanian_words", 5, "witnesses giving the question in Romanian words"),
    comp("abs-latin-only", "In this set, 5 texts give the question", "/latin_only", 2, "witnesses giving the question only in Latin"),
    comp("abs-outsiders", "In this set, 5 texts give the question", "/outsiders", 4, "outsider witnesses"),
    comp("abs-n2", "Of the 7, 4 were first printed at least 161 years", "/n_witnesses", 7, "witnesses in the set"),
    comp("abs-century", "Of the 7, 4 were first printed at least 161 years", "/n_gap_at_least_century_certain", 4, "witnesses whose lower gap bound is at least 100 years"),
    comp("abs-161", "Of the 7, 4 were first printed at least 161 years", "/print_gap_years/costin/min", 161, "smallest lower gap bound among those 4 (Costin, 1852 minus 1691)"),
    comp("abs-1780", "Of the 7, 4 were first printed at least 161 years", "/earliest_first_print", 1780, "earliest first-print year in the set"),
    date("abs-1976", "Costin's text is usually dated 1686–91, against Giurescu's 1673–74; Cantemir's was first printed in 1976", "cantemir", "first_print", 1976),
    other("abs-dates", "interpretation", ABS,
          "Summary of dated findings argued in the body: 1532 is Della Valle's journey (pp. 21-22); the 1860s and 1866 refer to Junimea and Maiorescu's 1866 preface; 1472-73 (1472, 73) is Spoljaric's dating of Nicholas; July 1570 is Dandolo's death (Gullino); 1686-91 (1686, 91) is the prevailing dating of Costin reported by Cartojan pp. 298-299; 1673-74 (1673, 74) is Giurescu's; the 1470s is the decade of Nicholas's text. 'First' means first in the set; 'first printing' and 'first printed' mean the earliest printing established by the sources inspected."),
    # Introduction
    src("wolf-exchange", "In the first days of his residence in Iași", "wolf1805", "p. 179",
        "Read the scan of vol. I p. 179 (Fraktur): Wolf was asked 'Sti moldovenæschte?' in the first days of his stay in Moldavia, answered that he knew Romanian but not Moldavian, was told it was one ('eine') language, and noted that many words differed from the Romanian usual in Transylvania. 'First days' renders 'in den ersten Tagen'.",
        "Sti moldovenæschte? (Kanst du moldauisch sprechen?) — Ich erwiederte: Rumenæschte stiu; dare moldovenæschte nustiu. (Walachisch kan ich, aber moldauisch kan ich nicht.) — Man sagte mir zwar, daß es eine Sprache sei"),
    comp("scope-n", "Its object is a set of 7 texts", "/n_witnesses", 7, "witnesses in the set"),
    date("scope-1805", "Its object is a set of 7 texts", "wolf", "first_print", 1805),
    other("scope-def", "definition", "The Romanian question *Știi românește?*, \"Do you know Romanian?\", is often treated as an emblem.",
          "Defines the object: the texts in the frozen table, from Nicholas (1472-73, Spoljaric) to Wolf's book. The retellings tested are the dating to 1532 (Della Valle's journey) and the placing in the 1860s (Junimea)."),
    comp("claim-7", "The earliest of the 7 texts to reach print is the grammar of 1780", "/n_witnesses", 7, "witnesses in the set"),
    comp("claim-1780", "The earliest of the 7 texts to reach print is the grammar of 1780", "/earliest_first_print", 1780, "earliest first-print year in the set"),
    other("claim-statement", "interpretation", CLAIM,
          "Restates findings argued witness by witness: recension after July 1570 (Gullino; Della Valle pp. 13-14); Junimea's 1866 preface (Maiorescu); Nicholas's text in the 1470s. 'First' means first in the set."),
    other("prior-work", "interpretation", PRIOR,
          "Positions the paper: Armbruster 2012 (p. 182 only, for the dating of Costin), Holban 1968 (pp. 243-244, 317-318, 395 read), Pop 2000 (read in full), Manea-Grgin 2005 (read), Spoljaric 2019 (abstract), Boia 2001 (identity only). Pop's subject is the sixteenth century. 'One item' is a figure of speech for a single piece of evidence."),
    other("def-witness", "definition", "A witness here is a text that records a question about knowing the language",
          "Inclusion criterion of the catalogue; self-name-only texts are context."),
    other("def-dates", "definition", "Each witness has up to three dates",
          "Three dates per witness: event, surviving text (an interval, possibly open), first printing; the gap is a pair of bounds."),
    other("def-conditions", "definition", "\"Conditions of possibility\" means what had to exist",
          "Defines a first set of conditions (speakers) and a second (observers and transmission)."),
    comp("cat-n", "The table lists the 7 witnesses in order", "/n_witnesses", 7, "witnesses in the set"),
    other("row-header", "definition", "| Witness | Language of report | Remove | Surviving text | First printed |",
          "Column 'First printed' gives the first printing established by the sources inspected; 'Surviving text' gives the interval of writing of the surviving text."),
    # Table rows: each fact bound to the source that states it
    src("row-nicholas-date", "| Nicholas of Modruš | Latin | reported |", "spoljaric2019", "abstract",
        "OpenAlex abstract of Spoljaric 2019: De bellis Gothorum 'written in 1472-73' (1472, 73).", depth="abstract"),
    src("row-nicholas-print", "| Nicholas of Modruš | Latin | reported |", "bogrea1923", "pp. 369-370",
        "Bogrea p. 369 cites Sabbadini's 1915 article as the printing of the passage (extract 1915) and p. 370 reprints the Latin, a report of a practice."),
    src("row-vrancic-print", "| Antun Vrančić | Latin | reported |", "kovachich1798", "pp. 82, 89, 98",
        "Kovachich vol. 2 (1798): contents item XIII 'De Situ ... Fragmentum. Farrago indigesta ... p. 82'; Latin text with the question on p. 98. First printing 1798."),
    src("row-vrancic-dates", "| Antun Vrančić | Latin | reported |", "vrancic1944", "pp. IV, VI",
        "Eperjessy p. VI: work begun in 1538 or the next year; sections 86-182 of book III unrevised (draft); p. IV: died 15 June 1573."),
    src("row-dellavalle-text", "| Francesco della Valle | Italian | reported |", "dellavalle1857", "pp. 12-14, 22-23",
        "Nagy 1857 prints the Italian text (pp. 22-23 the question, a reported practice) and the dedication to Pisani (pp. 13-14) calling Dandolo deceased; printed 1857."),
    src("row-dellavalle-1570", "| Francesco della Valle | Italian | reported |", "gullino1986", "Dandolo entry, death",
        "Gullino: Dandolo died 29 July 1570, the terminus post quem of the Pisani recension."),
    src("row-costin-giurescu", "| Miron Costin | Romanian | reported |", "giurescu1914", "pp. L-LI",
        "Giurescu pp. L-LI (images in sources/giurescu1914/): writing in 1673-74 (1673, 74); first edition by Kogalniceanu 1852 (p. LI)."),
    src("row-costin-cartojan", "| Miron Costin | Romanian | reported |", "cartojan1980", "pp. 298-299",
        "Cartojan pp. 298-299: written after the return from Polish exile in 1686 and before Costin's death in 1691 (1686-91: 1686, 91)."),
    src("row-cantemir", "| Dimitrie Cantemir | Latin, quoting Romanian | reported |", "tarnauceanu2019", "p. 151 n. 2",
        "Tarnauceanu p. 151 n. 2: Latin work redacted probably 1714-1716 (1714, 16); first published in Manuscriptum 1976 and 1977."),
    date("row-elementa-text", "| Micu and Șincai, *Elementa* | Romanian with Latin | constructed |", "elementa", "text_date_min", 1780),
    date("row-elementa-print", "| Micu and Șincai, *Elementa* | Romanian with Latin | constructed |", "elementa", "first_print", 1780),
    src("row-wolf", "| Andreas Wolf | German, quoting Romanian | heard |", "wolf1805", "pp. VII-VIII, 179",
        "Preface pp. VII-VIII: stays from 1780; last stay ended February 1797, so the book was written 1797-1805 (1797 to 1805). Encounter in the first days of his residence (event of 1780)."),
    date("row-wolf-print", "| Andreas Wolf | German, quoting Romanian | heard |", "wolf", "first_print", 1805),
    # Nicholas
    src("nicholas-date", "Nicholas, bishop of Modruš, wrote *De bellis Gothorum* in 1472–73", "manea2005", "pp. 110, 130",
        "Read p. 110 ('oko 1473', about 1473) and the Latin appendix p. 130 (Mercati's transcription); 'first book' as in Manea-Grgin p. 110. English rendering is ours.",
        "et cum ignotis congressi, dum linguae explorant comercium, an Romane loqui norint interrogant"),
    src("nicholas-date-sp", "Nicholas, bishop of Modruš, wrote *De bellis Gothorum* in 1472–73", "spoljaric2019", "abstract",
        "OpenAlex abstract: 'written in 1472-73 by Nicholas of Modrus' (1472, 73).", depth="abstract"),
    src("nicholas-transmission", "The text survives in a fifteenth-century paper codex in Rome", "bogrea1923", "pp. 369-370",
        "Read the scan of both pages: Bogrea cites Sabbadini, Atene e Roma XVIII (1915) pp. 83-85; calls the 'Codex Corsinianus 43,E,3' (sec. XV, fifteenth century) 'inedit'; passage at f. 1v; Nicholas sent to Hungary 1463 by Pius II and saw Vlad as prisoner. Reprinted in 1923. Two transcriptions compared: Bogrea p. 370 and Manea-Grgin p. 130.",
        "este extras din cartaceul inedit „Codex Corsinianus 43,E,3“ (sec. XV)"),
    src("nicholas-manea130", "The text survives in a fifteenth-century paper codex in Rome", "manea2005", "p. 130",
        "Manea-Grgin p. 130 reproduces Mercati's text with 'Mysorum lingua, quae Illyrica est'."),
    other("nicholas-scope", "interpretation", "By the 1470s, then, an outside observer",
          "Inference from the Latin wording, written 1472-73: the 1470s is the decade of composition."),
    # Vrancic
    src("vrancic-context", "raised in Transylvania by his uncle the bishop", "vrancic1944", "pp. III, IV, VI",
        "Eperjessy p. III: educated in Transylvania by his uncle Ioannes Statilius, bishop; p. VI: began the work in 1538 or the next year and added the third book later; p. IV: died 15 June 1573.",
        "Wrancius, cum hoc opusculum a. 1538. vel proximo scribere aggressus est, tantum duos libros"),
    src("vrancic-holban", "raised in Transylvania by his uncle the bishop", "holban1968", "p. 395",
        "Read the Internet Archive text of vol. 1 p. 395: in July 1549 he did not yet consider the description finished.",
        "aflăm că în iulie 1549 el nu considera încă descrierea sa ca terminată"),
    src("vrancic-szalay120", "raised in Transylvania by his uncle the bishop", "vrancic1857", "p. 120",
        "Szalay p. 120: 'Multa enim propriis oculis sum consequutus, utpote diu in Transsylvania versatus'."),
    src("vrancic-question", "The question appears as one of two proofs of Roman origin", "vrancic1857", "pp. 126, 134-135",
        "Read Szalay pp. 134-135 (passage spans the page break; 'duo referam', two proofs; one of two) and p. 126 ('qui se Romanos nominant').",
        "interrogantes quempiam, an sciret Valacchice: scisne, inquiunt Romane? et an Valacchus esset: num Romanus sit? quaerunt"),
    src("vrancic-kovachich", "The passage belongs to the second part of the third book", "kovachich1798", "pp. 82, 89, 98",
        "Inspected Kovachich vol. 2 (1798) on the Internet Archive: fragment XIII from p. 82 (contents list), 'qui se Romanos nominant' on p. 89 and the question on p. 98 (page images). Second volume; the section was first printed here.",
        "Interrogantes quempiam, an sciret Valachice, scisne? inquiunt, Romane, & an Valachus esset? num Romanus sit? quaerunt."),
    src("vrancic-draft", "The passage belongs to the second part of the third book", "vrancic1944", "pp. VI, 38",
        "Eperjessy p. VI: sections 86-182 of book III (the second part of the third book) never revised ('crudo stilo primum composita est'); the passage is section 87 on p. 38."),
    # Della Valle
    src("dv-journey", "Francesco della Valle of Padua served Alvise Gritti", "dellavalle1857", "pp. 12-13, 21-23",
        "Read the scans of pp. 22-23 (self-name Romei and the question) and p. 23 (monks); pp. 21-22 the 1532 departure; pp. 12-13 Nagy on the Marciana manuscript; printed 1857. The print runs 'modo' and 'sti' together ('modosti').",
        "si dimandono in lingva loro Romei perche dicono esser venuti anticamj da Roma ad habitar in quel paese, et se alcuno dimanda se sano parlar in la lor lingva valacca dicono a questo modosti Rominest', che vol dire, sai tu Romano"),
    src("dv-holban", "Holban already noted that Della Valle wrote the narrative", "holban1968", "pp. 317-318",
        "Read vol. 1 pp. 317-318: heading gives his death as after 1545 ('după 1545'); more than ten years later at Dandolo's request, three copies; later a corrected and amplified version for Pisani; only a seventeenth-century copy survives.",
        "Din toate aceste manuscrise nu a rămas decît o copie din secolul al XVII-lea, făcută după acest ultim text."),
    src("dv-dedication", "Holban already noted that Della Valle wrote the narrative", "dellavalle1857", "pp. 13-14",
        "Read the dedication pp. 13-14: Dandolo 'di felice memoria'; first copy sent 'fin a Trento' while he was orator at the council; the fourth emended for Pisani. First version by 1563 inferred from Gullino's dates.",
        "quando la mandai a quel Clarsmo et Illmo Procurator di bona memoria fin a Trento, al tempo ch'era Orator di questa Sesma Repca nel santo concilio"),
    src("dv-gullino", "Holban already noted that Della Valle wrote the narrative", "gullino1986", "Dandolo entry, Trent mission and death",
        "Read the DBI entry: arrived at Trent 24 April 1562 and stayed to the end of the council (1563); died at Venice 29 July 1570 (July 1570).",
        "morì a Venezia il 29 luglio 1570"),
    src("dv-pop-table", "Holban already noted that Della Valle wrote the narrative", "pop2000", "p. 48",
        "Read Pop's table (p. 48): 'Francesco della Valle (? - 1545)', 'Travelogue 1532;1534'. Holban's 'after 1545' is the likely source; the dedication shows the author alive after 1570."),
    comp("dv-7", "This is the first rendering of the question in Romanian words among the 7 witnesses", "/n_witnesses", 7, "witnesses in the set"),
    other("dv-first", "interpretation", "This is the first rendering of the question in Romanian words among the 7 witnesses",
          "'First' means first in the set to give the question in Romanian words (Nicholas and Vrancic give only Latin)."),
    comp("dv-38", "It is a generalization in a recension made at least 38 years", "/dellavalle_journey_to_recension_min_years", 38,
         "minimum years from the 1532 journey to the surviving recension (after 1570)"),
    # Costin
    src("costin-question", "Costin's *De neamul moldovenilor* is the first witness", "giurescu1914", "p. 48",
        "Page image sources/giurescu1914/giurescu1914-p048.png, lines 1-19 and apparatus: 'Rumân LGI' at lines 16 and 24 (three manuscripts L, G, I). 'First' means first in the set to quote the question as evidence about the writer's own people.",
        "Că săvai ne răspundem acmu Moldoveni, iară nu întrebăm: ştii moldoveneşte? ce: ştii româneşte? adecă râmleneşte."),
    src("costin-giurescu", "Two datings stand against each other.", "giurescu1914", "pp. XIII, XVII, XLI, XLVI, L-LI",
        "Page images in sources/giurescu1914/: p. XLI (signature as former logofat and the weakened-age passage judged inauthentic; death in 1691), p. XLVI (rejects the writing after the return from Poland, 1686-91), pp. L-LI ('cartea dintâi', first book; 1673-74: 1673, 74; Kogalniceanu 1852), pp. XIII and XVII (oldest known copy 25 July 1713). Two datings. Wolf a century later (about 1780). Costin sets the old general name above a regional one.",
        "Alcătuirea cărţii De neamul Moldovenilor trebue pusă, cred, prin anii 1673—74."),
    src("costin-cartojan", "Two datings stand against each other.", "cartojan1980", "pp. 298-299",
        "Read the Internet Archive text pp. 298-299: Italian bishop identified by Panaitescu as Vito Pilluzo, bishop of Buzau only in 1679, so written after the return from Polish exile, after 1686; signature 'carele am fost logofăt mare în Moldova': great logofat in 1677, removed early 1678, restored, lost in 1684, so after 1678 and very probably after 1684; aged 52 in 1686; 'pînă la această vîrstă acum şi slăbită'.",
        "dovedesc cá opera a fost scrisă după întoarcerea din exilul polon, adică după 1686"),
    src("costin-armbruster", "Two datings stand against each other.", "armbruster2012", "p. 182 and n. 129",
        "Read p. 182 of the 2012 edition (Internet Archive text): 'la bătrânețe, Miron Costin a reușit să redacteze scrierea despre originea neamului său', n. 129 citing Panaitescu's Opere pp. 403-408 (not inspected).",
        "la bátránete, Miron Costin a reuşit să redacteze scrierea despre originea neamului său"),
    # Cantemir
    src("cantemir-dating", "Cantemir, prince of Moldavia, repeats the argument", "tarnauceanu2019", "p. 151 n. 2",
        "Read n. 2 p. 151: redacted 'se pare' in 1714-1716 (1714, 16); first published as feuilleton in Manuscriptum 1976 and 1977.",
        "redactată, se pare, în perioada 1714–1716"),
    other("cantemir-locators", "definition", "Cantemir, prince of Moldavia, repeats the argument",
          "Locators of the Manuscriptum 1976 edition cited in prose (fol. 152v; pp. 23-24; editor's note p. 23). Labels only: the edition is cited but not bound as a source claim because it is not reachable for independent review."),
    other("cantemir-scope", "interpretation", "Cantemir adds the explicit addressee",
          "Cantemir repeats Costin's contrast; a second observation is not shown. Printed in 1976, after the nineteenth-century debates."),
    date("cantemir-1976", "The text reached print in 1976", "cantemir", "first_print", 1976),
    # Elementa
    other("elementa-locators", "definition", "The first printed grammar of Romanian",
          "Locators of Pavel 2018 cited in prose (pp. 30, 1437, 1439) and the anthology's descriptions (first printed grammar; fifth dialogue; first line; first edition). Labels only: the anthology is cited but not bound as a source claim because it is not reachable for independent review."),
    date("elementa-1780", "appeared at Vienna in 1780", "elementa", "first_print", 1780),
    src("elementa-1805", "The first printed grammar of Romanian", "sincai1805", "p. 108",
        "Read the scan of the 1805 edition p. 108: 'Shtíi Domniea taá Românéſte ?' and 'Callesne Dominatio tua Daco-Romanice ?' (lowercase tua; the 1780 print has Tua); edition of 1805.",
        "Shtíi Domniea taá Românéſte ? Callesne Dominatio tua Daco-Romanice ?"),
    src("elementa-1780-scan", "The first printed grammar of Romanian", "micu1780", "p. 98",
        "Read the BCU Cluj DSpace scan (PDF page 109 = p. 98): heading 'ACINCEA VORBIRE / V. DIALOGUS' (fifth dialogue), 'Un nermernic intreaba delá un cetatián unde ſede cutáre', first line 'Scii Domniea taa Romaneſce ?', Latin 'Callesne Dominatio Tua Daco-Romanice ?', answer 'Sciu, quaci ? ſáu dora ái ávere cevá deá mi poruncire ?'. Printed 1780; first edition.",
        "Scii Domniea taa Romaneſce ? Callesne Dominatio Tua Daco-Romanice ? Sciu, quaci ? ſáu dora ái ávere cevá deá mi poruncire ?"),
    other("elementa-scope", "interpretation", "The dialogue records no encounter.",
          "The two Transylvanian scholars are Micu and Sincai; the reading of their intent is an inference from the dialogue's setting."),
    # Wolf
    src("wolf-residence", "Wolf's preface states that, as a physician", "wolf1805", "pp. VII-VIII, 179",
        "Read the preface pp. VII-VIII: three whole years from 1780 to the end of 1782; then in the last Austro-Russian-Turkish war 1788; 1794; from 1795 to February 1797; speaks, reads and writes Romanian. p. 179: first days of his stay. Only heard witness; two names treated as one language.",
        "erstens drei ganzer Jahre (von 1780 bis zu Ende des J. 1782)"),
    # Context
    src("ctx-veress", CONTEXT, "veress1914", "pp. 242-243",
        "Read the Internet Archive text: No. 203, 'Radnot, 16. Decembris 1534', Tranquillus Andronicus to Joannes Tarnowski (p. 242); p. 243: 'nunc se Romanos vocant'. Three context texts.",
        "brevi quasi in unum corpus coaluerunt et nunc se Romanos vocant ; sed nihil Romani habent, praeter linguam"),
    src("ctx-holban", CONTEXT, "holban1968", "pp. 243-244",
        "Read vol. 1 pp. 243-244: copy presented late (1578) to Albert Laski; declared date 16 December 1534; contains a fragment inspired by Vrancic's unpublished De situ, not available in 1534; printed in full in Történelmi Tár 1903.",
        "Data declarată a „epistolei” e 16 decembrie 1534. Ea conţine însă un fragment inspirat din lucrarea inedită a lui Verancsics: de Situ"),
    src("ctx-picot", CONTEXT, "picot1878", "pp. XI, XIV-XV, 12",
        "Read Picot p. XI (not before 1643, probably dead before 1650), pp. XIV-XV (Kogalniceanu's copy carries compilers' additions), and the Cyrillic text p. 12, transliterated by us.",
        "мѫкарѫ кѫ дела Рѫм не трацем"),
    src("ctx-maiorescu", CONTEXT, "maiorescu1866", "Prefață, first paragraph",
        "Read the Library of Congress scan text: first sentence of the preface; title page Iassi 1866.",
        "In Iassi s'a formatu o Societate literară, „Junimea\", pentru a cărei scopuri era neapărat de trebuinţă a se stabili o ortografie a limbei rumăne."),
    # Counts (one claim per numeral, sentence-bound)
    comp("c-n", "Of the 7 witnesses, 5 give the question", "/n_witnesses", 7, "witnesses in the set"),
    comp("c-rw", "Of the 7 witnesses, 5 give the question", "/in_romanian_words", 5, "witnesses in Romanian words"),
    comp("c-lat", "Of the 7 witnesses, 5 give the question", "/latin_only", 2, "witnesses in Latin only"),
    comp("c-out", "They split into 4 outsiders", "/outsiders", 4, "outsider witnesses"),
    comp("c-in", "They split into 4 outsiders", "/insiders", 3, "insider witnesses"),
    comp("c-rep", "By remove, 5 are reported", "/by_remove/reported", 5, "reported witnesses"),
    comp("c-heard", "By remove, 5 are reported", "/by_remove/heard", 1, "heard witnesses"),
    comp("c-con", "By remove, 5 are reported", "/by_remove/constructed", 1, "constructed witnesses"),
    comp("c-latin", "The language of report is Latin in 3 cases", "/by_report_language/Latin", 3, "witnesses reported in Latin"),
    comp("c-rom", "The language of report is Latin in 3 cases", "/by_report_language/Romanian", 2, "witnesses reported in Romanian"),
    comp("c-it", "The language of report is Latin in 3 cases", "/by_report_language/Italian", 1, "witnesses reported in Italian"),
    comp("c-de", "The language of report is Latin in 3 cases", "/by_report_language/German", 1, "witnesses reported in German"),
    comp("g-century", "In this set, 4 witnesses were first printed at least 161 years", "/n_gap_at_least_century_certain", 4, "witnesses whose lower gap bound is at least 100 years"),
    comp("g-161", "In this set, 4 witnesses were first printed at least 161 years", "/print_gap_years/costin/min", 161, "smallest lower gap bound among those 4"),
    comp("g-442", "In this set, 4 witnesses were first printed at least 161 years", "/print_gap_years/nicholas/min", 442, "lower gap bound for Nicholas"),
    comp("g-443", "In this set, 4 witnesses were first printed at least 161 years", "/print_gap_years/nicholas/max", 443, "upper gap bound for Nicholas"),
    other("g-first", "definition", "In this set, 4 witnesses were first printed at least 161 years",
          "'First printed' and 'first printing' mean the earliest printing established by the sources inspected (Kovachich 1798 for Vrancic; Sabbadini's 1915 extract for Nicholas)."),
    comp("g-287", "Della Valle's surviving recension was printed at most 287 years", "/print_gap_years/dellavalle/max", 287, "upper gap bound for Della Valle"),
    comp("g-decade", "The other 2 reached print within 8 years", "/n_gap_at_most_decade", 2, "witnesses printed within 10 years of writing"),
    comp("g-8", "The other 2 reached print within 8 years", "/print_gap_years/wolf/max", 8, "upper gap bound for Wolf"),
    comp("g-25", "The other 2 reached print within 8 years", "/wolf_event_to_print_years", 25, "years from Wolf's encounter to printing"),
    comp("g-1780b", "The other 2 reached print within 8 years", "/dates/elementa/first_print", 1780, "first print of the Elementa"),
    comp("g-1780", "The earliest first printing in the set is 1780", "/earliest_first_print", 1780, "earliest first-print year"),
    comp("g-1798", "The earliest first printing in the set is 1780", "/first_prints_sorted/1", 1798, "second earliest first-print year (Vrancic)"),
    other("g-first2", "definition", "The earliest first printing in the set is 1780", "'First printing' as defined above."),
    comp("g-38", "Della Valle's surviving recension is at least 38 years later", "/dellavalle_journey_to_recension_min_years", 38, "minimum years from journey to surviving recension"),
    # Corrections
    src("corr-bogrea", CORR, "bogrea1923", "p. 369",
        "Bogrea p. 369 cites Sabbadini 1915; Bogrea reprinted the passage in 1923."),
    other("corr-list", "interpretation", CORR,
          "Six corrections, each argued above (first printed dates as established in the catalogue): Della Valle not a record of 1532, surviving text after July 1570, Pop's 1545 from Holban's 'after 1545'; Nicholas 1472-73 (1472, 73) printed in extract 1915 and by Bogrea 1923; Vrancic unrevised and in print by 1798 (Kovachich); Cantemir unavailable to nineteenth-century readers; Junimea 1866 orthography; Costin usually dated 1686-91 (1686, 91; Cartojan) against Giurescu's 1673-74 (1673, 74)."),
    src("corr-pop", CORR, "pop2000", "p. 48", "Pop's table p. 48 gives Della Valle as '(? - 1545)'; Holban 1968 p. 317 has 'după 1545', after 1545."),
    # When and why
    src("why-debate", "The question appears in the record in the 1470s", "pop2000", "p. 40",
        "Pop p. 40: by 1500 the Italians already had a tradition on the Roman origin of the Romanians (Poggio, Biondo, Piccolomini, Nicholas of Modrus), the fifteenth-century debate. The 1470s is the decade of Nicholas's text (1472-73). Costin and Cantemir argue the true general name is the Roman one."),
    other("why-conditions", "interpretation", "The conditions of its being asked are visible in the same texts.",
          "First condition: the general self-name rendered with Roma-family words (Romanus, Romei, Român/Rumân, rumenește) in the texts quoted, alongside regional names (Moldoveni in Costin p. 48; moldovenește in Wolf p. 179). Second condition: encounters with strangers (cum ignotis congressi; alienigena; nemernic; Wolf as newcomer)."),
    other("why-did", "interpretation", "What the question did follows from those two conditions.",
          "Inference from the witnesses: the two conditions above; Wolf's interlocutors called the two names one language (p. 179)."),
    other("why-boia", "interpretation", "Boia's argument that origin claims were reshaped",
          "Boia 2001 cited for its well-known thesis (identity verified, text not inspected). The nineteenth-century projects are Boia's subject."),
    comp("boia-7", "Of the 7 texts, most were written long before any national state", "/n_witnesses", 7, "witnesses in the set"),
    comp("boia-1780", "Of the 7 texts, most were written long before any national state", "/earliest_first_print", 1780, "earliest first-print year"),
    date("boia-1976", "Of the 7 texts, most were written long before any national state", "cantemir", "first_print", 1976),
    # Side questions
    src("byz-1", "*Who first called the eastern Romans \"Byzantines\"?*", "theodoropoulos2021", "pp. 25, 40",
        "Read the article: p. 25 abstract (the 678 Sacra of Constantine IV; most usages describe individuals from Constantinople; Wolf credited with coining 'Byzantine' in the sixteenth century); p. 40 ('a descriptor of individuals who were culturally Easterners'; Wolf built on 'the empire of Constantinople' and 'the empire of Byzantium'; for him 'the empire of the Greeks'). No single first user: inference from the article's account of earlier usage.",
        "Hieronymus Wolf, who is thought to have coined the modern meaning of the term, did not use the term ‘Byzantine’ having in mind the distinction between Eastern and Western Romans."),
    src("byz-2", "*Who first called the eastern Romans \"Byzantines\"?*", "theodoropoulos2021", "p. 40",
        "p. 40: the empire was for Wolf 'the empire of the Greeks'; built on 'the empire of Constantinople'. Answers the question who first used the term: no single first user."),
    src("rhom-1", "*Did România take its name from Rhomania?*", "stouraitis2017", "p. 73",
        "Read p. 73: 'The term Rhomaiōn politeia – like the terms Rhomaiōn archê, Rhomaiōn basileia or Romania – was bound to the vision of a territorial empire'. The 1470s and the single-word state name refer to the texts in the catalogue.",
        "The term Rhomaiōn politeia – like the terms Rhomaiōn archê, Rhomaiōn basileia or Romania – was bound to the vision of a territorial empire sine fine"),
    other("jun-1", "interpretation", "*Did Junimea found the language around 1860?*",
          "Restates the Maiorescu 1866 preface and the catalogue from the 1470s (Nicholas 1472-73); 1860 is the date in the question as posed."),
    other("data-2", "definition", "The frozen witness table, the counting code", "Two volumes of 1805 (Wolf; Sincai's Elementa) and two of 1914 (Giurescu; Veress) are listed."),
    other("data-1", "definition", "The frozen witness table, the counting code",
          "Lists the editions inspected: Kovachich 1798, Armbruster 2012 (p. 182), Elementa 1780, Cartojan (pp. 298-299), Vrancic and Della Valle 1857, Giurescu 1914, Bogrea 1923, Wolf 1805, Sincai 1805, Veress 1914, Picot 1878, Maiorescu 1866, Eperjessy 1944, Manuscriptum 1976, Holban 1968, Pavel 2018."),
]


CITE = re.compile(r"\[[^\]]*@[^\]]*\]")
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z*\"(\[])")


def split_sentences(para: str) -> list[str]:
    cites: list[str] = []

    def mask(m):
        cites.append(m.group(0))
        return f"\x00{len(cites) - 1}\x00"

    masked = CITE.sub(mask, para)
    return [re.sub(r"\x00(\d+)\x00", lambda m: cites[int(m.group(1))], s) for s in SENT.split(masked)]


def paragraph(md: str, needle: str) -> str:
    hits = [ln for ln in md.split("\n") if needle in ln]
    if len(hits) != 1:
        raise SystemExit(f"needle matches {len(hits)} paragraphs: {needle!r}")
    return hits[0].strip()


def sentence(md: str, needle: str) -> str:
    para = paragraph(md, needle)
    if para.startswith("|"):
        return para
    hits = [s for s in split_sentences(para) if needle in s]
    if len(hits) != 1:
        raise SystemExit(f"needle matches {len(hits)} sentences: {needle!r}")
    return hits[0]


def main() -> int:
    md = (ROOT / "paper" / "PAPER.md").read_text(encoding="utf-8")
    claims = []
    for spec in SPECS:
        c = dict(spec)
        c["passage"] = sentence(md, c.pop("sent")) if "sent" in c else paragraph(md, c.pop("para"))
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
