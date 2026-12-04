# Search and novelty log

**Search update, 2 December 2026.** Eight exact PubMed and Europe PMC searches are archived with checksums in data/searches.csv. They returned 33,428 hits across queries and 19,648 screening records after identifier matching. All three prespecified calibration articles were retrieved. Earlier search-status descriptions below refer to the feasibility pilot.

The cord-product title triage covers 155 records. Abstracts were read for the first 21. Six open full texts were archived and checked. See results/cord-abstract-screen.csv, results/cord-fulltext-notes.md and results/calibration-review.md. Human eligibility review and the full screening queue remain open. The Jeong publisher page lists two supplements. Both download requests returned HTTP 403.

## Status

The initial material below came from targeted discovery. On 2 December 2026, the exact Europe PMC queries Q005–Q007 and refined query Q014 were also run in the web interface and their displayed hit counts recorded in `data/searches.csv`. The raw citations were not archived and no full title/abstract screening was completed. PubMed queries remain pending because the interface presented a browser verification page. This is a search feasibility pilot, not a complete systematic search and not evidence of exhaustive retrieval.

## Candidate query families

Formal searches will be run and archived as three independent concepts:

1. Human fibroblast/MSC × human blood-derived culture product × ageing/senescence/rejuvenation.
2. Human fibroblast/MSC × umbilical cord/fetal/neonatal plasma or platelet product.
3. Human fibroblast/MSC × serum/plasma/platelet lysate × function, proliferation, migration, differentiation, wound repair or stem-cell performance.

Database syntax must be adapted and the exact executed query retained. Search calibration must recover Lohmann et al. 2012, Muraglia et al. 2024 and Cavallini et al. 2025.

## Seed records inspected during discovery

