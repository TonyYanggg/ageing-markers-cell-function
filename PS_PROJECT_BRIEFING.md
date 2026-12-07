# Personal-statement project briefing

**Purpose:** Give another writing assistant a factual, source-linked account of Zhou Yang's independent AI-assisted project on ageing markers and function in human-cell culture. Use this as background for a personal statement; it is not itself a personal statement.

**Status snapshot:** 7 December 2026. This is an ongoing, preliminary evidence map, not a completed systematic review. Treat all counts and repository status as dated.

## Instructions for the PS writer

- Draft only from the facts and sources in this document. Do not invent personal motivations, wet-lab work, coding ownership, findings, impact, supervisor feedback, institutional affiliation or company access.
- Keep Zhou's contribution distinct from AI assistance. The project is owner-led and AI-assisted; AI tools supported literature discovery, screening triage, extraction drafts, code and documentation. The owner directed the question and scope and challenged claims that exceeded the evidence. Do not claim that Zhou personally wrote all code or manually verified every record.
- Describe this as an **independent project relevant to the Cambridge HALOS iCASE**, not as a Cambridge, HALOS or company-sponsored project. It does not test a proprietary HALOS formulation.
- Do not call it a completed systematic review, a validated biomarker study, or proof of rejuvenation. The eligibility review, full-text work, human sign-off and independent checking remain incomplete.
- Do not claim that the evidence proves an ageing biomarker predicts function or supports a universal biomarker score. It does not.
- If discussing the computational workflow, say it is **autoresearch-inspired and bounded**. Do not imply that Karpathy's upstream benchmark or an autonomous discovery agent conducted the biological analysis.
- Present the project as evidence of scientific question formation, critical appraisal, transparent uncertainty handling, reproducible evidence organization and translational reasoning. Do not infer programming proficiency beyond Zhou's documented role.

## Project identity

**Working title:** *Biomarker responses and functional outcomes in human cell culture*  
**Project lead:** Zhou Yang  
**Project type:** Independent, AI-assisted computational evidence map and focused literature synthesis.  
**Relevance:** The Cambridge HALOS iCASE publicly describes comparing culture conditions in human cells from donors across ages, with outcomes including growth, regenerative function and epigenetic-age features. This project asks how prior human-cell literature links ageing-associated measurements to functional outcomes. It can inform experimental design and interpretation; it cannot establish whether HALOS's products work. [Cambridge project description](https://bbsrcdtp.lifesci.cam.ac.uk/project-reference-ics27-sci-ch1)

### One-sentence description

I initiated an evidence-mapping project to test a basic but consequential assumption in cell-rejuvenation research: when a blood-derived culture condition makes an ageing-associated readout look more favourable, does measured cell performance improve as well, and what level of evidence supports that connection?

## Scientific rationale

Ageing and rejuvenation studies often measure molecular or cellular state markers, while product development also depends on what cells can do: expand, survive, form colonies, migrate, differentiate or contribute to repair. These are related but distinct outcomes. A marker can change without demonstrating that a cell has regained a useful function; two outcomes changing together at group level also does not establish that the marker predicts function in individual donors.

The project therefore separates three kinds of evidence:

1. **Product features:** composition of the administered human blood-derived product, such as growth factors or metabolites.
2. **Recipient-cell state:** ageing-associated or response measurements in the treated cells, such as SA-β-gal, p16/p21, DNA-damage or methylation readouts.
3. **Measured function/performance:** an outcome such as direct cell counts, cumulative population doublings, clonogenicity, migration, differentiation, immunomodulation or repair.

These classes are not combined into a single “biological age” score. Functional domains are not treated as interchangeable: more cells during manufacturing is not the same as better tissue repair, and a metabolic-dye signal is not a direct cell count.

## Research question and scope

**Primary question:** Among studies of human fibroblasts and mesenchymal stromal/stem cells exposed to human blood-derived culture interventions, how often are ageing-associated measurements assessed alongside function? When both are reported in a compatible contrast, do they co-respond, disagree or remain unlinked, and at what biological level?

**Population and exposures:** Human fibroblasts, human mesenchymal stromal/stem cells, and selected human-cell models; human plasma, serum, umbilical-cord blood plasma, PRP/PPP, platelet lysate/releasate and related blood-derived preparations. Cord blood, cord plasma, cord PRP, platelet lysate, adult plasma and adult serum are kept distinct. The source of the treated cell is not confused with the source of the culture supplement.

