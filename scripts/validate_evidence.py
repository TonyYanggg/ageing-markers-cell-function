from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TABLES = {
    "studies": DATA / "studies.csv",
    "contrasts": DATA / "contrasts.csv",
    "measurements": DATA / "measurements.csv",
    "links": DATA / "links.csv",
    "reviews": DATA / "review-overlap.csv",
}
EXPECTED_FIELDS = {
    "studies": [
        "study_id", "title", "year", "doi", "pmid", "pmcid", "primary_url",
        "publication_type", "screen_status", "scope_reason", "recipient_scope",
        "product_scope", "ageing_context", "marker_domains", "function_domains",
        "data_access", "review_status", "notes",
    ],
    "contrasts": [
        "contrast_id", "study_id", "recipient_model", "recipient_age",
        "recipient_donor_n", "product_type", "product_source",
        "product_donor_age_or_gestation", "product_n_or_pool_count", "treatment",
        "comparator", "dose", "duration", "ageing_context", "preexisting_deficit",
        "timing_class", "matched_timepoints", "independent_unit", "screen_status",
        "source_location", "notes",
    ],
    "measurements": [
        "measurement_id", "contrast_id", "role", "function_strength", "domain", "endpoint", "assay",
        "timepoint", "units", "direction", "interpretation", "estimate",
        "variance_type", "variance", "n_biological", "n_technical",
        "independent_unit", "source_location", "extraction_status", "notes",
    ],
    "links": [
        "link_id", "contrast_ids", "product_feature_measurement_ids",
        "marker_measurement_ids", "function_measurement_ids", "link_level",
        "relation_class", "biological_unit", "association_method", "estimate",
        "uncertainty", "source_location", "assessment_status", "notes",
    ],
    "reviews": [
        "review_id", "title", "year", "doi", "population", "intervention",
        "primary_outcome", "secondary_outcomes", "biomarker_function_link_focus",
        "search_methods_reviewed", "overlap_assessment", "next_action",
    ],
}
ALLOWED_ROLES = {"product_feature", "recipient_state", "function", "safety_context"}
ALLOWED_FUNCTION_STRENGTHS = {
    "not_applicable", "not_assessed", "proximal_proxy", "direct_cellular_performance",
    "tissue_system_output",
}
ALLOWED_LINK_LEVELS = {
    "L0_unlinked",
    "L1_matched_group_response",
    "L2_biological_unit_association",
    "L3_independent_prediction",
}
ALLOWED_RELATIONS = {
    "co_response_only",
    "discordant_group_response",
    "supported_concordance",
    "supported_discordance",
    "mixed_by_endpoint",
    "unresolved",
}
ALLOWED_LINK_STATUSES = {"source_checked", "pending_full_text", "not_yet_assessed"}


def load_table(name: str, errors: list[str]) -> list[dict[str, str]]:
    path = TABLES[name]
    if not path.exists():
        errors.append(f"Missing table: {path.relative_to(ROOT)}")
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != EXPECTED_FIELDS[name]:
            errors.append(f"{path.relative_to(ROOT)}: header does not match the documented schema")
            return []
        rows = []
        for line_number, row in enumerate(reader, start=2):
            if None in row:
                errors.append(f"{path.relative_to(ROOT)}:{line_number}: extra CSV fields")
                continue
            if any(value is None for value in row.values()):
                errors.append(f"{path.relative_to(ROOT)}:{line_number}: missing CSV field")
                continue
            rows.append(row)
    return rows


def unique_ids(rows: list[dict[str, str]], field: str, label: str, errors: list[str]) -> set[str]:
    counts = Counter(row.get(field, "") for row in rows)
    duplicates = sorted(value for value, count in counts.items() if value and count > 1)
    if duplicates:
        errors.append(f"Duplicate {label} IDs: {', '.join(duplicates)}")
    missing = counts.get("", 0)
    if missing:
        errors.append(f"{missing} rows have a blank {label} ID")
    return {value for value in counts if value}


def split_ids(value: str) -> list[str]:
    return [part.strip() for part in value.split(";") if part.strip()]


