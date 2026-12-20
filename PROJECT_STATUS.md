# PD Gut Microbiome — Project Status

Last updated: 28 November 2026

## 1. Research objective

Investigate gut microbiome alterations associated with Parkinson's disease through an integrated computational analysis of 16S rRNA sequencing, shotgun metagenomics, machine learning and genome-scale metabolic modelling.

## 2. Computational environment

- Repository: PD_Gut_Microbiome
- Conda environment: pd_microbiome
- Python: 3.11.16
- Git branch: main
- Current known commit: 34e43a1

## 3. Datasets

### A. Aho et al. (2019) — PRJEB27564
- Data type: 16S rRNA amplicon sequencing, V3–V4
- Current matched cohort: 131 samples (67 PD, 64 controls)
- Processing: DADA2, ASV-based analysis
- Core diversity, differential abundance and ML analyses completed.

### B. Wallen et al. (2022) — PRJNA834801
- Data type: shotgun metagenomic sequencing
- Processed species profiles: 719 species × 724 samples
- HUMAnN3 pathway profiles: 511 pathways × 724 samples
- HUMAnN3 KO profiles: 8,528 KOs × 724 samples
- Metadata matched to 724 samples.
- Downstream species-level and functional analyses pending.

### C. Hensen & Thiele (2025)
- Published GEM-based analysis using the Wallen cohort.
- Published models and flux outputs are intended for reuse and evaluation.
- Local GEM resources and outputs still need to be retrieved and verified.

## 4. Completed analyses

### 16S analysis
- DADA2 processing and taxonomic profiling.
- Alpha and beta diversity.
- Differential abundance using ANCOM-BC2 and Wilcoxon tests.
- Machine-learning comparison across 32 configurations.
- Internal predictive performance is modest; external validation has not been performed.

### Metagenomic preparation
- Wallen MetaPhlAn3 species profiles available.
- HUMAnN3 pathway and KO profiles available.
- Clinical metadata aligned to the processed profiles.
- Metadata audit completed; archive-only sample exclusion documented in the audit.

## 5. Important scientific considerations

- Aho and Wallen are independent cohorts and must remain separate.
- Consider age, sex and constipation as potential confounders.
- HUMAnN3 pathway abundance is not equivalent to GEM-predicted flux.
- GEM outputs are computational predictions, not measured metabolite concentrations.
- Hensen's 654-sample cohort requires exact sample-ID reconciliation before claiming equivalence with our cohort.

## 6. Planned work

1. Verify and document the Wallen species and functional profiles.
2. Perform justified species prevalence and abundance QC.
3. Investigate species-level patterns corresponding to selected 16S genera, including Blautia and Agathobacter.
4. Evaluate differential abundance with appropriate clinical covariate adjustment.
5. Retrieve and audit Hensen & Thiele's published GEM resources and outputs.
6. Integrate taxonomic, functional and metabolic findings.
7. Document reproducible scripts, figures and biological interpretation.

## 7. Current limitations

- No matched metabolomics data.
- No external validation of the 16S ML models.
- No independent experimental validation of GEM predictions.
- Species-level conclusions from 16S alone are not reliable.

## 8. Current working status

- Repository audit: completed.
- Project instructions: created in AGENTS.md.
- Wallen downstream analysis: not yet started.
- GEM resource retrieval: pending.
- Next action: conduct a read-only audit of existing Wallen data and metadata before proposing analysis.

## 9. Change log

### 28 November 2026
- Added project-level AGENTS.md instructions.
- Created initial project status document.