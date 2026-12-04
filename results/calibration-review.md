# Source audit of the six calibration rows

Codex checked the source passages on 2 December 2026. Zhou Yang approved the two coding decisions below. The source audit remains attributable to Codex.

| Row | Recorded observation | Location and coding |
|---|---|---|
| 1 | Three full-thickness human skin samples from cosmetic surgery. The paper reports four parallel cultures in its MTT tables. | [Materials and methods and Tables 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5506355/). Record skin samples = 3. The number of distinct people represented in each comparison is unclear. |
| 2 | PRP was prepared from adult peripheral blood and umbilical cord blood. | [PRP preparation](https://pmc.ncbi.nlm.nih.gov/articles/PMC5506355/). Record each source as a separate PRP exposure. |
| 3 | Methods assign crystal violet to proliferation and MTT to viability. Both results tables label the proliferation data as MTT. Crystal violet was also used to quantify cells migrating through inserts. | [Methods, Tables 1–2 and migration assay](https://pmc.ncbi.nlm.nih.gov/articles/PMC5506355/). Code table values as MTT metabolic signal, interpreted by authors as proliferation. Treat the separate crystal-violet growth result as unlocated. |
| 4 | Figure 3 reports n=5. The identity of the five units and their correspondence with the Figure 2 cell-count or colony experiments are unclear. | [Guo, Figs. 2–3, Methods 2.1 and 2.3](https://www.youngplasmastudy.com/_files/ugd/46d7c6_5dca69f90d1d4be98672843150d2dbf7.pdf). Store caption n separately from independent donor n. Group response only. |
| 5 | Cord blood, peripheral blood and recipient oral tissue each have reported n=6. The authors describe pooling lysates after centrifugation. The number of independently prepared pools per source is unspecified. | [Azmi, Methods, sample collection and PL preparation](https://pmc.ncbi.nlm.nih.gov/articles/PMC10058190/). Code source-specific pooling and unknown independent product-batch n. |
| 6 | Late HAS and CPRP treatment raised cell-number-normalized IL-8 versus FCS. Figure S4c describes a fall in living-cell counts and S4d reports lower viability. | [Kühnel, Fig. 9d, section 3.4.4 and Fig. S4c–d caption](https://www.mdpi.com/1467-3045/46/3/122). Preserve each observed direction and its comparator. Normalization uses the mean cell number. The group observations alone leave the marker–function association unresolved. |

Approved decisions. Standalone MTT is a proximal proliferation proxy. Claims of directional disagreement require a justified direction of improvement in the relevant model. The normalized IL-8 example remains unresolved.

## Additional source checks for the processing benchmark

| Example | Reference answer for the check | Source |
|---|---|---|
| Numeric supplement | Extract the viable fraction and its uncertainty as reported. Preserve day 5, the comparator formulation and the one pool of 12 donations. | [Caseiro, S4 Table, Figure 8B and Methods 2.9](https://doi.org/10.1371/journal.pone.0203936) |
| Chart labels | Read 2.2 versus 0.8 population doublings at passage 5 from printed chart labels. Preserve treatment order and chart location. | [Becherucci, Chart 3](https://doi.org/10.17303/jscr.2023.5.103) |
| Repeated measures | Retain seven recipient donors as the study donor count. Store the reported analysis n=420 separately from donor count. | [Becherucci, Methods and Charts 3 and 6](https://doi.org/10.17303/jscr.2023.5.103) |
| Different controls | Link immune proliferation to activated PBMCs without MSCs and β-gal to the hydrogel group comparison. The reported immune estimate cannot be reused for PRP versus fibrin. | [Trivanovic, Figures 1B and 3B](https://doi.org/10.1007/s12015-022-10471-4) |
| Candidate holdout study | Leave Banakh outside any extraction tuning set. Before using it to audit extraction, verify the time windows, the number of independent pools and the distinction between 2D cell growth and 3D skin barrier. | [Banakh, Figures 1–2 and Results](https://doi.org/10.1007/s00441-022-03698-7) |

The added cases are source-checked drafts. The fixture and the independent audit set await human verification before an extraction accuracy benchmark.
