# 🎓 Presentation Script & Defense Guide
### Department of Computer Science, Jamia Millia Islamia
### M.Sc. Bioinformatics (Semester III) — Minor Project Mid-Term Evaluation
**Project Title:** Parkinson's Disease Gut Microbiome: Integrative Microbiome Analysis and Metabolic Network Modelling
**Student:** Afreen Jahan
**Presentation Time:** ~10–12 minutes (allowing 3–5 minutes for Viva Q&A)

---

## 📋 Evaluation Criteria Quick Reference Map
Your presentation directly satisfies each requirement in the official notice:
| Evaluation Criterion | Addressed in Slides | Key Talking Point |
|---|---|---|
| **Understanding of Problem Statement** | Slides 1 & 2 | Gut-Brain Axis, Parkinson's early gastrointestinal warning signs |
| **Clarity of Objectives** | Slide 3 | 4 concrete milestones: Profile, Compare, Predict, Model |
| **Technical Design & Architecture** | Slide 4 & 5 | Multi-stage pipeline, independent cohort handling |
| **Appropriateness of Methodology** | Slide 6 & 9 | Modern DADA2 (ASVs over OTUs), Repeated 10-fold CV (no leakage) |
| **Level of Progress Achieved** | Slides 6, 7, 8, 9, 10 | 16S pipeline complete, 32 ML models run, metadata audited |
| **Originality & Novelty** | Slide 11 | Interaction-informed metabolic network modelling vs simple abundance |
| **Individual Contribution & Learning Outcomes** | Slide 12 | 50+ reproducible scripts, end-to-end bioinformatics & ML skills |
| **Response to Queries** | Viva Q&A Section | Clear, honest, scientifically sound explanations |

---

## 🎙️ Slide-by-Slide Speaking Script (Plain, Simple English)

### Slide 1: Title & Introduction (~45 seconds)
> **What to Say:**
> "Good morning respected professors and coordinators.
> My name is **Afreen Jahan**, a student of M.Sc. Bioinformatics, Semester III.
> Today, I am presenting the mid-term progress of my minor project titled:
> **'Parkinson's Disease Gut Microbiome: Integrative Microbiome Analysis and Metabolic Network Modelling'**.
>
> In simple terms, this project investigates whether the bacterial community living in our intestines differs between Parkinson's disease patients and healthy individuals, whether machine learning can recognize those differences, and whether metabolic modelling can reveal what chemical reactions these bacteria are actually performing.
>
> The code, data, and complete analysis scripts are organized in my GitHub repository."

---

### Slide 2: Problem Statement & Clinical Motivation (~1.5 minutes)
*(Evaluation Focus: Understanding of the Problem Statement)*

> **What to Say:**
> "First, let's understand why we are studying the gut in a brain disease.
>
> **What is Parkinson's disease?**
> In simple words, it is a progressive neurodegenerative disease—meaning brain cells break down over time. Specifically, neurons in a brain region called the *substantia nigra* that produce dopamine die off. This causes classic movement problems like shaking (tremors), muscle stiffness (rigidity), and slowness of movement.
>
> **Why the gut?**
> Here is the surprising clinical fact: long before tremors start—sometimes **10 to 20 years earlier**—many patients suffer from severe digestive issues, especially constipation.
>
> This is explained by the **Gut–Brain Axis**: our gut and brain talk to each other constantly through the vagus nerve and chemical messengers in the bloodstream. The gut microbiome consists of trillions of bacteria that digest our food and produce vital molecules like short-chain fatty acids.
>
> **The Problem:**
> Most published studies simply report: *'Bacteria A increased, Bacteria B decreased.'* But they don't test whether these patterns can predict disease status, nor do they model the biochemical reactions taking place. That is the exact gap my project addresses.
>
> *(Pause for emphasis)* I want to emphasize that our study investigates **associations**—we do not claim gut bacteria directly cause Parkinson's disease."

---

### Slide 3: Aim & Objectives (~1 minute)
*(Evaluation Focus: Clarity of Objectives)*

> **What to Say:**
> "My central research question is:
> *Can microbial patterns distinguish Parkinson's patients from healthy controls, and can metabolic modelling uncover the chemical interactions behind those differences?*
>
> To answer this systematically, I divided my research into four distinct objectives:
>
> 1. **Objective 1 (PROFILE - Completed):** Process raw 16S amplicon sequencing reads through quality filtering, ASV de-noising, and taxonomic assignment to build a genus abundance table.
> 2. **Objective 2 (COMPARE - Completed):** Statistically compare within-patient diversity and between-group community composition, controlling for sample collection dates.
> 3. **Objective 3 (PREDICT - Completed):** Systematically evaluate machine learning algorithms across 32 experimental configurations to test if microbial profiles carry predictive signal.
> 4. **Objective 4 (MODEL - Audited / Next Phase):** Audit clinical metadata and prepare species-level Genome-Scale Metabolic Models using Flux Balance Analysis.
>
> Objectives 1 through 3 are fully completed for our primary cohort. Objective 4 is currently underway."

