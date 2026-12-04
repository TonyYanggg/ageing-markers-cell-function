# Bounded processing program (autoresearch-inspired)

This project borrows a bounded propose–change–evaluate–log cycle from [karpathy/autoresearch](https://github.com/karpathy/autoresearch). Upstream autoresearch optimizes a language-model training benchmark on a GPU with a five-minute run and an open-ended loop. This project uses no GPU metric and does not copy the open-ended loop, commit/reset loop or biological decision authority. It improves only evidence-processing integrity and reproducibility.

## Fixed scientific rules

Read protocol.md and data-dictionary.md before editing extraction or synthesis code. Do not change eligibility, marker direction, outcome interpretation, thresholds or evidence-link definitions to improve a result. Any scientific-rule change requires a dated protocol amendment and a complete re-run on affected records.

The following are never optimisation targets: favourable results, statistical significance, number of concordant studies, a positive cord-plasma result or a more persuasive application narrative.

## Allowed experiment

Each iteration must name one processing problem, such as a missing PMID, ambiguous sample unit, duplicate publication, SD/SEM parsing error or broken source link. Propose one minimal code change and a measurable validation target. Run the fixed source fixtures and all structural checks. Append the result to results/iteration-log.csv, including failures. Keep a change only when accuracy and provenance are preserved and added complexity is justified.

Before experimenting on extraction behavior, freeze a human-verified fixture set containing examples of a numeric supplement, article prose, a digitised figure, a repeated-measures design and a pooled-product experiment. Retain a separate audit set for final assessment. Until those fixtures exist, limit iterations to table/schema integrity and describe them as development checks, not extractor benchmark results.

## Bounds and stop rules

- Up to 10 substantive revisions per development cycle.
- At most two retries of the same technical failure.
- Stop when all fixed checks pass, the revision budget is reached, or missing source information prevents a decision.
- Never run indefinitely.
- Do not edit the protocol or source evidence while testing an extractor change.
- Preserve all iteration records; do not erase a failed experiment from the log.
- Do not use automatic Git branch/commit/reset loops.

## Evaluation priorities

1. Correct source and study-family linkage.
2. Correct experimental contrast and sample-unit extraction.
3. Correct separation of product features, recipient markers and functional outcomes.
4. Correct detection of unknown/missing data and uncertainty.
5. Reproducible derived summaries.
6. Processing speed, only after the above are met.

The loop's result is a better-reviewed evidence table, never an autonomous biological conclusion.

## Current bounded iteration

The pilot schema stores outcome measurements separately from contrast-level marker–function link assessments. One bounded development cycle added pair-level link validation, a function-strength field and a summary of link levels/relationship classes. At that iteration's checkpoint, the structural checks passed on 23 register rows, 20 contrasts, 29 measurements and 16 link assessments. Later source-reviewed additions, including full-text extraction of Guo et al. and Azmi et al., raised the register to 46 measurements and 19 link assessments. The current validator confirms table and linkage integrity; it does not test extraction accuracy because a human-verified fixture set and independent audit set do not yet exist. Further extractor iterations wait for those fixtures and archived source exports.
