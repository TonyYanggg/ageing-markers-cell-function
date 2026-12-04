# Pilot report: ageing markers and function after human blood-derived culture interventions

**Search update, 2 December 2026.** Eight exact PubMed and Europe PMC searches are archived with checksums in data/searches.csv. They returned 33,428 hits across queries and 19,648 screening records after identifier matching. All three prespecified calibration articles were retrieved. Earlier search-status descriptions below refer to the feasibility pilot.

The cord-product title triage covers 155 records. Abstracts were read for the first 21. Six open full texts were archived and checked. See results/cord-abstract-screen.csv, results/cord-fulltext-notes.md and results/calibration-review.md. Human eligibility review and the full screening queue remain open. The Jeong publisher page lists two supplements. Both download requests returned HTTP 403.

**Version:** 0.2  
**Date:** 2 December 2026  
**Status:** feasibility pilot provisionally supports continuing the comparative evidence map; not a completed systematic review

## Executive summary

The subsequent [directional screen](directional-screen.md) confirmed greater expansion and less favourable senescence readouts in the same passage 5 group comparison in bone marrow MSCs. It also found a same-day comparison in cord tissue MSCs where cord blood plasma lowered both β-gal activity and the viable-cell fraction relative to FBS. Interpretation of the latter as an ageing response remains uncertain because per-cell marker normalization is unclear. The Rafati cord PRP comparison remains pending full text because the abstract gives conflicting treatment-source labels. The updated [machine-readable summary](pilot_summary.json) supersedes the historical pilot counts below.

This project asks whether a change in an ageing-related measurement is evidence that a human cell has regained a useful function after exposure to a blood-derived culture product. The pilot supports a cautious answer: papers sometimes report marker and functional changes in the same treatment comparison, and those group-level changes can move in opposite directions. The current evidence does not establish that an individual product or cell with a larger marker change will have better function, and it does not support numeric biomarker weights.

A pair of opposite raw measurement directions is from late treatment of etoposide-senescent human dermal fibroblasts: cell-number-normalized IL-8 increased while living-cell counts and viability declined after hyperacute serum or citrate PRP. That is a group-level result from one cell line and pooled products, not a donor-level prediction or a tissue-repair result. A separate L-PRP study reported several group-level co-responses, but CCK-8 is a metabolic proxy, collagen I is an extracellular-matrix output rather than proof of repair, donor-to-cell pairing is unclear, and replicate counts conflict. These examples establish that marker interpretation needs context; they do not establish a general inverse relationship.

**Project decision:** proceed to the full comparative evidence map because the pilot provisionally meets the protocol's initial feasibility gate. Keep the scope descriptive until the search and screening are complete; do not calculate marker weights or imply product efficacy.

## Why this question fits the iCASE context