---

### Slide 4: Technical Architecture & System Design (~1 minute)
*(Evaluation Focus: Technical Design & Implementation)*

> **What to Say:**
> "This slide illustrates the multi-stage system architecture I designed for the project.
>
> It is divided into three distinct computational streams:
> - **Stage 1: 16S Processing Stream:** Raw reads undergo FastQC quality checking, primer trimming with Cutadapt, de-noising and chimera removal with DADA2, and taxonomic classification using SILVA 138.2.
> - **Stage 2: Statistics & Machine Learning Stream:** We perform alpha and beta ecological testing, differential abundance testing with ANCOM-BC2, and repeated cross-validation across 4 machine learning algorithms.
> - **Stage 3: Shotgun & Metabolic Stream:** We parse clinical XML metadata, extract species profiles, and feed them into constraint-based metabolic network models.
>
> Every step runs via modular, numbered scripts stored in my repository, ensuring complete computational reproducibility."

---

### Slide 5: Data Provenance & Study Design (~1 minute)
*(Evaluation Focus: Appropriateness of Methodology)*

> **What to Say:**
> "A core strength of this project is the use of two complementary public cohorts:
>
> 1. **Primary Completed Cohort (PRJEB27564 - Aho et al., Finland):**
>    This is 16S rRNA gene sequencing of the V3–V4 region across 131 baseline stool samples: 67 Parkinson's patients and 64 healthy controls. It gives us high-quality genus-level taxonomic profiles.
>
> 2. **Metabolic Cohort (PRJNA834801 - Wallen et al., USA):**
>    This is deep whole-genome shotgun metagenomics from 724 clinical subjects.
>
> **A Key Discovery in My Audit:**
> When I inspected the European Nucleotide Archive (ENA) export for this dataset, all clinical metadata fields were completely blank. I wrote custom parsing scripts to inspect the raw NCBI BioSample XML records directly and successfully recovered patient case status, age, sex, BMI, and dietary records.
>
> **Crucial Rule:** We do **NOT** merge these datasets together into one table because they use different sequencing technologies and come from different populations. They answer complementary questions: 16S tells us *who is there*, and shotgun tells us *what they can do*."

---

### Slide 6: 16S DADA2 Implementation & Verification (~1 minute)
*(Evaluation Focus: Technical Implementation & Prototype Demonstration)*

> **What to Say:**
> "For the 16S processing, I implemented a custom pipeline using DADA2 in R.
>
> **Why DADA2 instead of traditional clustering?**
> Traditional methods cluster reads into 97% OTUs, which lumps distinct bacterial strains together. DADA2 infers exact **Amplicon Sequence Variants (ASVs)** down to a single nucleotide difference.
>
> The pipeline:
> - Strips primers using Cutadapt.
> - Learns machine-learning error models from the sequencing runs.
> - Merges forward and reverse reads.
> - Identifies and removes bimeras (chimeric sequences).
>
> Taxonomy was assigned using the latest **SILVA 138.2 database**, producing our final matrix of **131 samples across 315 genera**. Over 50 modular scripts in my repository document this entire workflow."

---

### Slide 7: Results: Ecological Diversity Analysis (~1.5 minutes)
*(Evaluation Focus: Level of Progress Achieved & Data Interpretation)*

> **What to Say:**
> "Now let us examine the completed statistical results.
>
> **Alpha Diversity (Within-patient diversity):**
> Does a Parkinson's patient have fewer types of bacteria in their gut?
> After rarefying to 20,000 reads to normalize sequencing depth (126 samples retained), we tested four indices: Observed ASVs, Shannon, Simpson, and Pielou evenness.
> **Result:** All Benjamini-Hochberg adjusted q-values were greater than 0.05.
> **Biological takeaway:** Patients do *not* suffer from an overall loss of bacterial richness; diversity inside each individual is preserved.
>
> **Beta Diversity (Between-sample community composition):**
> Is the overall bacterial community composition shifted between PD and controls?
> Using Bray-Curtis dissimilarity and PERMANOVA (9,999 permutations):
> - **p-value = 0.0002 (Statistically significant)**
> - **R² = 0.0241 (~2.4% variation explained)**
> - **PERMDISP p = 0.5275 (Confirms equal dispersion)**
>
> We also conducted sensitivity checks adjusting for collection month and quarter—the group difference remained consistently significant (p < 0.002).
> **Takeaway:** The community shift is statistically genuine, but subtle (2.4% of variance explained), which is typical in complex human microbiome studies."

