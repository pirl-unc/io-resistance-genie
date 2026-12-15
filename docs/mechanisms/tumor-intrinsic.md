# Tumor-intrinsic signaling

## Confidently known

- <span class="sp sp-human">human</span> **STK11/LKB1 co-mutation with KRAS in lung adenocarcinoma drives primary PD-1/PD-L1 resistance** despite TMB-intermediate/high status (Skoulidis 2018)[^pmid:29773717]. The "KL" subgroup had ORR 7.4% vs 35.7% for KRAS/TP53-comutated ("KP") tumors; replicated in multiple subsequent NSCLC cohorts and used in trial stratification.
- <span class="sp sp-human">human</span> **PTEN loss drives ICI resistance** in melanoma via PI3K-AKT activation, VEGF/CCL2 secretion, reduced autophagy-dependent killing, and reduced CD8 infiltration (Peng 2016)[^pmid:26645196]. Replicated in melanoma and pan-cancer.

<!-- STUDY-TABLE:START page=tumor-intrinsic tier=established -->
### Human-study evidence

| Study | N | Feature | Effect | 95% CI / p | Method |
|---|---:|---|---|---|---|
| [Skoulidis 2018](https://pubmed.ncbi.nlm.nih.gov/29773717/) | SU2C + CheckMate-057 KRAS-mutant NSCLC ICI cohorts | STK11/LKB1 co-mutation (KL subgroup) | ORR KL 7.4% vs KP 35.7% (SU2C); 0% vs 57.1% (CheckMate-057) | P<0.001 | targeted/WES + clinical correlation |
| [Peng 2015](https://pubmed.ncbi.nlm.nih.gov/26645196/) | n=39 (small melanoma anti-PD-1 cohort) | tumor PTEN loss | CD8 infiltration / PFS direction reduced intratumoral CD8, worse PFS | — | IHC + clinical correlation |
<!-- STUDY-TABLE:END -->


## Contradictions / surprises

- <span class="sp sp-mouse">mouse</span> **WNT/β-catenin activation — strong mouse biology, weaker clinical signal.** Spranger 2015 established that melanoma β-catenin activation excludes CD103+ Batf3+ DCs via reduced CCL4[^pmid:25970248]. Clinical cohorts show weaker, more context-dependent correlations. WNT-inhibitor + ICI combinations have been limited by toxicity; β-catenin status is not a clinical biomarker.
- <span class="sp sp-human">human</span> **PBRM1 LOF as ICI sensitizer in ccRCC has not replicated.** Miao 2018[^pmid:29301960] found PBRM1 LOF enriched in responders in two cohorts. Subsequent CheckMate-009/010/025 (Braun 2020 Nat Med) and IMmotion analyses did not confirm the predictive value.
- <span class="sp sp-human">human</span> **IPRES signature underperformed as an independent predictor.** Hugo 2016[^pmid:26997480] defined an EMT/wound-healing/ECM/angiogenesis transcriptional signature in innately resistant melanoma. Subsequent validation has been mixed — IPRES overlaps heavily with TGF-β and stromal signatures and adds little above CD8, PD-L1, TMB, or pan-fibroblast measures.
- <span class="sp sp-human">human</span> **BRCA2 association with ICI response did not replicate** (from the same Hugo paper).

<!-- STUDY-TABLE:START page=tumor-intrinsic tier=contested -->
### Human-study evidence

| Study | N | Feature | Effect | 95% CI / p | Method |
|---|---:|---|---|---|---|
| [Miao 2018](https://pubmed.ncbi.nlm.nih.gov/29301960/) | n=98 (discovery n=35 + validation n=63 ccRCC on anti-PD-1 ± anti-CTLA-4) | PBRM1 LOF | clinical-benefit enrichment enriched among responders | P=0.012 (discovery); P=0.0071 (validation) | WES |
| [Hugo 2016](https://pubmed.ncbi.nlm.nih.gov/26997480/) | n=38 (pretreatment melanoma biopsies on anti-PD-1) | IPRES transcriptional signature (EMT / ECM / angiogenesis / wound-healing) | response direction IPRES-high enriched among non-responders | — | bulk RNA-seq + WES |
<!-- STUDY-TABLE:END -->


## Suspected but unconfirmed

- <span class="sp sp-mouse">mouse</span> **Lactate → AARS1 → PD-L1 K280 lactylation stabilizes PD-L1 against HUWE1-mediated degradation**[^pmid:41864972] — but **exogenous lactate paradoxically enhances anti-PD-L1 efficacy preclinically.** The paradox must be reconciled before clinical translation. Directly implicates metabolic inputs in checkpoint protein turnover.
- <span class="sp sp-mouse">mouse</span> **HILPDA-sustained KLF5-driven fatty acid synthesis palmitoylates PD-L1 at Cys272**, stabilizing membrane PD-L1[^pmid:41876831]. TRIM21 engagement by fenretinide degrades HILPDA and restores anti-PD-1 efficacy in breast cancer mouse models. A post-translational PD-L1 regulatory layer distinct from transcriptional control. Preclinical; single tumor type; fenretinide has prior clinical exposure which helps translation.
- <span class="sp sp-human">human</span> **NOTCH3 → RBPJ → PVR → TIGIT** in CRC[^pmid:41808828]: tumor-intrinsic NOTCH3 transcriptionally upregulates PVR, engaging TIGIT on CD8 cells. Low/mutant NOTCH3 predicts better ICB survival in 102-patient + MSKCC cohorts. No pharmacologic NOTCH3 inhibitor tested in vivo.

<!-- STUDY-TABLE:START page=tumor-intrinsic tier=suspected -->
### Human-study evidence

| Study | N | Feature | Effect | 95% CI / p | Method |
|---|---:|---|---|---|---|
| [Ma 2026](https://pubmed.ncbi.nlm.nih.gov/41808828/) | n=102 (institutional CRC cohort + MSKCC pan-cancer validation) | NOTCH3 mutation or low expression | OS direction improved on ICB | — | targeted sequencing + IHC + RNA-seq |
<!-- STUDY-TABLE:END -->


## Emerging

- <span class="sp sp-mouse">mouse</span> **PKMYT1 inhibition with clinical-grade RP-6306 activates cGAS-STING in castration-resistant prostate cancer**[^pmid:41617394]. Type I/II IFN signaling upregulates CCL5/CXCL10, enhances CD8 infiltration, and potentiates anti-PD-L1 in syngeneic models. Prostate cancer has been stubbornly ICI-refractory; a druggable cell-cycle-kinase–innate-sensing connection is clinically provocative.
- <span class="sp sp-mouse">mouse</span> <span class="sp sp-invitro">in vitro</span> **Common TP53 mutations (G242V, S258I) in CRC selectively retain mTORC1-suppressive function, driving autophagy-mediated resistance to IFN-γ/TNF-α apoptosis and anti-PD-1 therapy**[^doi:10.1038/s41419-026-09067-4]. CRISPR deletion of mutant Trp53 in MC38 CRC cells restores mTORC1, reduces autophagy, markedly increases CD8+ TIL infiltration and clonal expansion, and reduces Tregs; pharmacological mTOR activation or autophagy inhibition phenocopies sensitization to ICI. Human CRC cell lines confirm regulation of the same mTORC1 inhibitor gene sets. Two specific mutations characterized (G242V, S258I); generalizability to all p53 mutants and to MSS CRC (MC38 is MSI-H) not yet established. Identifies a druggable vulnerability — mTOR activation or autophagy inhibition — for combining with ICI in the most common mutation in MSS CRC.

- <span class="sp sp-mouse">mouse</span> <span class="sp sp-human">human</span> **TMEM87A maintains Golgi apparatus pH homeostasis to suppress ferroptosis and confer resistance to PD-1 blockade**[^doi:10.1038/s43018-026-01156-9]. TMEM87A ablation sensitizes tumours to anti-PD-1 in preclinical models; high TMEM87A IHC expression correlates with worse ICI outcomes in patients. Extends the ferroptosis–ICI resistance connection from IFN-γ/lipid peroxidation pathways to Golgi-level pH control as a tumour-intrinsic mechanism.

- <span class="sp sp-mouse">mouse</span> <span class="sp sp-human">human</span> **Tumor-cell P2RY2 senses immunotherapy-induced extracellular ATP to drive COX1/COX2-PGE2 immunosuppression — an adaptive resistance circuit amplified by ICI-induced cell death**[^doi:10.1016/j.immuni.2026.06.006]. eATP released from dying cells during ICI signals through P2RY2 on surviving tumor cells, upregulating COX1/2 and re-establishing intratumoral PGE2-mediated immunosuppression. Genetic or pharmacological P2RY2 inhibition reduces baseline PGE2, remodels the TME, and reverses resistance to CAR-T, TCR-T, checkpoint blockade, and TIL therapies across CRC, pancreatic, and melanoma models. An anti-P2RY2 mAb enhanced melanoma patients' immune cells' ability to kill their own tumor cells ex vivo (Hu et al. 2026, Immunity). Mechanistically distinct from canonical B2M/JAK LOF resistance — P2RY2 creates adaptive (on-treatment) immunosuppression upstream of COX/PGE2 in direct response to therapy-induced cell death, representing a positive feedback loop that worsens with each round of ICI-mediated killing.

- <span class="sp sp-mouse">mouse</span> <span class="sp sp-human">human</span> **TRAILshort, a dominant-negative TRAIL splice variant expressed by cancer cells, disrupts TCR signaling via SHP-1-mediated ZAP-70 dephosphorylation, impairing T cell tumor recognition and blocking CAR-T cell activity**[^doi:10.1172/jci194449].
- <span class="sp sp-human">human</span> <span class="sp sp-mouse">mouse</span> **Tumor-intrinsic SIRPα, transcriptionally activated by YY1, drives anti-PD-1 resistance in esophageal squamous cell carcinoma via two parallel mechanisms: YY1-SIRPα-PI3K/AKT suppresses caspase-dependent apoptosis, and a separate CD47-independent arm promotes T-cell exhaustion; AAV9-delivered shSIRPα + pembrolizumab shows efficacy in humanized mouse models** (2026, BMC Medicine)[^doi:10.1186/s12916-026-05213-z]. Validated in 322 ESCC tumor samples and 21-sample scRNA-seq cohort. Reframes SIRPα — canonically studied as a myeloid immunoreceptor in the CD47/SIRPα phagocytosis axis — as a tumor-cell–intrinsic PI3K/AKT-survival and T-cell-exhaustion driver with a YY1-dependent transcriptional program orthogonal to myeloid-checkpoint biology. TRAILshort binds DR5 on T cells, recruits SHP-1 phosphatase, and dephosphorylates ZAP-70 (characterized by phosphoproteomics); in humanized mouse models, TRAILshort promotes tumor persistence and antagonizes CAR-T therapy; blocking TRAILshort restores T cell activity. TRAILshort RNA is elevated in human neoplasms. Identifies a previously unknown dual function of TRAILshort — beyond inhibiting TRAIL-induced apoptosis — as a tumor-secreted direct TCR signaling inhibitor, mechanistically orthogonal to all known checkpoint and resistance mechanisms (Jalali et al. 2026, JCI).
- <span class="sp sp-human">human</span> **Serial multi-omics of 42 biopsies (34 melanoma patients) reveals gene dosage–driven tumor–immune co-evolution as the mechanism of acquired ICB resistance: CNV enrichment in immune-evasion gene regions and CD58–CD2 contact axis erosion as the dominant resistant-clone fingerprint** (Fan et al. 2026, Cell Reports Medicine)[^pmid:43132035]. Prolonged ICB treatment drives progressive stem-like T cell depletion and terminal exhaustion accumulation. Demonstrates that copy-number gains — not only point mutations — are the evolutionary currency of acquired ICB resistance in human serial biopsies, with the CD58–CD2 T cell contact axis as the convergent co-evolution feature distinguishing ICB-resistant from ICB-sensitive tumor clones. Orthogonal to canonical B2M/JAK LOF acquired resistance and entinostat-reversible M2 TAM reprogramming (Zaidi et al.).
- <span class="sp sp-mouse">mouse</span> <span class="sp sp-invitro">in vitro</span> **CLDN6-high tumor cells suppress STING-mediated innate immune sensing via mutual exclusivity, conferring ICI resistance; TGF-β enriches the CLDN6-high immunosuppressive subset; STING restoration converts resistant tumors to anti-PD-1-responsive** (Yang et al. 2026, Cell Reports)[^pmid:43142635]. CLDN6-high cells show suppressed type I IFN signaling while CLDN6-low/negative cells retain STING and higher IFN pathway activity. TGF-β drives CLDN6-high enrichment, mechanistically bridging TGF-β-driven resistance to STING/IFN suppression via a single tumor-cell phenotypic axis. Orthogonal to ADAR1 dsRNA editing, UEIS-TBK1 condensates in TAMs, and PKMYT1 cGAS activation as other innate-sensing suppression entries in this synthesis.

<!-- STUDY-TABLE:START page=tumor-intrinsic tier=emerging -->
### Human-study evidence

| Study | N | Feature | Effect | 95% CI / p | Method |
|---|---:|---|---|---|---|
| [Li 2026](https://doi.org/10.1038/s43018-026-01156-9) | Retrospective IHC cohorts across melanoma, CRC, HCC; patient N not specified in available abstract | Tumoral TMEM87A protein expression (IHC) | ICI response direction TMEM87A high → worse ICI response and survival outcome | — | IHC + clinical outcome correlation |
| [(authors 2026](https://doi.org/10.1186/s12916-026-05213-z) | n=322 (322 ESCC tumor samples + 161 paracancerous tissues + 21-sample scRNA-seq cohort) | Tumor-intrinsic SIRPα expression (YY1-driven) | OS/ORR correlation High SIRPα associated with anti-PD-1 resistance (validated across multiple ESCC datasets) | — | IHC + scRNA-seq + WES |
| [Fan 2026](https://pubmed.ncbi.nlm.nih.gov/43132035/) | n=34 (34 patients, 42 biopsies (serial; acquired ICB-resistance, melanoma)) | ICB-resistant tumor clone enrichment for CNV in immune-evasion gene regions; CD58-CD2 contact axis erosion as co-evolution fingerprint | — | — | snRNA-seq + TCR-seq + lpWGS (serial biopsies) |
<!-- STUDY-TABLE:END -->


## Theme

The emerging literature in this period is heavily focused on **post-translational regulation of PD-L1** (palmitoylation, lactylation) as a distinct layer from transcriptional control. If these preclinical mechanisms yield clinical PTM-modulating strategies, they would complement rather than replace PD-L1-targeting antibodies. None is clinical yet.

---

[^pmid:29773717]: Skoulidis 2018 Cancer Discov. [Link](https://pubmed.ncbi.nlm.nih.gov/29773717/).
[^pmid:26645196]: Peng 2016 Cancer Discov. [Link](https://pubmed.ncbi.nlm.nih.gov/26645196/).
[^pmid:25970248]: Spranger 2015 Nature. [Link](https://pubmed.ncbi.nlm.nih.gov/25970248/).
[^pmid:29301960]: Miao 2018 Science. [Link](https://pubmed.ncbi.nlm.nih.gov/29301960/).
[^pmid:26997480]: Hugo 2016 Cell IPRES. [Link](https://pubmed.ncbi.nlm.nih.gov/26997480/).
[^pmid:41864972]: AARS1 PD-L1 K280 lactylation. [Link](https://pubmed.ncbi.nlm.nih.gov/41864972/).
[^pmid:41876831]: HILPDA-KLF5 PD-L1 palmitoylation. [Link](https://pubmed.ncbi.nlm.nih.gov/41876831/).
[^pmid:41808828]: NOTCH3-PVR-TIGIT. [Link](https://pubmed.ncbi.nlm.nih.gov/41808828/).
[^pmid:41617394]: PKMYT1-cGAS-STING in CRPC. [Link](https://pubmed.ncbi.nlm.nih.gov/41617394/).
[^doi:10.1038/s43018-026-01156-9]: Li 2026 Nature Cancer — TMEM87A maintains Golgi pH homeostasis to suppress ferroptosis; ablation potentiates PD-1 blockade; TMEM87A high → worse ICI outcomes. [Link](https://doi.org/10.1038/s43018-026-01156-9).
[^doi:10.1016/j.immuni.2026.06.006]: Hu et al. 2026 Immunity — tumor-cell P2RY2 senses immunotherapy-induced eATP to drive COX1/COX2-PGE2 adaptive resistance; P2RY2 inhibition reverses resistance to CAR-T, TCR-T, checkpoint blockade, and TIL therapies in CRC, pancreatic, and melanoma models; anti-P2RY2 mAb enhances ex vivo tumor killing with patient immune cells. [Link](https://doi.org/10.1016/j.immuni.2026.06.006).
[^doi:10.1038/s41419-026-09067-4]: Labani-Motlagh & Lu 2026 Cell Death & Disease — mutant TP53 (G242V, S258I) retains mTORC1-suppressive function driving autophagy-dependent resistance to IFN-γ/TNF-α apoptosis and anti-PD-1 in CRC; Trp53 deletion increases CD8+ TIL clonal expansion and reduces Tregs; mTOR activation or autophagy inhibition sensitizes to ICI; human CRC cell line validation. [Link](https://doi.org/10.1038/s41419-026-09067-4).
[^doi:10.1172/jci194449]: Jalali et al. 2026 JCI — TRAILshort TRAIL splice variant; DR5-SHP-1-ZAP-70 TCR disruption mechanism; humanized mouse models; TRAILshort elevated in human cancers; blocks CAR-T; anti-TRAILshort restores T cell immunity. [Link](https://doi.org/10.1172/jci194449).
[^doi:10.1186/s12916-026-05213-z]: 2026 BMC Medicine — tumor-intrinsic SIRPα activated by YY1 in ESCC; YY1-SIRPα-PI3K/AKT suppresses apoptosis; CD47-independent T-cell exhaustion arm; validated in 322+161 ESCC samples + 21-sample scRNA-seq; shSIRPα-AAV9 + pembrolizumab efficacious in humanized mouse models. [Link](https://doi.org/10.1186/s12916-026-05213-z).
[^pmid:43132035]: Fan et al. 2026 Cell Reports Medicine — serial snRNA-seq + TCR-seq + lpWGS of 42 biopsies (34 melanoma patients); CNV enrichment in immune-evasion gene regions; CD58–CD2 contact axis erosion as acquired ICB resistance co-evolution fingerprint; stem-like T cell depletion and terminal exhaustion under prolonged treatment. [Link](https://pubmed.ncbi.nlm.nih.gov/43132035/).
[^pmid:43142635]: Yang et al. 2026 Cell Reports — CLDN6-high tumor cell subset drives ICI resistance via CLDN6–STING mutual exclusivity; TGF-β enriches CLDN6-high population; STING restoration sensitizes to anti-PD-1. [Link](https://pubmed.ncbi.nlm.nih.gov/43142635/).
