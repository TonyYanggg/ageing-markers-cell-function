"""Prioritize archived citations for eligibility review without excluding records."""

import csv
import json
import re
from collections import Counter

from build_screening_queue import ROOT

CORD = r"cord blood|cord(?:al)? plasma|f[oe]etal plasma|neonatal (?:serum|plasma)"
EXPOSURE = r"plasma|platelet[ -](?:lysate|releasate|rich|poor)|(?:human|donor|adult|young) serum"
CELLS = r"fibroblasts?|(?:mesenchymal|marrow)[ -](?:stromal|stem)|\b(?:MSC|HDF|BMSC)s?\b"
AGE = r"senescen|rejuvenat|epigenetic age|methylation clock|replicative aging|replicative ageing|telomere|young.{0,30}(?:old|aged)"
FUNCTION = r"population doublings?|colony.form|clonogen|cell counts?|migrat|scratch|proliferat|differentiation|\bCFU\b"


def pubmed_abstracts():
    abstracts = {}
    for folder in sorted((ROOT / "data/raw").glob("Q*/*")):
        if not (folder / "manifest.json").exists():
            continue
        for path in folder.glob("*.nbib"):
            content = path.read_text(encoding="utf-8")
            for record in content.split("\n\n"):
                pmid = re.search(r"^PMID- (\d+)", record, re.M)
                abstract = re.search(r"^AB  - (.*(?:\n {6}.*)*)", record, re.M)
                if pmid and abstract:
                    abstracts["PMID:" + pmid[1]] = " ".join(abstract[1].split())
    return abstracts


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    results = ROOT / "results"
    records = read_csv(results / "database-title-queue.csv")
    cord_screen = {r["record_id"]: r for r in read_csv(results / "cord-screen-status.csv")}
    decisions = {r["record_id"]: r for r in read_csv(results / "eligibility-decisions.csv")}
    abstracts = pubmed_abstracts()
    with (results / "cord-all-metadata.json").open(encoding="utf-8-sig") as stream:
        for row in json.load(stream)["resultList"]["result"]:
            key = ("PMID:" + row["pmid"] if row.get("pmid") else
                   "DOI:" + row["doi"].lower() if row.get("doi") else row["source"] + ":" + row["id"])
            if row.get("abstractText"):
                abstracts[key] = re.sub(r"<[^>]+>", " ", row["abstractText"])

    output = []
    counts = Counter()
    for record in records:
        key = record["record_id"]
        title = record["title"]
        abstract = abstracts.get(key, "")
        content = title + " " + abstract
        terms = {name for name, pattern in (("cord", CORD), ("blood product", EXPOSURE),
                 ("recipient", CELLS), ("ageing", AGE), ("function", FUNCTION))
                 if re.search(pattern, content, re.I)}
        if {"blood product", "recipient", "ageing", "function"} <= terms:
            priority = 1 if "cord" in terms else 2
        elif key in cord_screen:
            priority = 3
        else:
            priority = 4 if abstract else 5
        counts[priority] += 1
        previous = cord_screen.get(key, {})
        decision = decisions.get(key, {})
        output.append((priority, key, title, record["search_ids"], bool(abstract),
                       "; ".join(sorted(terms)), previous.get("review_basis", ""),
                       previous.get("provisional_action", ""), previous.get("rationale", ""),
                       decision.get("review_stage", ""), decision.get("decision", ""),
                       decision.get("reason", "")))

    with (results / "prioritized-screening.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["priority", "record_id", "title", "search_ids", "abstract_available",
                         "matched_terms", "prior_review_basis", "prior_screen_action", "prior_rationale",
                         "eligibility_stage", "eligibility_decision", "eligibility_reason"])
        writer.writerows(sorted(output))
    print(f"{len(records)} records retained. Priority counts: {dict(sorted(counts.items()))}.")
    print(f"{sum(r[4] for r in output)} records have an abstract in the local exports.")


if __name__ == "__main__":
    main()
