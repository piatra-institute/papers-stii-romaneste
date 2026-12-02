# Editorial record

## Contribution

A dated and located catalogue of the 7 texts, from Nicholas of Modruš (1472-73) to Andreas Wolf (1805), that record the question about knowing the language, with each witness's remove from the speakers and the interval between writing and first printing, computed as bounds from a frozen table. Armbruster and Holban already assemble these testimonies; the paper isolates the line of the question itself, dates Della Valle's surviving recension after July 1570, and traces Pop's "?-1545" to Holban's "after 1545".

## Strongest rival

The emblem is a nineteenth-century construction (Boia). The paper accepts this for the emblem's reception and printing, and rejects it for the practice, on the strength of Wolf's first-person report and the fifteenth- and sixteenth-century outsiders.

## Reverse outline

1. Opening case (Wolf); the question; the set of 7 texts and the claim; prior work and what is added.
2. Definitions: witness (question only), remove, dates as intervals, conditions of possibility.
3. Catalogue table and seven entries with quotation, locator and scope.
4. Context outside the catalogue: Andronico, Ureche, Maiorescu.
5. Counts over the set, with gaps as bounds.
6. Corrections; Costin's dating left contested.
7. When and why the question appears; what it did.
8. Side questions: Byzantine, Rhomania, Junimea.

## Revision round 1 (referee: Gemini 4 Hydrogen)

| Finding | Severity | Fix |
|---|---|---|
| F1 Vrančić first printing | blocker | Inspected Kovachich 1798 vol. 2 on the Internet Archive (contents p. 82; page images pp. 89, 98). Coded first print 1798; writing interval 1538-1573 (begun 1538 or next year; unfinished July 1549 per Holban p. 395; death June 1573 per Eperjessy p. IV). Added kovachich1798. |
| F2 inclusion and generalization | blocker | Catalogue restricted to texts recording the language question (7 rows). Self-name column and counts removed; Andronico, Ureche, Maiorescu moved to a context section. Abstract and introduction state that all counts describe this set; general claims about survival and printing removed. |
| F3 Andronico | major | Inspected Veress 1914 No. 203 pp. 242-243 (dated Radnot, 16 December 1534; "nunc se Romanos vocant") and Holban 1968 pp. 243-244 (copy of 1578; passage drawn from Vrančić's De situ; first printed 1903). Reported as context, with the dependence on Vrančić. |
| F4 Costin dating | major | Both datings presented: Giurescu 1673-74 against Costin's old age (Armbruster 2012 p. 181 n. 129, following Panaitescu's 1958 edition, pp. 403-408 not inspected). "Corrects the usual dating" removed; coded as interval 1673-1691. |
| F5 contradiction on regional names | major | Rewritten: speakers also used regional names (Moldoveni in Costin, moldovenește in Wolf); foreigners used exonyms. |
| F6 bounds | major | CSV now has text_date_min/max with open bounds; catalogue.py reports gap_min/gap_max. Prose gives Nicholas 442 to 443, Della Valle at most 287, lower bound 161 for the 4 century-plus cases, Wolf within 8. |
| F7 literature and novelty | major | Added and engaged Holban 1968, Veress 1914, Kovachich 1798, Panaitescu 1958 (identity), Armbruster 2012 (p. 181 read; otherwise cited for scope). Novelty restated as isolating the question's lineage and fixing Della Valle's recension date. Picot's limits stated for Ureche. Isopescu 1929 not added: identity could not be verified in the time available and the argument does not need it. |
| F8 prose | minor | Removed "The claim defended is the following", the corrections signpost and the after-the-fact disclaimer paragraph; scope is stated in the introduction and abstract; repeated "cannot show" sentences rewritten. |
| F9 citations | minor | Vrančić quotation without the inserted comma, pp. 134-135; Della Valle pp. 13-60; Bogrea vol. 2, no. 4-5 (cover of the BJT scan); Manea-Grgin vol. 24, no. 28; Stouraitis as issue 5; Theodoropoulos locator for the "descriptor of individuals" phrase moved to p. 40. |
| Date | owner | Front matter and metadata set to December 2026. |

## Closure round 1 (Gemini 4)

| Item | Fix |
|---|---|
| Row claims citing one source for several facts | Split by fact: Nicholas (Špoljarić date, Bogrea 1915 extract), Vrančić (Kovachich 1798, Eperjessy 1538 and 1573), Della Valle (Nagy text and 1857, Gullino 1570), Costin (Giurescu, Cartojan), Cantemir (Tărnăuceanu); Elementa dates bound to the frozen table. |
| Not checkable claims | Giurescu page images added under `sources/giurescu1914/` with a README; Manuscriptum 1976 and Pavel 2018 claims removed from claims.yaml, their dates bound as computations from the table and their locators as labels. |
| F4 Costin | Cartojan pp. 298-299 reasons given (bishop appointed 1679, logofăt signature, age); 1686-91 presented as prevailing; Panaitescu stated as not inspected; interval kept. |
| F7 Armbruster | Removed from the prior-work and debate sentences; kept only for p. 181 and n. 129. |
| Minors | German count bound; 7 and 1780 in the introduction and the Boia paragraph bound as computations; editors sentence corrected (Kovachich 1798 for Vrančić, Kogălniceanu for Costin); em-dash removed; sources.md pp. 13-60; Giurescu and Panaitescu cited as editors; audit now counts occurrences per sentence and computation passages are single sentences. |

## Closure round 2 (Gemini 4)

| Item | Fix |
|---|---|
| Locators | Armbruster p. 182 (not 181) and named in prior work at that depth; Giurescu 25 July 1713 copy at pp. XIII and XVII (images replaced); Pop's fifteenth-century debate at p. 40. |
| Elementa | 1805 transcribed exactly ("Shtíi Domniea taá Românéſte ?", lowercase tua); 1780 print inspected on BCU Cluj DSpace (p. 98) and cited directly. |
| Counts and provenance | "six points" in Corrections; sources.md gives the exact URLs and retrieval date of the Manuscriptum and Pavel PDFs, which the author read and the reviewer could not reach; Panaitescu still disclosed as not inspected. |

## Decisions

- The seed draft was treated as leads only.
- *România* as a state name is answered from its absence in the texts used, since no primary for 1866 was inspected.
- Numbers in prose are bound; `scripts/audit_numerals.py` reports 0 unbound tokens.