---

### Slide 8: Results: Differential Abundance & Sensitivity (~1 minute)
*(Evaluation Focus: Appropriateness of Methodology & Scientific Honesty)*

> **What to Say:**
> "Next, we investigated which individual bacterial genera differ using **ANCOM-BC2**, an advanced method designed specifically for compositional data.
>
> - **Initial Finding:** 49 genera showed significant differences after FDR correction (q < 0.05).
> - **12 Genera Elevated in PD:** Including *Limosilactobacillus* (10-fold increase), *Subdoligranulum* (3-fold increase), and *UCG-008*.
> - **37 Genera Depleted in PD (Higher in Controls):** Notably beneficial short-chain fatty acid producers like *Agathobacter* (0.30×), *Blautia* (0.53×), and *Roseburia*.
>
> **Scientific Rigour:**
> When we ran ANCOM-BC2's conservative sensitivity analysis, none of the 49 passed. This does not invalidate the data—it demonstrates that individual bacterial shifts depend heavily on reference taxon selection. Rather than claiming 'proven biomarkers', we treat these as **prioritized candidates** for downstream machine learning and metabolic modelling."

---

### Slide 9: Results: Machine Learning Benchmark (~1.5 minutes)
*(Evaluation Focus: Technical Implementation & ML Evaluation)*

> **What to Say:**
> "To test if these microbial profiles can distinguish PD patients from controls, I benchmarked **32 machine learning configurations**, reproducing the methodological framework of Romano et al. (Nature Communications 2025).
>
> - **4 Algorithms:** Ridge Logistic Regression, LASSO, Elastic Net, and Random Forest.
> - **4 Prevalence Filters:** Filtering out sparse genera at 5%, 10%, 20%, and 30%.
> - **2 Normalizations:** Standard Log vs Centered Log-Ratio (CLR).
> - **Validation:** Repeated Stratified 10-fold Cross-Validation with 10 repeats—meaning each model was trained and tested across **100 independent splits**. All scaling was done strictly inside training folds to prevent data leakage.
>
> **Key Results:**
> - **Best AUROC:** Random Forest with 10% CLR achieved **0.678 ± 0.022** (mean curve 0.689).
> - **Ridge Regression** was remarkably consistent, achieving **0.677 ± 0.014** at 20% prevalence.
>
> **Conclusion:** An AUROC of ~0.68 proves there is a modest, detectable biological signal. However, it is not high enough to serve as a standalone diagnostic tool—which is an honest, scientifically grounded conclusion."

---

### Slide 10: Implementation & Consensus Feature Prioritization (~1 minute)
*(Evaluation Focus: Prototype / Technical Implementation)*

> **What to Say:**
> "To extract the most trustworthy biological signal, I created a **cross-algorithm consensus pipeline**. Rather than relying on a single model, we identified features that independently ranked at the top of:
> 1. Random Forest (Permutation Importance)
> 2. Elastic Net (Non-zero penalised coefficients)
> 3. ANCOM-BC2 (Direction of fold-change)
>
> **Top Consensus Genera:**
> - **Blautia:** Selected in 79% of RF splits, negative Elastic Net coefficient (-1.50), significantly higher in controls.
> - **Agathobacter:** Selected in 77% of RF splits, consistently depleted in PD.
> - **Eubacterium ventriosum group & Bifidobacterium:** Frequently selected with positive PD associations.
>
> Blautia and Agathobacter are known butyrate-producing bacteria that protect the gut epithelial lining. Their consistent depletion in PD across all three algorithms provides a strong biological candidate for metabolic modelling."

---

### Slide 11: Originality, Novelty & Metabolic Modelling (~1 minute)
*(Evaluation Focus: Originality and Novelty)*

> **What to Say:**
> "This brings us to the core novelty of my research.
>
> **The Research Gap:**
> Most microbiome literature stops at correlation: *'Blautia is down.'* But *why* does that matter to the brain?
> Recent work by Hensen & Thiele (2025) has modelled the Wallen cohort, so simply running standard models is not enough.
>
> **Our Proposed Novel Contribution:**
> We ask: *Can interaction-informed metabolic features—specifically cross-feeding flux networks—provide biological information beyond simple abundance counts?*
>
> **Metabolic Modelling (GEM / FBA):**
> Using species profiles from our shotgun cohort, we map organisms to their stoichiometric reaction networks ($S \cdot v = 0$). By applying **Flux Balance Analysis**, we simulate which bacteria produce metabolites (like butyrate, propionate, or bile acid derivatives) that are consumed by other species.
>
> This transitions our project from purely *descriptive* statistics to *functional and mechanistic* hypothesis generation."

---

