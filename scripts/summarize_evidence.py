from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESULTS = ROOT / "results"


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def split_domains(value: str) -> list[str]:
    return [part.strip() for part in value.split(";") if part.strip()]


def main() -> int:
    RESULTS.mkdir(exist_ok=True)
    studies = read_csv("studies.csv")
    contrasts = read_csv("contrasts.csv")
    measurements = read_csv("measurements.csv")
    links = read_csv("links.csv")

    study_status = Counter(row["screen_status"] for row in studies)
    measurement_roles = Counter(row["role"] for row in measurements)
    function_strengths = Counter(
        row["function_strength"] for row in measurements if row["role"] == "function"
    )
    link_levels = Counter(row["link_level"] for row in links)
    link_relations = Counter(row["relation_class"] for row in links)
    marker_domains = Counter(
        domain for row in studies for domain in split_domains(row["marker_domains"])
    )
    function_domains = Counter(
        domain for row in studies for domain in split_domains(row["function_domains"])
    )
    independently_assessed_links = sum(
        row["link_level"] in {"L2_biological_unit_association", "L3_independent_prediction"}
        for row in links
    )

    summary = {
        "status": "pilot_only_not_final_search",
        "study_register_rows": len(studies),
        "contrast_rows": len(contrasts),
        "measurement_rows": len(measurements),
        "link_assessment_rows": len(links),
        "study_screen_status_counts": dict(sorted(study_status.items())),
        "measurement_role_counts": dict(sorted(measurement_roles.items())),
        "function_strength_counts": dict(sorted(function_strengths.items())),
        "link_level_counts": dict(sorted(link_levels.items())),
        "link_relation_counts": dict(sorted(link_relations.items())),
        "independent_association_or_prediction_rows": independently_assessed_links,
        "marker_domain_mentions": dict(sorted(marker_domains.items())),
        "function_domain_mentions": dict(sorted(function_domains.items())),
        "interpretation_limit": (
            "Counts describe a preliminary, non-exhaustive register. Repeated outcomes, "
            "candidate records and multiple links within a study are not independent evidence. "
            "Group-level co-response does not establish paired association or causality."
        ),
    }
    output = RESULTS / "pilot_summary.json"
    output.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {output.relative_to(ROOT)}")
    print(
        f"Pilot register: {len(studies)} rows, {len(contrasts)} contrasts, "
        f"{len(measurements)} measurements, {len(links)} link assessments."
    )
    print(
        f"Biological-unit association/prediction rows: {independently_assessed_links}; "
        "counts remain descriptive and are not a completed evidence synthesis."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
