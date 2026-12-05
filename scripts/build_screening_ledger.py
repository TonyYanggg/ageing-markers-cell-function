"""Join screening decisions to all archived citations and reconcile progress counts."""

import csv
import json
from collections import Counter

from build_screening_queue import ROOT


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    results = ROOT / "results"
    citations = read_csv(results / "prioritized-screening.csv")
    decisions = read_csv(results / "eligibility-decisions.csv")
    by_id = {row["record_id"]: row for row in decisions}
    citation_ids = {row["record_id"] for row in citations}
    if len(by_id) != len(decisions) or len(citation_ids) != len(citations):
        raise ValueError("Duplicate record IDs in input")
    aliases = {}
    conflicts = set()
    resolved_families = {}
    for group in read_csv(results / "duplicate-adjudication.csv"):
        members = group["record_ids"].split(";")
        if not set(members) <= citation_ids:
            raise ValueError(f"Duplicate group references a missing citation: {group['doi']}")
        if group["decision"] == "identifier_alias":
            preferred = group["preferred_id"]
            if preferred not in members:
                raise ValueError(f"Missing canonical record for {group['doi']}")
            aliases.update((key, preferred) for key in members if key != preferred)
        elif group["decision"] in {"same_publication_family", "same_patent_family"}:
            preferred = group["preferred_id"]
            if preferred not in members:
                raise ValueError(f"Missing canonical record for {group['doi']}")
            resolved_families.update((key, preferred) for key in members)
        else:
            conflicts.update(members)

    stage_counts = Counter()
    with (results / "screening-ledger.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        fields = ["record_id", "canonical_id", "title", "search_ids", "abstract_available",
                  "priority", "progress_status", "review_stage", "decision", "reason", "source",
                  "prior_cord_triage", "human_signoff"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for citation in citations:
            key = citation["record_id"]
            decision = by_id.get(key, {})
            if key in aliases:
                stage = "identifier_alias"
            elif key in resolved_families:
                stage = "study_family_linked" if key != resolved_families[key] else "study_family_canonical"
            elif key in conflicts:
                stage = "duplicate_resolution_pending"
            elif decision:
                stage = "record_assessed_" + decision["review_stage"]
            elif citation["prior_screen_action"]:
                stage = "cord_triage_only"
            else:
                stage = "screening_pending"
            stage_counts[stage] += 1
            writer.writerow({
                **{k: citation[k] for k in ("record_id", "title", "search_ids",
                                           "abstract_available", "priority")},
                "canonical_id": aliases.get(key, resolved_families.get(key, key)), "progress_status": stage,
                "review_stage": decision.get("review_stage", ""),
                "decision": decision.get("decision", ""), "reason": decision.get("reason", ""),
                "source": decision.get("source", ""),
                "prior_cord_triage": citation["prior_screen_action"],
                "human_signoff": decision.get("human_signoff") or "pending",
            })

    raw_hits = sum(int(r["records_retrieved"]) for r in read_csv(ROOT / "data/searches.csv")
                   if r["status"] == "verified_archive")
    assert sum(stage_counts.values()) == len(citations)
    summary = {
        "status": "screening_in_progress",
        "database_query_hits": raw_hits,
        "records_in_screening_queue": len(citations),
        "with_local_abstract": sum(r["abstract_available"] == "True" for r in citations),
        "records_with_explicit_decision": len(set(by_id) & citation_ids),
        "supplementary_records_with_decision": sorted(set(by_id) - citation_ids),
        "records_after_identifier_aliases": len(citations) - len(aliases),
        "mutually_exclusive_stage_counts": dict(sorted(stage_counts.items())),
    }
    (results / "screening-progress.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        "# Screening flow and reconciliation",
        "",
        "Counts describe review progress. All source records remain available.",
        "",
        "```mermaid", "flowchart TD",
        f'    A["Archived database query hits: {raw_hits:,}"] --> B["Citations after initial identifier matching: {len(citations):,}"]',
    ]
    for index, (label, count) in enumerate(sorted(stage_counts.items()), 1):
        lines.append(f'    B --> S{index}["{label.replace("_", " ").capitalize()}: {count:,}"]')
    lines += [
        "```", "",
        f"Working citation count after exact identifier aliases: {len(citations) - len(aliases):,}.",
        "Study-family reconciliation and final human decisions are still open.",
        "",
    ]
    (results / "screening-flow.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