**Ageing contexts:** Donor-age comparisons, developmental versus adult product source, replicative senescence, induced stress/senescence and recovery from a documented impairment. A protective effect is not called reversal unless a pre-treatment deficit was established and the outcome returned toward an appropriate reference.

**Exploratory focus:** The broad evidence map records eligible marker families to reduce cherry-picking. A post-pilot focused synthesis emphasizes senescence-associated measurements, especially SA-β-gal and p16/p21, because the current register contains more comparable examples for these than for some other marker families. This focused synthesis does not replace the broader protocol and does not pool different assays into one metric.

## Design, methods and reproducible materials

- PubMed and Europe PMC search queries were archived, with exact queries and checksums in `data/searches.csv`. The archived searches returned 33,428 hits across queries and produced a screening queue of 19,648 citations before exact-identifier alias reconciliation; 19,593 working citations remained after that reconciliation.
- A separate eligibility table includes supplementary-source records and covers 19,726 unique records. At the current dated snapshot, 248 records await full-text review and 47 have unclear eligibility. These figures use different screening denominators and must not be added together or described as papers fully read.
- The evidence register stores one study record, experimental contrasts, individual outcome measurements and separate contrast-level link assessments. Source locations, times, units, sample provenance and replicate hierarchy are recorded where available.
- Product donors/pools, recipient-cell donors, independent culture experiments, technical wells, images and single cells are distinguished. Technical replicates are not treated as independent donors.
- Candidate marker–function links are classified as:

| Level | What is documented | What can be concluded |
|---|---|---|
| L0 | Outcomes cannot be linked, are missing, or come from incompatible contrasts/timepoints/models | The relationship was not assessed |
| L1 | Marker and function are measured under the same intervention/control at a compatible group level | Group-level co-response or directional mismatch only |
| L2 | Marker and function are paired in the same independent biological units and analysed appropriately | Association in that tested context |
| L3 | A prespecified relationship predicts outcomes in independent donors, studies or interventions | Predictive validity within the tested domain |