| Record | Why it matters | Initial evidence/limit | Primary source |
|---|---|---|---|
| Lohmann et al. 2012, human platelet lysate donor age and MSC outcomes | Multi-endpoint pilot with 31 individual HPL donors | Expansion and SA-β-gal moved in an age-consistent direction; osteogenic but not adipogenic differentiation showed the same age pattern; do not collapse functions | [DOI](https://doi.org/10.1371/journal.pone.0037839) |
| Muraglia et al. 2024, young/old human plasma | Product proteins plus cell-growth assay | Plasma groups differed in proliferation and selected inflammatory proteins; array used four young and four old samples, and authors caution that coincidence is not causation | [DOI](https://doi.org/10.3389/fbioe.2024.1408499) |
| Cavallini et al. 2025, young serum and skin/BM MPS | Tests context dependence of marker/function effects | Skin alone: clocks and Ki67 did not differ; BM co-culture: young serum accompanied lower skin clocks and higher Ki67; Ki67 is a proxy; much non-proteomic data available on request | [DOI](https://doi.org/10.18632/aging.206288) |
| Jeong et al. 2025, umbilical cord blood plasma and oxidatively stressed dermal fibroblasts | Closest cord plasma source and human dermal fibroblast | Abstract reports ROS, senescence and proliferation; verify whether repair is direct function and whether treatment prevents or reverses insult | [PMID](https://pubmed.ncbi.nlm.nih.gov/40313215/) |
| Kondo et al. 1988, human serum donor age and fibroblast proliferation | Direct human fibroblast and ageing-related product comparison | The abstract reports little inhibition of proliferation by old serum and no greater stimulation of elderly-donor skin fibroblasts by young serum; null findings are not equivalence evidence | [PMID](https://pubmed.ncbi.nlm.nih.gov/3169131/) |
| Kondo et al. 1989, human serum donor age and fibroblast migration | Functional endpoint distinct from proliferation | Older serum tended to be more inhibitory for fetal lung fibroblast migration, with a reported sex-specific significant difference; this study did not pair an ageing marker with migration | [PMID](https://pubmed.ncbi.nlm.nih.gov/2725068/) |
| Guo et al. 2023, young human PRP and aged BMSCs | Aged recipient MSCs with in-vitro marker and direct-function outcomes; animal outcomes kept separate | Full text checked: p16/p21/SA-β-gal group responses co-occurred with direct cell-count and clonogenic outcomes. Donor/replicate hierarchy is unclear; no paired marker–function association is reported; rat outcomes remain cross-species | [PMID](https://pubmed.ncbi.nlm.nih.gov/37150499/) |
| Oral mucosal fibroblast comparison of cord and peripheral platelet lysate, 2023 | Cord-source comparison, proliferation and scratch closure | Full text checked: six cord-blood and six adult donors were pooled by source; independent batch count was unspecified; optimized doses differed, and scratch closure was not separated from proliferation. PDGF-BB and matrix transcripts were measured, but no recipient ageing marker was reported | [PMCID](https://pmc.ncbi.nlm.nih.gov/articles/PMC10058190/) |
| Buscemi et al. 2024, pooled cord blood platelet lysate | Human primary fibroblast proliferation and other cell functions | Cord blood platelet lysate, not cord plasma; no ageing readout in abstract; useful for function-only coverage and source specificity | [DOI](https://doi.org/10.2450/BloodTransfus.755) |
| Tong et al. 2025, cord blood-derived platelet-rich plasma coating | Cord-derived product tested on human dermal fibroblasts and cord-derived MSC | Coating/gel context differs from soluble supplement; map function and recipient provenance separately | [DOI](https://doi.org/10.1186/s40001-025-02388-8) |
| Hoeving et al. 2020, human serum/plasma and adult cardiac stem cells | Marker/function co-response and age/sex RNA-seq | Proliferation/metabolism and senescent-cell outcomes reported; transcriptome varied by donor age/sex while proliferative response was described as age/sex independent | [DOI](https://doi.org/10.3390/cells9061472) |
| Cardiac stem-cell serum-induced migration, 2021 | Mechanistic functional migration endpoint | P38/Hsp27 mechanism with single-cell migration; adjacent cell type and no ageing-marker panel | [DOI](https://doi.org/10.3390/biology10080708) |
| Human plasma-derived EVs in healthy ageing, 2024 | Human plasma vesicles and recipient fibroblast proliferation | Small donor count and exploratory; EV identity markers are not recipient-cell ageing markers | [Article](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2024.1355380/full) |
| HPL rescue of high-passage/senescent MSCs, 2013 | Treatment after culture-associated deficit with senescence marker and growth | Candidate recovery evidence; verify repeated-passage structure and marker source | [PMID](https://pubmed.ncbi.nlm.nih.gov/23981539/) |
| Serum from older adults and human hippocampal progenitor cells, 2021 | Molecular ageing markers and cell outcomes | Outside primary cell types; adjacent evidence only unless scope is amended | [DOI](https://doi.org/10.14336/AD.2021.0409) |
| Cord plasma proteins and aged-mouse hippocampal function, 2017 | Mechanistic factor example with functional endpoint | Animal recipient; adjacent mechanism evidence only | [DOI](https://doi.org/10.1038/nature22067) |
| Gill et al. transient reprogramming, 2022 | Biomarker/function discordance example | Not a blood-product intervention; contextual evidence only | [DOI](https://doi.org/10.7554/eLife.71624) |
| Kühnel et al. blood-derived products in senescent human dermal fibroblasts, 2024 | Full-text example with markers and cellular performance measured at different treatment stages | Late treatment increased IL-8 while cell counts and viability fell; one HDF line, pooled blood products, and group-level outcomes only | [PMCID](https://pmc.ncbi.nlm.nih.gov/articles/PMC10968991/) |
| Oh et al. leukocyte-rich PRP in senescent fibroblasts, 2026 | Product composition, signalling, proliferation proxy and collagen output in one study | Higher CCL1 and downstream endpoints co-occurred across treatment groups; unit pairing and replicate counts are unclear and the CCL1–CCR8 mechanism was not perturbed | [PMCID](https://pmc.ncbi.nlm.nih.gov/articles/PMC13410191/) |

## Review overlap

- Palombella et al. 2022 included 35 studies of human platelet lysate versus fetal bovine serum in BMSC/ASC culture, with proliferation as primary outcome and a broad set of secondary cell properties. [Review](https://doi.org/10.1186/s13287-022-02815-1)
- Watanabe et al. 2026 reviewed human MSC senescence across chronological ageing, serial passage and inflammatory induction, with regenerative functions including proliferation, differentiation, migration, immune response and tissue repair. [Review](https://doi.org/10.1007/s10522-026-10501-5)
- An older systematic review also addresses HPL substitution in hMSC expansion. [Review](https://doi.org/10.1186/s12967-020-02489-4)

The current gap hypothesis is narrower: existing work may co-report markers and functions, but may rarely test whether paired biological-unit marker values associate with or predict functional outcomes across products or donors. This remains a hypothesis until the review methods, included studies and outcome-level links are compared in full.

## Evidence already warning against simplistic weighting

- In the 2012 HPL study, donor age was associated with lower expansion and more SA-β-gal, but the same age relationship did not hold for adipogenic differentiation. This motivates keeping functions separate; the current data do not establish a general marker weight.
- In the 2024 plasma study, the authors explicitly caution that higher inflammatory proteins and lower plasma-supported growth coincided but were not shown to be causally linked.
- In the 2025 skin/BM MPS, the same serum comparison produced null skin-clock and Ki67 results in skin-only culture, then coupled clock/Ki67 changes in co-culture. This makes assay context a first-class field.
- In transient reprogramming, methylation/transcriptional clock responses did not track migration in a separate intervention class. This will remain contextual evidence rather than being mixed into the blood-product synthesis.

## Pilot update: 2 December 2026

Targeted web/PubMed discovery queries verified bibliographic records for Jeong 2025 and Kondo 1988/1989 and checked their abstracts. Europe PMC web-interface searches Q005, Q006, Q007 and Q014 displayed 1,076, 155, 11,638 and 700 results, respectively. Q006 returned the cord-plasma/fibroblast candidate Jeong et al.; Q014 surfaced the 2024 Kühnel and 2026 Oh studies. No raw Europe PMC exports were verified or saved, and the result lists were not fully screened. PubMed queries could not be run through the browser because a verification page blocked access. The Kondo studies reinforce that proliferation and migration must remain separate functions; neither reports a recipient ageing marker paired to those functions.

The full-text pilot now includes Guo et al. and Azmi et al. Guo et al. report group-level p16/p21/SA-β-gal changes alongside direct cell-count and clonogenic outcomes in aged human BMSCs treated with young- or older-donor PRP. The donor/replicate hierarchy is unclear and no paired marker–function association is reported. Kühnel et al. measured SASP and cell-count outcomes in the same late-treatment conditions: IL-8 increased while living-cell counts and viability declined. This is a matched group response in one induced-senescence model, not evidence that IL-8 predicts performance across biological units or that treatment improves tissue repair. Oh et al. provide group-level co-responses in signalling, CCK-8 and collagen outputs, but product/recipient pairing is unclear and reported replicate counts conflict. Azmi et al. compared cord and adult platelet lysates in oral mucosal fibroblasts; each source was pooled from six donors into one product pool, optimized doses differed, and no recipient ageing marker was measured. The pilot now contains 19 link assessments: 9 L0 and 10 L1, with no L2 association or L3 prediction. Of the L1 rows, 7 are group-level co-responses, 3 have unresolved biological direction. These counts describe this selected pilot, not the literature as a whole.

## Search export check: 2 December 2026

The refined Europe PMC Q014 page was reopened to confirm that the interface still returned 700 records. Its first relevance-ranked page contained several records outside the intended primary scope, so the raw list must be screened rather than treated as 700 eligible studies. A CSV export for the 700-record set was initiated from the interface, but the downloaded file and checksum could not be verified in the writable project folder. Q014 therefore remains `executed_no_export`; no PRISMA screening denominator or exclusion count is reported. The PubMed searches also remain unexecuted. The full database-search and screening stage is still outstanding.

## Feasibility decision

The feasibility gate is **provisionally met for continuing the comparative evidence map**, not for fitting associations or assigning weights. Three independent study families currently provide interpretable group-level marker/direct-cell-output contrasts: Guo et al. report recipient senescence-marker and cell-count/clonogenic co-responses; Kühnel et al. report opposite raw changes in IL-8 and cell count; and Oh et al. report recipient signalling changes alongside collagen-I output. Oh's matrix output is not a tissue-repair assay, and its replicate reporting and biological-unit matching remain uncertain. This gate is a pilot decision under the protocol's broad direct-cell-output definition; it must be revisited after the full search and screening. It does not establish that marker changes predict function. No L2/L3 evidence is present and no biomarker weights are justified.
