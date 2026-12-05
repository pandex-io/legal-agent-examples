"""Check the citations in a brief against the official texts.

Finds case citations (ECLI, EU case numbers) and article citations ("Article 17 GDPR",
"§ 823 BGB", "art. 6:162 BW", "Article 17 of Regulation (EU) 2016/679") in a text file,
resolves each through the Pandex API and reports:

  ok         the decision, or the article in that law, is held
  missing    no such decision, or the law has no such article
  changed    the article's wording changed after --as-of (the brief's date)
  not-held   no wording of the article is held for --as-of (the earliest held is later)
  repealed   the article is no longer in force

    pip install requests
    export PANDEX_API_KEY=px_...   # free key: https://www.pandex.io/key
    python check_citations.py sample_brief.txt --as-of 2015-06-01
"""

import argparse
import os
import re
import sys

import requests

API = "https://api.pandex.io/v1"

ECLI = r"ECLI:[A-Z]{2}:[A-Z0-9.]+:\d{4}:[A-Z0-9.]+"
EU_CASE = r"\b[CT]-\d{1,4}/\d{2}\b"
ARTICLE = r"(?:§|[Aa]rt(?:icle)?\.?)\s*\d+[a-z]?(?::\d+[a-z]?)?"
LAW = (
    r"(?:(?:Regulation|Directive)\s*\((?:EU|EC|EEC)\)\s*(?:No\s*)?\d+/\d+"
    r"|Code (?:civil|pénal|de commerce)"
    r"|[A-Z][A-Za-z]{0,6}[A-Z])"
)
CITATION = re.compile(rf"{ECLI}|{EU_CASE}|{ARTICLE}\s+(?:of\s+(?:the\s+)?)?{LAW}")
ARTICLE_NUMBER = re.compile(rf"^{ARTICLE}")


def find_citations(text: str) -> list[str]:
    seen = []
    for m in CITATION.finditer(text):
        cite = " ".join(m.group(0).split()).rstrip(".")
        if cite not in seen:
            seen.append(cite)
    return seen


def check(session: requests.Session, cite: str, as_of: str | None) -> tuple[str, str]:
    r = session.post(
        f"{API}/document",
        json={"id": cite, "history": True, "cases": False, "max_tokens": 200},
        timeout=60,
    )
    if r.status_code in (400, 404):  # 404: not held; 400: not understood
        return "missing", r.json().get("error", "")
    r.raise_for_status()
    doc = r.json()
    where = f"{doc['title'][:90]} ({doc['id']})"
    number = ARTICLE_NUMBER.match(cite)
    if not number:  # a decision
        return "ok", f"{where}, {doc.get('date')}"

    num = re.sub(r"^(?:§|[Aa]rt(?:icle)?\.?)\s*", "", number.group(0))
    element = (doc.get("elements") or [{}])[0]
    # "art. 6:162 BW" resolves to Book 6 of the BW, whose element is art_162.
    if element.get("element") not in (f"art_{num}", f"art_{num.split(':')[-1]}"):
        return "missing", f"{where} has no article {num}"
    wanted = element["element"]
    if element.get("valid_to"):
        return "repealed", f"{where}, {wanted} ended {element['valid_to']}"
    if as_of:
        periods = list(zip(doc.get("history", []), doc.get("history_wording", [])))
        if periods and periods[0][0][0] > as_of:
            return "not-held", f"{where}, {wanted}: earliest wording held is from {periods[0][0][0]}"
        changes = [start for (start, _), wording in periods[1:] if start > as_of and wording == "changed"]
        if changes:
            return "changed", f"{where}, {wanted} has new wording from {', '.join(changes)}"
    return "ok", f"{where}, {wanted} in force since {element.get('valid_from')}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file", help="the brief, as plain text")
    ap.add_argument("--as-of", help="the brief's date, YYYY-MM-DD: flag articles changed since")
    args = ap.parse_args()

    session = requests.Session()
    if os.environ.get("PANDEX_API_KEY"):
        session.headers["Authorization"] = f"Bearer {os.environ['PANDEX_API_KEY']}"

    text = open(args.file, encoding="utf-8").read()
    citations = find_citations(text)
    problems = 0
    for cite in citations:
        status, detail = check(session, cite, args.as_of)
        problems += status != "ok"
        print(f"{status:9} {cite}\n          {detail}")
    print(f"\n{len(citations)} citations, {problems} to look at")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