- The repository contains the protocol, search log, data dictionary, screening ledgers, study/contrast/measurement/link tables, source notes, reports and scripts to build screening queues and validate/summarize the evidence. The structural/link validator passed on the latest ledger: 222 study/review rows, 248 contrasts, 611 measurement rows, 264 link assessments and 10 review-overlap rows. These are **database rows, not independent studies or effect estimates**.
- Validation checks table structure and internal links. It does not prove scientific eligibility, source accuracy, extraction accuracy, comprehensive coverage or bias-free interpretation.
- The workflow borrows a bounded propose–change–evaluate–log cycle from [Karpathy's autoresearch](https://github.com/karpathy/autoresearch), but does not use its GPU training benchmark, autonomous loop or commit/reset behaviour. Scientific rules and interpretation are held fixed during processing checks. No extraction-accuracy benchmark is claimed because a human-verified fixture set and separate audit set have not yet been frozen.

## Current findings: evidence that can be stated

The best-supported conclusion is methodological rather than a universal biological rule: **a favourable ageing-associated readout should not by itself be treated as evidence of functional restoration.** Published examples often show group-level co-response, not paired prediction. There are also candidate mismatches, but their meaning depends on the exact assay and functional endpoint.

### Representative source-checked examples

| Study | Reported comparison | Interpretation and boundary |
|---|---|---|
| **Lohmann et al., 2012** — 31 single-donor human platelet lysates, MSC culture | Older-donor HPL groups showed higher C12FDG SA-β-gal signal and generally lower growth-related response; the paper also reports cumulative expansion and differentiation results. | Group/category-level pattern only; no reported donor-level marker–function correlation. MTT is a metabolic proxy. Some endpoints were measured in separate assays, cell preparations or time windows. [Open full text](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0037839) |
| **Guo et al., 2023** — young/older adult PRP on aged human bone-marrow MSCs | Young PRP was associated with lower p16/p21 and SA-β-gal readings, alongside higher cell-count growth, clonogenicity and angiogenesis-related readouts than older PRP. | L1 group-level co-response, not a donor-level predictive relationship. Figure captions commonly report n=5 but the experimental-unit hierarchy is unclear; the Methods and tables disagree on the young PRP donor count. Rat infarction outcomes are a separate model. [Author-hosted full-text PDF](https://86e2e451-7e53-48ed-b702-ea3435a33e33.filesusr.com/ugd/46d7c6_5dca69f90d1d4be98672843150d2dbf7.pdf?index=true) |
| **Jeong et al., 2025** — cord-blood plasma versus adult fresh-frozen plasma in oxidatively stressed adult dermal fibroblasts | Cord plasma was associated with lower senescence/state readouts and higher CCK-8 signal; both plasmas reduced ROS. | Full main article retrieved via the user's UCL access; two listed supplementary DOCX files were not obtained. Recipient donor count and plasma-assay donor/pool mapping were not reported; outcome windows differ; CCK-8 is a proximal metabolic/cell-output proxy. No donor-level marker–function association was reported. [DOI](https://doi.org/10.1089/rej.2024.0085); [full-text extraction note](results/full-text-extraction-40313215.md) |
| **Caseiro et al., 2018** — umbilical-cord blood plasma on cord-derived MSCs | At day 5, an 8% cord-plasma condition showed lower per-well β-gal OD405 than the FBS comparator, while live-cell fraction was lower and early apoptosis higher. The recovered-cell-count mean was slightly higher. | Low-confidence assay-level discordance warning, not proof of biological reversal: the β-gal OD was not normalized per cell or expressed as a positive-cell fraction; treatment formulations differed, including heparin, and independent culture replicate units were unclear. The readout should not automatically be called a validated SA-β-gal-positive-cell measure. [Open full text](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0203936) |
| **Becherucci et al., 2023** — high-starting-platelet HPL versus FBS for bone-marrow MSC expansion | At P5, the HPL condition had more reported population doublings, but a higher SA-β-gal-positive fraction and a lower relative telomere index. | Clear group-level mismatch between manufacturing expansion and state readouts; expansion is not tissue repair or clinical potency. The published chart does not recover donor-level pairing/variance. [Full text and charts](https://jscholaronline.org/full-text/JSCR/5_103/Ex-Vivo-Expansion-of-Bone-Marrow-Derived-Mesenchymal-Stromal-Cells-for-Clinical-use.php) |
| **Suliman et al., 2019** — humanized culture conditions for adult bone-marrow MSCs | In two shared donors, a PL-containing formulation had lower CDKN2A mRNA, while a different AB-plus-FGF formulation produced the strongest qualitative mineralization. | A weak candidate trade-off, not a clean causal comparison: n=2, mineralization was qualitative and the PL formulation also changed heparin/FGF2. [Full text](https://www.nature.com/articles/s41598-019-52442-9.pdf) |

### Overall evidence level

- The current evidence table has 264 link assessments: 152 L0, 109 L1, 3 L2 and 0 L3.
- Three relation rows are classified as biological-unit associations (L2), but none is a paired recipient-cell ageing-marker/function association; they relate product features to cell responses.
- Five rows are coded as group-level discordant; three concern ageing/state-marker comparisons and two concern wound-remodelling transcripts, which are not senescence markers. Row counts are not independent-study prevalence estimates.
- The current corpus cannot estimate how common discordance is across all eligible studies and does not justify universal numerical marker weights or a trained prediction model.
- For the HALOS context, the practical design implication is to define the desired function first, then measure the relevant cellular state and direct function side by side in the same independent donor/product units and at compatible timepoints. Record denominators for per-well assays and separately validate candidates in independent donors.

## Zhou Yang's documented contribution and AI assistance

### Owner-led work and decisions supported by the project record

- Initiated and refined the central question: whether an apparently more youthful ageing marker can give a misleading impression if relevant cellular function does not improve.
- Steered the project toward a comparison of biomarker and function evidence, including whether opposing directions might exist and whether markers should be prioritised according to functional relevance.
- Challenged inferences that exceeded the data, including whether a dry-lab analysis could establish wet-lab function, whether liver developmental data could set a differentiation stop point, and whether a cell-plate assay could be treated as a direct functional readout.
- Asked for source-level verification of key study details, including the provenance of cord versus adult blood products, assay denominator, independent unit, timing and whether markers and functions were actually measured in compatible comparisons.
- Chose to proceed with literature whose full text could be accessed rather than letting publisher barriers halt a bounded first-stage result; logged in through UCL access, enabling retrieval of the Jeong main-article PDF.
- Remains the scientific owner responsible for final source checks, human eligibility decisions and interpretation. The protocol and reports still mark human sign-off and independent review as pending.

### AI-assisted tasks — do not reattribute as solo work

AI tools were used to support bibliographic triage, source discovery, extraction drafting, structured evidence coding, scripting, data validation, and documentation. The code and much of the initial evidence-table/report drafting were produced with AI assistance. The validated output is the project owner's responsibility to inspect; structural validation is not source validation. Do not state that Zhou personally hand-screened all 19,648 records, downloaded all full texts, wrote all analysis code, independently reproduced every result, or completed a two-reviewer systematic review.

## Possible personal-statement narrative spine

Use this as a factual sequence, not as a ready-made paragraph:

1. **Question:** In ageing-related cell culture, a molecular readout can look better without demonstrating useful function.
2. **Action:** Zhou turned that concern into an evidence-mapping question about human blood-derived interventions and recipient-cell ageing markers versus measured performance.
3. **Reasoning:** Rather than count markers as equally informative or assume “younger” means “better,” the project separates product composition, recipient-cell state and distinct functional outcomes, then grades the evidence from group co-response to independent prediction.
4. **Concrete learning:** The source-checked Caseiro and Becherucci examples required qualifying the tempting headline: one is an assay-denominator warning; the other compares manufacturing expansion with senescence-state readouts, not tissue repair.
5. **Connection to HALOS:** This work motivates measuring the intended function alongside candidate state markers, with matched biological units, explicit assay denominators and independent donor validation. It shows how computational evidence synthesis can sharpen a wet-lab product-screening design, while not claiming to test HALOS itself.

## Safe claim bank

| Safer wording | Avoid |
|---|---|
| “I initiated an independent, AI-assisted evidence-mapping project…” | “I completed a systematic review…” |
| “I developed/refined the question and evidence framework with AI-assisted support…” | “I independently screened 19,648 papers…” |
| “I assembled a structured register with 222 study/review records, 248 contrasts, 611 outcome rows and 264 link assessments.” | “I analysed 222 independent studies” or presenting the row totals as effect estimates |
| “The current map contains group-level examples of co-response and mismatch, but no recipient-ageing-marker/function evidence at L2/L3.” | “I proved that ageing biomarkers are unreliable” or “SA-β-gal predicts cell function” |
| “The work suggests a testable design principle for future HALOS-relevant experiments.” | “My findings validated or improved HALOS's product.” |
| “I used an autoresearch-inspired bounded workflow for transparent processing checks.” | “I used autonomous AI to discover biological mechanisms” or “I ran Karpathy's model-training benchmark.” |

## Current limitations and next steps

1. Finish full-text decisions and reconcile screening denominators and source-study families.
2. Complete human adjudication of inclusion decisions and every highlighted case; independently check selection and critical extraction fields.
3. Freeze a human-verified set before making any claim about extraction accuracy or agent performance.
4. For each eligible marker/function contrast, confirm exact cell/product source, donor/pool counts, assay timing, measurement denominator, experimental unit and model level.
5. Keep the output as an evidence map unless suitable paired raw data are found. Do not train numerical marker weights without enough comparable biological-unit data and independent validation.
6. If using the project in an application, identify the stage honestly and refresh project/repository counts immediately before submission.

## Files and sources

- [Project README](README.md)
- [Protocol](protocol.md)
- [Evidence dictionary](data-dictionary.md)
- [Screening flow](results/screening-flow.md)
- [Current stage-one conclusion](results/stage-1-conclusion-2026-12-06-zh.md)
- [Accessible-full-text focused synthesis](results/accessible-literature-synthesis-2026-12-06-zh.md)
- [Jeong full-text extraction](results/full-text-extraction-40313215.md)
- [Priority full-text audit](results/priority-full-text-audit-2026-12-06.md)
- [Readout recommendations for a future experiment](results/readout-recommendations.md)
- [Machine-readable evidence tables](data/)

**Suggested prompt to the next assistant:** “Use this briefing as a source of facts for a personal statement about my fit for the Cambridge HALOS iCASE. First ask me for the target course/word limit and relevant personal experiences if missing. Keep my contribution separate from AI-assisted tasks, make no claim that I performed wet-lab experiments, and do not describe this ongoing evidence map as a completed systematic review or proof that any HALOS product works. Show me the evidence-to-sentence mapping before producing a final draft.”
