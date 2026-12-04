# Data dictionary

Tables use UTF-8 CSV. IDs are stable project IDs, not PubMed identifiers. Empty fields mean not extracted or not reported; use controlled values below when the distinction matters.

## data/studies.csv

One row per experimental study family. Publications from the same experiment must share a study_id and appear in linked_publications.

Key fields: study_id, title, year, DOI/PMID/PMCID, primary_url, publication_type, screen_status, scope_reason, recipient_scope, product_scope, ageing_context, marker_domains, function_domains, data_access, review_status and notes.

Controlled values:

- publication_type: primary, review, preprint, abstract, other
- screen_status: seed_candidate, pilot_include, pending_full_text, exclude_primary_scope, review_overlap
- recipient_scope: fibroblast, msc, mixed_skin, other_human, animal, mixed
- ageing_context: donor_age, developmental_source, replicative, induced, none_or_unclear, mixed
- data_access: article_only, supplement, repository, on_request, unclear
- review_status: AI_extracted_unverified, source_checked, human_checked, second_reviewer_checked

## data/contrasts.csv

One row per intervention-versus-comparator contrast. Key fields: contrast_id, study_id, recipient_model, recipient_age, recipient_donor_n, product_type, product_source, product_donor_age_or_gestation, product_n_or_pool_count, treatment, comparator, dose, duration, ageing_context, preexisting_deficit, timing_class, matched_timepoints, independent_unit, screen_status and source_location.

timing_class values: prevention, recovery, reversal, age_source_comparison, routine_support, unclear. preexisting_deficit values: yes, no, unclear.

## data/measurements.csv

One row per reported outcome per contrast.

| Field | Definition |
|---|---|
| measurement_id | Stable identifier |
| contrast_id | Links to contrast |
| role | product_feature, recipient_state, function, safety_context |
| function_strength | not_applicable, not_assessed, proximal_proxy, direct_cellular_performance, tissue_system_output |
| domain | E.g. epigenetic_age, senescence, proliferation, migration, differentiation, repair, secretome, metabolism |
| endpoint | Exact reported measurement name |
| assay | Assay used |
| timepoint | When measured relative to exposure |
| units | Original units or not_reported |
| direction | increase, decrease, no_difference_reported, mixed, not_reported |
| interpretation | Authors' interpretation, kept separate from observed direction |
| estimate, variance_type, variance, n_biological, n_technical | Numeric values only when source-verified |
| independent_unit | Product donor, pool, recipient donor, independent culture, chamber, etc. |
| source_location | Page/table/figure/panel/supplement/table cell |
| extraction_status | reported_text, reported_table, digitised_approximate, not_yet_extracted |
| notes | Caveat, missingness or uncertainty |

`function_strength` separates the intended outcome role from what the assay directly measures. For example, Ki67 and MTT are proximal proxies; repeated cell counts or clonogenic output are direct cellular performance. Use `not_assessed` when the measurement method or interpretation is not yet clear and `not_applicable` for non-function outcomes.

Measurements describe one outcome only. They do not carry a marker–function relationship classification.

## data/links.csv

One row per candidate marker–function link assessment within a contrast. This table also records a missing or unresolved link when only one outcome class was measured or compatible pair data are unavailable. A blank measurement ID list means that class was not measured or not yet extracted; it does not mean the outcome was zero.

| Field | Definition |
|---|---|
| link_id | Stable ID for the pair assessment |
| contrast_ids | One or more semicolon-separated contrasts from the same study family; multiple contrasts are allowed only when recording an unlinked or incompatible pair |
| marker_measurement_ids | Semicolon-separated IDs for recipient-state marker outcomes |
| function_measurement_ids | Semicolon-separated IDs for functional outcomes |
| link_level | L0_unlinked, L1_matched_group_response, L2_biological_unit_association, L3_independent_prediction |
| relation_class | co_response_only, discordant_group_response, supported_concordance, supported_discordance, mixed_by_endpoint, unresolved |
| biological_unit | Unit at which any paired relation was assessed |
| association_method | Reported paired analysis, if any |
| estimate, uncertainty | Association estimate and interval as reported; otherwise blank |
| source_location | Page/table/figure/panel/supplement reference for the link claim |
| assessment_status | source_checked, pending_full_text, not_yet_assessed |
| notes | Pairing, compatibility, or interpretation caveats |

`co_response_only` is restricted to compatible group-level changes and is not an association estimate. `supported_concordance` and `supported_discordance` require an appropriate paired biological-unit analysis. Use L0 or L1 plus `unresolved` when pairing or comparability is unclear. L1-L3 assessments must use measurements from a shared contrast; L0 may document why features and outcomes from separate contrasts cannot be linked.

## data/review-overlap.csv

One row per nearby review. Compare population, exposure, outcome, link-strength assessment, search coverage, primary-study list and how the proposed project differs. Record an overlap conclusion only after full methods/supplement review.

## Interpretation rules

- Do not encode beneficial as a raw measurement direction.
- Product composition and recipient-cell response use different role values.
- A molecular marker or Ki67 is not upgraded to direct function by a paper's narrative wording.
- Link level belongs to a marker–function pair assessment, not an individual outcome measurement.
- Group-level co-response is not a paired association, prediction, causal mechanism or surrogate validation.
- no_difference_reported is not equivalent to evidence of equivalence.
- Not measured, not reported and uncertain are separate states.
- Values from technical wells are not independent biological n.