The Cambridge project brief describes human cells from donors of different ages, culture-condition comparisons, growth and regenerative-function outcomes, and DNA methylation measurements. A dry-lab map of when ageing markers have been tested alongside cell performance can help specify which readouts are interpretable and what evidence a future culture-condition decision would need. It cannot determine whether a proprietary HALOS formulation works. [Cambridge iCASE project brief](https://bbsrcdtp.lifesci.cam.ac.uk/project-reference-ics27-sci-ch1)

The evidence register keeps three questions separate: what is in the product, what state the recipient cell enters, and what the cell demonstrably does. Umbilical-cord plasma, cord-blood platelet lysate, adult plasma, adult serum, and platelet-rich plasma remain distinct exposures.

## What has been implemented

- A protocol with human fibroblast/MSC scope, separate product and recipient markers, replicate-hierarchy rules, link-strength definitions, functional-readout tiers, and a threshold for quantitative association.
- A structured register linking studies, contrasts, individual outcome measurements and marker–function assessments; source location and uncertainty are retained.
- A bounded autoresearch-inspired processing program. It allows small, logged improvements to data validation and reproducibility, while keeping eligibility and biological interpretation fixed. No extraction-accuracy benchmark is claimed because a verified fixture set and separate audit set have not been frozen.
- A preliminary register of 23 records, 20 contrasts, 46 outcome measurements and 19 marker–function assessments. The register contains 10 pilot-included primary studies, 7 seed candidates awaiting screening, 3 out-of-scope primary records and 3 review records. These categories are not results of a complete title/abstract screening process.

## Search and screening status

Europe PMC interface searches run on 2 December 2026 displayed 1,076 results for the broad ageing/marker search (Q005), 155 for the cord-product search (Q006), 11,638 for the broad function search (Q007), and 700 for the refined ageing/function search (Q014). The Q014 relevance-ranked page visibly included papers outside the intended primary scope, demonstrating why the raw list needs screening.

A CSV export for the 700-result Q014 query was initiated, but the downloaded file and checksum could not be verified in the project folder. PubMed searches remain unexecuted because browser verification blocked access. No full title/abstract screening, deduplication flow or PRISMA counts are reported. This is not a completed systematic search.

## Pilot evidence map

| Evidence level | Count | What it supports |
|---|---:|---|
| L0, unlinked or not yet compatible | 9 | A marker/function relationship was not assessable from the extracted contrast. |
| L1, matched group response | 10 | Both outcome types were reported under a compatible group comparison; this does not establish within-unit association. |
| L2, biological-unit association | 0 | No eligible paired association is in the current pilot register. |
| L3, independent prediction | 0 | No independent prediction result is in the current pilot register. |

The ten L1 link rows come from five primary study families. Seven rows are group-level co-responses, three have unresolved biological direction, including two comparisons from Kühnel. Link rows and contrasts are not independent studies, so these counts must not be described as prevalence in the literature.

### Examples that motivate the project

1. **Cord-blood plasma and oxidative stress.** The abstract for Jeong et al. reports that both umbilical-cord blood plasma and adult blood plasma reduced ROS in oxidatively stressed dermal fibroblasts, while cord plasma more strongly suppressed senescence and maintained proliferation. The full methods and outcome pairing have not been verified here, so the study is included provisionally at abstract level and is not counted as a confirmed marker–function link. [Jeong et al.](https://pubmed.ncbi.nlm.nih.gov/40313215/)
2. **HPL donor age and MSC outcomes.** Lohmann et al. compared 31 single-donor HPLs. Group comparisons associated younger-donor HPL with higher MTT growth signal and older-donor HPL with greater SA-β-gal activity; the SA-β-gal comparison used 8 younger and 7 older HPLs. The paper did not report a paired association between SA-β-gal and growth, and MTT remains a proxy for cell growth. Other endpoints differed: osteogenic differentiation varied with HPL age while adipogenic differentiation did not. [Lohmann et al.](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0037839)
3. **Marker/function group co-response in aged MSCs.** Guo et al. compared young- and older-donor PRP in aged human BMSCs. The paper reports lower p16, p21 and SA-β-gal alongside higher cell counts and clonogenicity in the PRP groups, with stronger responses for young PRP. These are matched treatment-group changes, not a paired biological-unit association; the figure captions report n=5 but the replicate hierarchy is unclear. The rat infarct results are separate and are not used for the human-cell link. [Guo et al.](https://pubmed.ncbi.nlm.nih.gov/37150499/)
4. **Context dependence in a skin/bone-marrow model.** Cavallini et al. reported no significant skin-only clock or Ki67 difference, while young serum in co-culture was accompanied by a lower skin clock estimate and more Ki67-positive cells. Ki67 is a cell-cycle proxy, and the co-culture result does not establish tissue repair. [Cavallini et al.](https://doi.org/10.18632/aging.206288)
5. **Opposite numerical changes after late treatment.** Kühnel et al. reported increased IL-8 together with declining living-cell counts and viability in late-treated senescent fibroblasts. Their study used one HDF line and pooled products; the pattern is group-level and context-specific. [Kühnel et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10968991/)
6. **Co-response is not prediction.** Oh et al. reported group-level changes in recipient signalling, CCK-8 and collagen I with L-PRP versus PPP, alongside a difference in product CCL1. Donor-level product-to-cell pairing is unclear and replicate numbers conflict. Collagen I is a matrix output, not proof of tissue repair. [Oh et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13410191/)
7. **Cord platelet lysate is not cord plasma.** Azmi et al. compared cord-blood and adult peripheral-blood platelet lysates in oral mucosal fibroblasts. The six donors per source were pooled into one product pool each, optimized concentrations differed, scratch closure was not separated from proliferation, and no recipient ageing marker was measured. [Azmi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10058190/)

## Feasibility decision and interpretation

The protocol’s continuation gate requires at least three independent study families from at least two teams with interpretable matched ageing-marker and direct-function contrasts. The pilot **provisionally meets the gate** under the protocol's broad definition of direct cellular output: Guo et al. report recipient senescence-marker changes alongside cell-count/clonogenic outcomes; Kühnel et al. provide an IL-8/cell-count group comparison; and Oh et al. report signalling changes with collagen-I output. Oh's collagen result is not a tissue-repair assay, and donor/replicate matching is unclear in Guo and Oh. This is enough to justify continuing the comparative evidence map, but it does not establish paired association or predictive value. Reassess the gate after full database searches and screening.

The project can still answer an important, honest question: **how often have researchers actually tested the relationship between ageing markers and function, at what biological level, and in which contexts?** If complete screening confirms sparse paired evidence, that gap is the result. It is not a reason to manufacture a weighted score from unrelated group means.

## Next work required before a full synthesis

1. Obtain and checksum the raw Q005–Q007 and Q014 citation exports, and run the three planned PubMed searches.
2. Deduplicate records, calibrate eligibility on a sample, then screen titles/abstracts and full texts. Record exclusion reasons and have an independent reviewer check selection and critical extractions before publication claims.
3. Resolve the cord-plasma and other seed candidates at full text, preserving prevention, recovery and reversal as different contexts.
4. Extract biological-unit matching and raw-data availability before considering any correlation. Only calculate an exploratory association with at least ten verified independent paired units; do not use digitized group means as a substitute.
5. Proceed with the descriptive comparative evidence map. Provide context-specific marker-support categories only after the full evidence table and appraisal are complete; do not calculate numeric weights without qualifying paired biological-unit data and independent validation. Use the map to propose a future wet-lab panel that measures product composition, recipient-cell state and distinct functions together.

## Reproducibility files

The machine-readable evidence is in `data/`. Run `python scripts/validate_evidence.py` for table and linkage integrity, then `python scripts/summarize_evidence.py` to regenerate `results/pilot_summary.json`. These checks do not establish that the search is complete or that the source-level claims have been independently reviewed.
