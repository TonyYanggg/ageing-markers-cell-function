# Biomarker responses and functional outcomes in human cell culture

**An independent, AI-assisted evidence-mapping project led by Zhou Yang.** The project asks whether ageing-associated measurements in human fibroblasts and mesenchymal stromal/stem cells change in parallel with measured function after exposure to human blood-derived culture products.

## Why this question matters

The Cambridge HALOS iCASE compares culture conditions for human cells from donors of different ages, including growth, regenerative function and epigenetic ageing features. This project maps what published human-cell studies can currently tell us about interpreting marker changes alongside cell performance. It cannot establish whether a proprietary HALOS formulation works. [Cambridge iCASE brief](https://bbsrcdtp.lifesci.cam.ac.uk/project-reference-ics27-sci-ch1)

## Project status

**Ongoing evidence map; the preliminary conclusion is not a completed systematic review.** As of 6 December 2026, archived searches returned 33,428 hits. The database screening queue contains 19,648 citations before exact-alias reconciliation (19,593 working citations after exact aliases). The current eligibility table covers 19,726 unique records, including supplementary sources; 248 await full text and 47 remain eligibility-unclear. Human adjudication and independent review are still pending.

The current evidence supports a cautious point: several same-contrast group comparisons show that a senescence-associated readout and a cell performance or health readout may move in different directions. The register does not yet establish a donor-level association or independent prediction between recipient-cell ageing markers and function, and it cannot support general numeric marker weights. [Stage-one conclusion](results/stage-1-conclusion-2026-12-06-zh.md)

## What is being compared

The evidence map includes all eligible recipient-state markers to reduce selection bias. An exploratory deep-dive emphasis is senescence-associated readouts (for example, SA-β-gal and p16/p21) alongside separately reported functional outcomes. DNA-methylation and epigenetic-age measures remain a distinct iCASE-relevant subgroup; current coverage is sparse, so they are mapped descriptively rather than used for a pooled claim. This emphasis was identified after the feasibility pilot and does not replace the protocol's broader prespecified map.

Product composition, recipient-cell state and measured function are recorded as separate outcome classes. Links are graded from unlinked evidence (L0), through matched group co-response (L1), to biological-unit association (L2) and independent prediction (L3). Expansion, survival, clonogenicity, migration, differentiation and repair are kept as different endpoints.

## Start here

- [One-page project brief](results/project-brief-en.md)
- [Preliminary stage-one conclusion](results/stage-1-conclusion-2026-12-06-zh.md)
- [Priority full-text and cord-source audit](results/priority-full-text-audit-2026-12-06.md)
- [Protocol and eligibility criteria](protocol.md)
- [Screening flow and current counts](results/screening-flow.md)
- [Machine-readable evidence tables](data/)

## Detailed working files

- [Research report draft in Chinese](results/research-report-zh.md), [English iCASE abstract](results/icase-abstract-en.md), and [readout recommendations](results/readout-recommendations.md)
- [Screening ledger](results/screening-ledger.csv), [flow](results/screening-flow.md), and [source adjudication](results/duplicate-adjudication.csv)

To regenerate the derived queue and flow from the project directory:

```powershell
python scripts/build_screening_queue.py
python scripts/prioritize_screening.py
python scripts/build_screening_ledger.py
python scripts/validate_evidence.py
python scripts/summarize_evidence.py
```

The ledger is generated from the archived queue, the existing cord triage and the editable eligibility and duplicate adjudication tables. Record reviewer decisions in the source decision tables. Reports and flow figures describe work in progress.

**Search update, 2 December 2026.** Eight exact PubMed and Europe PMC searches are archived with checksums in data/searches.csv. They returned 33,428 hits across queries and 19,648 screening records after identifier matching. All three prespecified calibration articles were retrieved. Earlier search-status descriptions below refer to the feasibility pilot.

All 425 records returned by the formal cord-product searches have a provisional decision at title level or deeper. Six open full texts from the original Europe PMC subset were locally archived. See results/screening-ledger.csv, results/cord-fulltext-notes.md and results/calibration-review.md. The Jeong publisher page lists two supplements. Both download requests returned HTTP 403.

This is a separate, reproducible research project in the HALOS workspace. It asks whether ageing-associated molecular or cellular measurements change in parallel with measured function after human blood-derived culture interventions, and how often that relationship has actually been tested.

The primary population is human fibroblasts and mesenchymal stromal/stem cells. Umbilical cord blood products are a prespecified focus. Cord blood, cord blood plasma, cord blood platelet-rich plasma, platelet lysate, adult plasma and adult serum are distinct exposures throughout the project.

## Current status

The project has completed its **feasibility pilot** and proceeded to full-queue screening. The formal database searches have archived exports. The [screening flow](results/screening-flow.md) gives current screening counts. The evidence tables describe the studies extracted to date.

The most informative pilot observations so far are:

- In a human platelet-lysate study, younger-donor products supported a stronger MTT growth signal and lower SA-β-gal at the group level. The assays were performed at different timepoints, and the paper did not report an individual marker–function correlation. Osteogenic differentiation varied with donor age, while adipogenic differentiation did not. This argues for separating endpoints and link evidence; it does not validate a biomarker weight. [Lohmann et al.](https://doi.org/10.1371/journal.pone.0037839)
- In a study of human young and old plasma, age-group differences in inflammatory proteins and in the ability of plasma to support cell proliferation were both observed. The protein comparison used only four young and four old samples and did not establish that proteins caused the growth difference. [Muraglia et al.](https://doi.org/10.3389/fbioe.2024.1408499)
- A full-text study of young- versus older-donor PRP in aged human bone-marrow MSCs reported group-level reductions in p16, p21 and SA-β-gal alongside higher direct cell counts and clonogenicity, with stronger changes after young PRP. The paper does not report a paired biological-unit marker–function association, and the product/cell replicate hierarchy is unclear. [Guo et al.](https://pubmed.ncbi.nlm.nih.gov/37150499/)
- In a 2025 skin and bone-marrow microphysiological system, young serum alone did not change skin clocks or Ki67 relative to old serum in the reported skin-only tests. In co-culture with a bone-marrow model, young serum was accompanied by a lower skin clock estimate and more Ki67-positive cells. The result is context-dependent, and Ki67 is a proliferation marker rather than a direct assay of tissue repair. [Cavallini et al.](https://doi.org/10.18632/aging.206288)
- A 2025 full-text study compared umbilical cord blood plasma with adult fresh-frozen plasma in H₂O₂-stressed adult dermal fibroblasts. Cord plasma showed lower senescence-associated readouts alongside a higher CCK-8 signal, while both plasmas reduced ROS. These are group-level co-responses across partly different timepoints; the paper reports no paired-unit association, and CCK-8 is a metabolic/proliferation proxy. It does not validate a functional surrogate or establish rejuvenation. [Jeong et al.](https://doi.org/10.1089/rej.2024.0085)
- In a full-text human dermal fibroblast study, late hyperacute-serum or citrate-PRP treatment of established etoposide-senescent cells increased IL-8 while living-cell counts and viability declined. The biological direction of this group-level relationship remains unresolved; the study used one fibroblast line and pooled products from eight blood donors. [Kühnel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10968991/)
- A 2026 L-PRP study reported higher product CCL1 alongside higher CCK-8 signal and collagen output than platelet-poor plasma in senescent fibroblasts. These are group comparisons; donor-level pairing is unclear, the reported replicate counts conflict, CCK-8 is a proxy and the authors did not directly perturb CCL1–CCR8. [Oh et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13410191/)
- A cord-blood platelet-lysate study in oral mucosal fibroblasts measured proliferation and scratch closure but no recipient ageing marker. Its six donors per source were pooled by source; independent batch count was unspecified and the optimized doses differed. This supports keeping cord platelet lysate distinct from cord plasma and from a marker/function validation study. [Azmi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10058190/)

These observations motivate the project. They are not a universal validation of any ageing marker.

## Research question

Among studies of human fibroblasts and mesenchymal stromal/stem cells exposed to human blood-derived culture interventions, how often are ageing-associated markers paired with functional outcomes at the group or biological-unit level, when do the outcomes co-respond or disagree, and how does this depend on product, cell type, ageing context and assay?

The project separates three classes of measurement:

1. Features of the administered product, such as plasma proteins or growth factors.
2. Molecular or cellular state measurements in recipient cells, such as DNA methylation age, p16 or SA-β-gal.
3. Measured function, such as sustained expansion, migration, differentiation, immunomodulation or repair.

These classes are never merged into a single biomarker score.

The unit for assessing a marker–function relationship is a **contrast-level link assessment**, stored separately from individual outcome measurements. Product-composition features and recipient-cell state markers are recorded individually. Co-response under the same treatment comparison is a group-level result. The [regenerated summary](results/pilot_summary.json) shows the current evidence levels and counts. Version 1 evaluates support for candidate markers without fitting numerical weights.

## Repository guide

| Path | Purpose |
|---|---|
| protocol.md | Eligibility, search, extraction, evidence classification and analysis plan |
| search-log.md | Search strategy, source log and pilot-search limitations |
| data-dictionary.md | Definitions and table schemas |
| program.md | Bounded autoresearch-inspired workflow for improving data processing |
| data/studies.csv | Study-level register |
| data/contrasts.csv | Intervention and comparator contrasts |
| data/measurements.csv | Pilot marker and function evidence rows |
| data/links.csv | Contrast-level marker–function pair assessments, including unlinked or unresolved cases |
| data/review-overlap.csv | Closest systematic reviews and overlap assessment |
| scripts/validate_evidence.py | Structural, linkage and scientific-consistency checks |
| scripts/summarize_evidence.py | Regenerates the pilot evidence-coverage summary |
| results/iteration-log.csv | Records bounded processing iterations and failures |
| results/pilot-report.md | Human-readable interpretation of the current evidence pilot |
| results/ | Derived pilot summaries; never hand-edited |

Run the pilot validator and evidence summary from this directory with:

    python scripts/validate_evidence.py
    python scripts/summarize_evidence.py

Python standard library is sufficient for the scripts. Search dates, counts, exports and checksums are indexed in data/searches.csv. Repeat the exact searches and reconcile new records before freezing the report.

## Reporting boundaries

The project is independent of the University of Cambridge, the Herzog laboratory and HALOS Biosciences. Public literature cannot establish the efficacy of a proprietary HALOS formulation. A product-composition marker is a candidate predictor only if its relationship to an outcome has been tested at the appropriate biological-unit level. Correlation, co-response and causation will be reported as different kinds of evidence.

The five-day window is an initial delivery target, not a reason to call an incomplete search complete. Publication suitability requires a completed search, verified records, human review of claims and, before formal submission, an independent second reviewer for screening and critical extraction checks.

## AI and contributor record

AI tools assisted with discovery, source triage, extraction drafting, code and documentation. Zhou Yang sets the scientific direction and reviews eligibility rules, key evidence and headline interpretations. All AI-extracted claims require source verification. A final contributor statement will describe completed work only.