def main() -> int:
    errors: list[str] = []
    studies = load_table("studies", errors)
    contrasts = load_table("contrasts", errors)
    measurements = load_table("measurements", errors)
    links = load_table("links", errors)
    reviews = load_table("reviews", errors)

    study_ids = unique_ids(studies, "study_id", "study", errors)
    contrast_ids = unique_ids(contrasts, "contrast_id", "contrast", errors)
    measurement_ids = unique_ids(measurements, "measurement_id", "measurement", errors)
    link_ids = unique_ids(links, "link_id", "link", errors)
    unique_ids(reviews, "review_id", "review", errors)

    contrast_by_id = {row["contrast_id"]: row for row in contrasts}
    measurement_by_id = {row["measurement_id"]: row for row in measurements}

    for row in contrasts:
        if row["study_id"] not in study_ids:
            errors.append(f"Contrast {row['contrast_id']} references unknown study {row['study_id']}")

    for row in measurements:
        if row["contrast_id"] not in contrast_ids:
            errors.append(f"Measurement {row['measurement_id']} references unknown contrast {row['contrast_id']}")
        if row["role"] not in ALLOWED_ROLES:
            errors.append(f"Measurement {row['measurement_id']} has unsupported role {row['role']}")
        if row["function_strength"] not in ALLOWED_FUNCTION_STRENGTHS:
            errors.append(
                f"Measurement {row['measurement_id']} has unsupported function strength {row['function_strength']}"
            )
        if row["role"] != "function" and row["function_strength"] != "not_applicable":
            errors.append(f"Non-function measurement {row['measurement_id']} must use not_applicable strength")
        if row["role"] == "function" and row["function_strength"] == "not_applicable":
            errors.append(f"Function measurement {row['measurement_id']} needs a strength or not_assessed")

    for row in links:
        link_id = row["link_id"]
        referenced_contrasts = split_ids(row["contrast_ids"])
        if not referenced_contrasts:
            errors.append(f"Link {link_id} has no contrast ID")
        for contrast_id in referenced_contrasts:
            if contrast_id not in contrast_ids:
                errors.append(f"Link {link_id} references unknown contrast {contrast_id}")
        study_families = {
            contrast_by_id[contrast_id]["study_id"]
            for contrast_id in referenced_contrasts
            if contrast_id in contrast_by_id
        }
        if len(study_families) > 1:
            errors.append(f"Link {link_id} spans more than one study family")

        linked_groups = {
            "product_feature_measurement_ids": "product_feature",
            "marker_measurement_ids": "recipient_state",
            "function_measurement_ids": "function",
        }
        referenced_measurement_contrasts: list[set[str]] = []
        for field, expected_role in linked_groups.items():
            ids = split_ids(row[field])
            for measurement_id in ids:
                measurement = measurement_by_id.get(measurement_id)
                if measurement is None:
                    errors.append(f"Link {link_id} references unknown measurement {measurement_id}")
                    continue
                if measurement["role"] != expected_role:
                    errors.append(
                        f"Link {link_id} field {field} contains {measurement_id} with role {measurement['role']}"
                    )
                measurement_contrast = measurement["contrast_id"]
                if measurement_contrast not in referenced_contrasts:
                    errors.append(f"Link {link_id} does not list contrast {measurement_contrast} for {measurement_id}")
                referenced_measurement_contrasts.append({measurement_contrast})

        level = row["link_level"]
        relation = row["relation_class"]
        if level not in ALLOWED_LINK_LEVELS:
            errors.append(f"Link {link_id} has unsupported link level {level}")
        if relation not in ALLOWED_RELATIONS:
            errors.append(f"Link {link_id} has unsupported relation class {relation}")
        if row["assessment_status"] not in ALLOWED_LINK_STATUSES:
            errors.append(f"Link {link_id} has unsupported assessment status {row['assessment_status']}")

        has_marker = bool(split_ids(row["marker_measurement_ids"]) or split_ids(row["product_feature_measurement_ids"]))
        has_function = bool(split_ids(row["function_measurement_ids"]))
        if level != "L0_unlinked" and not (has_marker and has_function):
            errors.append(f"Link {link_id} must have a marker/product feature and function for {level}")
        if level in {"L1_matched_group_response", "L2_biological_unit_association", "L3_independent_prediction"}:
            if referenced_measurement_contrasts and not set.intersection(*referenced_measurement_contrasts):
                errors.append(f"Link {link_id} is not based on measurements from a shared contrast")
        if relation in {"co_response_only", "discordant_group_response"} and level != "L1_matched_group_response":
            errors.append(f"Link {link_id} uses a group-response relation without L1 evidence")
        if relation in {"supported_concordance", "supported_discordance"} and level not in {
            "L2_biological_unit_association", "L3_independent_prediction"
        }:
            errors.append(f"Link {link_id} claims supported association without L2/L3 evidence")
        if level == "L0_unlinked" and relation != "unresolved":
            errors.append(f"Unlinked assessment {link_id} must use unresolved relation class")

    if errors:
        print("Evidence validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        "Evidence tables passed structural and link checks: "
        f"{len(studies)} studies/reviews, {len(contrasts)} contrasts, "
        f"{len(measurements)} measurements, {len(links)} link assessments, "
        f"{len(reviews)} review-overlap rows."
    )
    print("This checks structure and internal linkage, not scientific eligibility or source accuracy.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
