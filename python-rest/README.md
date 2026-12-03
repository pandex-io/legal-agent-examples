# Pandex over plain REST (Python)

Three calls most legal tools need, with no LLM in between:

1. **Search** legislation and court decisions (`POST /v1/search`).
2. **Read an article as it stood on a date**, with the periods of all its versions (`POST /v1/document` with `at` and `history`).
3. **Follow citations**: what cites Article 17 GDPR, leading ones first, then read the citing paragraph (`POST /v1/citations`).

```bash
pip install -r requirements.txt
export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
python pandex_rest.py
```

Part of the output:

```
== article 1382 of the French Code civil on 2015-01-01
Code civil (fr.dila_legi:LEGITEXT000006070721), art_1382
in force 1804-03-21 to 2016-10-01:
Tout fait quelconque de l'homme, qui cause à autrui un dommage, oblige celui par la faute duquel il est arrivé à le réparer.
versions: [['1804-03-21', '2016-10-01'], ['2016-10-01', None]]
```

Every endpoint also takes `?format=text`, which returns the answer written for a model to read, as the MCP tools give it. Full reference: [docs.pandex.io](https://docs.pandex.io) and [/openapi.json](https://api.pandex.io/openapi.json).
