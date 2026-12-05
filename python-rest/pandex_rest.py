"""Pandex over plain REST: search a law, read the version in force on a date, follow citations.

    pip install requests
    export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
    python pandex_rest.py
"""

import os

import requests

API = "https://api.pandex.io/v1"
session = requests.Session()
if os.environ.get("PANDEX_API_KEY"):
    session.headers["Authorization"] = f"Bearer {os.environ['PANDEX_API_KEY']}"


def call(endpoint: str, **body) -> dict:
    r = session.post(f"{API}/{endpoint}", json=body, timeout=60)
    if r.status_code != 200:
        # 400: the message says what to pass instead. 404: not held. 429: the limit is reached.
        raise RuntimeError(f"{endpoint} {r.status_code}: {r.json().get('error', r.text)}")
    return r.json()


# 1. Search: words, a question or a citation, in any language held.
print("== search: right to erasure, EU")
found = call("search", query="right to erasure personal data", jurisdiction="eu", kind="legislation", limit=3)
for hit in found["hits"]:
    print(f"- {hit['id']}#{hit['element']}  {hit['path']}")
    print(f"  {hit['url']}")

# 2. One article as it stood on a past date, with the periods of all its versions.
print("\n== article 1382 of the French Code civil on 2015-01-01")
doc = call("document", id="Code civil", element="1382", at="2015-01-01", history=True, cases=False)
article = doc["elements"][0]
print(f"{doc['title']} ({doc['id']}), {article['element']}")
print(f"in force {article['valid_from']} to {article['valid_to']}:")
print(article["text"])
print("versions:", doc["history"])

# 3. Citations: what cites Article 17 GDPR, the leading ones first.
print("\n== decisions citing Article 17 GDPR")
cites = call("citations", id="32016R0679", element="art_17", limit=5)
print(f"{cites['total']} citations in all")
for line in cites["held"]:
    print(f"- {line['date']}  {line['id']}  cited by {line['cited_by']}")
    print(f"  {line['title'][:110]}")

# 4. Follow one: read the passage of the first citing decision that cites it.
first = cites["held"][0]
print(f"\n== {first['id']}, paragraph {first['at'][0]}")
passage = call("document", id=first["id"], element=first["at"][0], max_tokens=400)
print(passage["elements"][0]["text"])
