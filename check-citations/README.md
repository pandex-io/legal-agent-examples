# Check the citations in a brief

`check_citations.py` finds the citations in a text file and checks each against the official texts through the Pandex API:

- case citations: ECLIs (`ECLI:NL:HR:2019:1734`) and EU case numbers (`C-131/12`)
- article citations: `Article 17 GDPR`, `§ 823 BGB`, `art. 6:162 BW`, `article 1382 Code civil`, `Article 17 of Regulation (EU) 2016/679`

| Status | Meaning |
|---|---|
| `ok` | The decision, or the article in that law, is held |
| `missing` | No such decision, or the law has no such article |
| `changed` | The article's wording changed after `--as-of` (the brief's date) |
| `not-held` | No wording of the article is held for `--as-of`; the earliest held is later |
| `repealed` | The article is no longer in force |

```bash
pip install -r requirements.txt
export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
python check_citations.py sample_brief.txt --as-of 2015-06-01
```

```
ok        C-131/12
          Judgment of the Court (Grand Chamber), 13 May 2014. Google Spain SL and Google Inc. v Agen (eu.caselaw:62012CJ0131), 2014-05-13
changed   article 1382 Code civil
          Code civil (fr.dila_legi:LEGITEXT000006070721), art_1382 has new wording from 2016-10-01
ok        art. 6:162 BW
          Burgerlijk Wetboek Boek 6 (nl.bwb:BWBR0005289), art_162 in force since 2002-04-12
missing   § 9999 BGB
          Bürgerliches Gesetzbuch (de.gii:BJNR001950896) has no article 9999
missing   C-999/99
          No document found for "C-999/99". Use search to find it, or pass an id from a search result.

10 citations, 6 to look at
```

The script exits with 1 when any citation needs a look, so it can run in CI or a pre-filing check. The patterns in `CITATION` are deliberately simple; extend them for the citation styles you use. Pandex resolves the citation itself, so a new pattern needs no other change.