### Slide 12: Individual Contribution, Learning Outcomes & Next Steps (~1 minute)
*(Evaluation Focus: Level of Progress & Learning Outcomes)*

> **What to Say:**
> "In summary, here is the mid-term status of my project:
>
> **Progress Achieved:**
> - Fully implemented the 16S bioinformatic processing pipeline (131 samples, 315 genera).
> - Completed ecological diversity analyses with sensitivity controls (p = 0.0002).
> - Built and benchmarked 32 machine learning models with rigorous cross-validation.
> - Identified robust consensus genera (*Blautia*, *Agathobacter*).
> - Recovered and audited 725 BioSample clinical records from raw XML.
>
> **Key Learning Outcomes:**
> - Expertise in microbiome amplicon data processing and compositional statistics.
> - Machine learning best practices: cross-validation, hyperparameter tuning, preventing data leakage.
> - Constraint-based metabolic modeling formulations.
>
> **Next Steps Post Mid-Term:**
> Integrate Wallen et al. species-level functional profiles, calculate metabolic cross-feeding fluxes, and synthesize the findings into my final dissertation.
>
> Thank you, professors. I am now ready to answer any questions."

---

## 💡 Anticipated Questions & Bulletproof Answers (Viva Defense)

### Q1: "Why did you use 16S sequencing first if you also have shotgun metagenomics?"
> **Answer:**
> "16S rRNA sequencing is the standard benchmark for profiling microbial community composition and diversity. It allowed us to establish the genus-level baseline, test diversity differences, and benchmark our machine learning models on a well-characterized cohort (Aho et al.). Shotgun metagenomics is our next phase, providing the species-level resolution and functional gene data necessary for constraint-based metabolic modelling."

### Q2: "Why is your PERMANOVA R² only 0.024 (2.4%)? Isn't that too small to be meaningful?"
> **Answer:**
> "In human gut microbiome studies, R² values between 1% and 5% are very common and biologically meaningful. The gut microbiome is influenced by hundreds of factors—diet, age, BMI, medication, and geography. While Parkinson's disease does not completely replace the gut flora, a 2.4% shift with a p-value of 0.0002 confirms a statistically genuine, reproducible community-wide difference."

### Q3: "Can your machine learning model be used to diagnose Parkinson's disease in a clinic?"
> **Answer:**
> "No, absolutely not. With an AUROC of ~0.68 on internal cross-validation, it is not a diagnostic tool. Its scientific purpose is exploratory: proving that microbial abundance matrices carry a genuine statistical signal and allowing us to rank which bacterial features contribute most to the classification."

### Q4: "Why did none of the 49 genera pass ANCOM-BC2 sensitivity analysis?"
> **Answer:**
> "ANCOM-BC2 sensitivity analysis tests whether significance holds when altering the pseudo-reference taxon. In compositional microbiome data, if overall biomass changes, false positives can occur. The failure to pass sensitivity analysis shows that individual taxon findings in single cohorts can be sensitive to reference choices. That is precisely why we implemented a cross-algorithm consensus approach combining Random Forest and Elastic Net instead of relying on a single p-value."

### Q5: "What is the difference between an ASV and an OTU?"
> **Answer:**
> "An OTU (Operational Taxonomic Unit) clusters sequences at an arbitrary 97% similarity threshold, which can blur different biological species together. An ASV (Amplicon Sequence Variant) uses statistical error modeling to resolve biological sequences down to a single nucleotide difference, providing exact sequence identity and higher reproducibility across studies."

### Q6: "What is your specific research novelty compared to existing literature?"
> **Answer:**
> "Most literature either reports descriptive differential abundance or trains simple classifiers. Furthermore, community GEMs for this shotgun cohort were already published by Hensen & Thiele (2025). Our proposed novelty is investigating whether **interaction-informed metabolic features**—specifically cross-feeding network fluxes between producers and consumers—provide predictive and biological information beyond simple microbial abundance tables."

### Q7: "Are you combining or merging the 16S and shotgun datasets?"
> **Answer:**
> "No, we strictly keep them separate. Merging raw data from 16S amplicon sequencing and shotgun metagenomics across different patient populations is scientifically invalid. Instead, we use a multi-tiered framework: 16S provides the primary taxonomic and ML baseline, while shotgun metagenomics provides the species resolution for metabolic network reconstruction."

---

## 🎯 3 Key Presentation Tips for Tomorrow
1. **Pace Yourself:** Speak slowly and clearly. You have plenty of solid results to share.
2. **Numbers vs Meaning:** If you forget an exact number (e.g., $0.6775$), explain the meaning: *"Our best model achieved an AUROC around 0.68, showing moderate but consistent predictive power."*
3. **Be Scientifically Honest:** Professors love when students acknowledge limitations like sample size and cohort independence—it shows genuine scientific maturity!
