# AGENTS.md — PD Gut Microbiome Project Instructions

## Project context
This repository contains a research project investigating gut microbiome alterations associated with Parkinson's disease using 16S rRNA sequencing, shotgun metagenomics, machine learning and genome-scale metabolic modelling.

## Working environment
- Repository: PD_Gut_Microbiome
- Conda environment: pd_microbiome
- Inspect existing files and outputs before proposing new work.
- Work only within this repository.

## Safety and permissions
- Do not delete, overwrite, rename or move existing files without explicit approval.
- Do not install packages or download datasets without approval.
- Do not run expensive computational jobs without approval.
- Do not commit or push changes to GitHub without approval.
- Explain file modifications and commands before executing them.

## Scientific integrity
- Keep independent datasets and cohorts separate.
- Preserve sample identifiers and metadata.
- Record filtering criteria, parameters, software versions and sample counts.
- Distinguish taxonomic abundance, HUMAnN functional abundance and GEM-predicted metabolic flux.
- Never describe computational predictions as experimentally measured metabolites or proven mechanisms.
- Consider age, sex and constipation as potential clinical confounders where appropriate.
- Clearly distinguish published findings, reproduced findings and new analyses.
- Do not claim novelty, causality or clinical diagnostic performance without sufficient evidence.

## Reproducibility
- Prefer small, validated steps.
- Reuse completed analyses unless there is a scientific reason to revisit them.
- Save scripts, results and documentation in the appropriate project directories.
- Validate outputs and report errors transparently.
- Maintain PROJECT_STATUS.md with progress, decisions, outputs and pending work.

## Communication
Before each substantial task:
1. Explain its scientific purpose.
2. Inspect relevant input files and existing outputs.
3. Propose the method and expected outputs.
4. Request approval before making changes or running consequential commands.

At the end, report files created or modified, commands run, parameters used, validation results and unresolved issues.