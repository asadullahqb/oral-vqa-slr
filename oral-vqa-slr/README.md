# oral-vqa-slr

**Lightweight Visual Question Answering for Oral Lesion Classification:  
A Systematic Review of Edge-Cloud Architectures**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/Scripts-MIT-green.svg)](LICENSE-MIT)
[![PRISMA 2020](https://img.shields.io/badge/Reporting-PRISMA%202020-blue)](prisma/PRISMA_2020_Checklist.md)
[![DOI](https://img.shields.io/badge/DOI-pending%20acceptance-orange)]()
[![GitHub](https://img.shields.io/badge/GitHub-asadullahqb%2Foral--vqa--slr-black?logo=github)](https://github.com/asadullahqb/oral-vqa-slr)

## Overview

This repository contains all supplementary materials for the systematic review
submitted to *Computer Methods and Programs in Biomedicine* (CMPB, Elsevier, 2026).

The review synthesises **30 primary studies** (January 2021 – May 2026) on Vision-Language
Models (VLMs) and Visual Question Answering (VQA) systems for oral lesion classification,
with a focus on edge-cloud deployment feasibility and explanation faithfulness.

The review was conducted following **PRISMA 2020** guidelines across four databases
(Scopus, PubMed, arXiv, Google Scholar), with quality assessment via **QUADAS-2**.

---

## Key Findings

| Finding | Value |
|---|---|
| Total screened records | 451 (across 4 databases) |
| Total included studies | 30 |
| VLM/LLM-based architectures | 53% (n = 16) |
| PEFT adoption rate | 47% of all studies (88% of VLM studies, n = 14) |
| Edge hardware validation rate | 27% (n = 8) — **Architecture-Deployment Paradox** |
| Studies at low QUADAS-2 risk of bias (Patient Selection) | 43% (n = 13) |
| Studies evaluating VLM explanation faithfulness | **0%** |

---

## Repository Structure

```
oral-vqa-slr/
│
├── README.md
├── LICENSE-CC          ← CC BY 4.0 (manuscript, figures, data)
├── LICENSE-MIT         ← MIT (scripts)
├── CITATION.cff        ← Machine-readable citation
├── .gitignore
│
├── manuscript/
│   ├── main.tex        ← LaTeX source (Elsevier 3p,twocolumn)
│   └── manuscript.pdf  ← Compiled PDF (35 pages)
│
├── figures/            ← All 6 manuscript figures (PNG)
│   ├── PRISMA_2020_Flow_Diagram.png
│   ├── ai_oral_lesion_taxonomy_diagram.png
│   ├── deployment_feasibility_gap.png
│   ├── moe_arch.png
│   ├── oralgpt_arch.png
│   └── segorg_arch.png
│
├── data/
│   ├── search_strings/
│   │   └── search_strings.md        ← Exact Boolean queries, all 4 databases
│   ├── screening/
│   │   └── screening_decisions.csv  ← All 451 records with include/exclude decisions
│   ├── extraction/
│   │   ├── data_extraction_form.md  ← Standardised blank extraction form
│   │   └── extracted_data.csv       ← Completed extraction for all 30 studies
│   ├── quality_assessment/
│   │   └── quadas2_assessment.csv   ← QUADAS-2 for all 30 studies (4 domains)
│   └── appendix/
│       └── dataset_study_mapping.csv ← Appendix A: dataset-to-study overlap
│
├── prisma/
│   ├── PRISMA_2020_Checklist.md
│   └── PRISMA_2020_Checklist.docx
│
├── scripts/
│   ├── make_graphical_abstract.py   ← Regenerate graphical_abstract.png
│   ├── make_prisma_docx.py          ← Convert checklist MD → DOCX
│   └── requirements.txt
│
└── submission/
    ├── cover_letter.tex
    ├── cover_letter.pdf
    ├── highlights.txt
    └── graphical_abstract.png
```

---

## How to Reproduce the Compiled PDF

**Requirements:** TeX Live 2021+ with `elsarticle`, `booktabs`, `hyperref`, `array`, `graphicx`

```bash
cd manuscript
pdflatex main.tex
pdflatex main.tex   # run twice to resolve cross-references
```

All figures referenced in `main.tex` must be present in the same directory.
Copy the contents of `../figures/` into `manuscript/` before compiling, or update
the `\graphicspath{}` declaration at the top of `main.tex`.

---

## How to Run the Scripts

```bash
cd scripts
pip install -r requirements.txt
python make_graphical_abstract.py   # outputs graphical_abstract.png
python make_prisma_docx.py          # outputs PRISMA_2020_Checklist.docx
```

---

## Data Description

### `data/screening/screening_decisions.csv`
Complete screening log for all 451 records retrieved across four databases.
Columns: `paper_id`, `title`, `authors`, `year`, `database`, `doi`,
`duplicate_of`, `phase1_decision`, `phase1_reason`, `phase2_eligible`,
`phase2_decision`, `phase2_reason`, `final_status`, `audit_sample`.

**Screening flow:** 451 retrieved → 98 duplicates removed → 353 title/abstract screened
→ 287 excluded at Phase 1 → 66 full-text reviewed → 36 excluded at Phase 2 → **30 included**.

Exclusion codes: E1 = no edge/efficiency metrics; E2 = wrong imaging modality;
E3 = non-English; E4 = duplicate; E5 = outside date range; E6 = not oral lesion focus.

### `data/extraction/extracted_data.csv`
Completed data extraction for all 30 included studies. One row per study.
All values extracted verbatim from primary papers; no inference or imputation.

### `data/quality_assessment/quadas2_assessment.csv`
QUADAS-2 per-study risk-of-bias ratings across all four domains.
Summary: Patient Selection (43% Low / 27% High / 30% Unclear),
Index Test (37% / 40% / 23%), Reference Standard (73% / 10% / 17%),
Flow and Timing (47% / 23% / 30%).

---

## Authors

| Name | Role | ORCID |
|---|---|---|
| Asadullah Qamar Bhatti | First author, lead systematic reviewer | [0009-0009-4294-2040](https://orcid.org/0009-0009-4294-2040) |
| Aznul Qalid Md Sabri | Corresponding author, supervisor | [0000-0002-4758-5400](https://orcid.org/0000-0002-4758-5400) |
| Nurul Japar | Co-author, oral medicine | [0000-0002-3054-1874](https://orcid.org/0000-0002-3054-1874) |
| Nur Fauziani Zainul Abidin | Co-author, oral pathology | [0000-0002-7272-5305](https://orcid.org/0000-0002-7272-5305) |
| Zuraiza Mohamad Zaini | Principal investigator, supervising clinician | [0000-0002-9160-9625](https://orcid.org/0000-0002-9160-9625) |

All authors are affiliated with **Universiti Malaya, Kuala Lumpur, Malaysia**.  
Dr. Japar, Dr. Zainul Abidin, and Prof. Zaini are also affiliated with the
Oral Cancer Research and Coordinating Centre (OCRCC), Faculty of Dentistry, UM.

**Corresponding author:** `aznulqalid@um.edu.my`

---

## Citation

If you use materials from this repository, please cite:

> Bhatti, A.Q., Md Sabri, A.Q., Japar, N., Zainul Abidin, N.F., & Mohamad Zaini, Z. (2026).
> Lightweight Visual Question Answering for Oral Lesion Classification: A Systematic Review
> of Edge-Cloud Architectures. *Computer Methods and Programs in Biomedicine*.
> DOI: [update after acceptance]

GitHub also renders a **"Cite this repository"** button using the `CITATION.cff` file at
`https://github.com/asadullahqb/oral-vqa-slr`.

---

## Funding

Universiti Malaya Centre of Research Grant (UMCORG), Project No: **CORG001-2025**.

---

## Ethics

This systematic review does not involve primary patient data.
All sources are published studies available in the public domain.
No ethical approval was required.

---

## Reproducibility Statement

- Search executed: 1–15 May 2026 (Google Scholar: 3 May 2026)
- All 451 screening decisions with justifications: `data/screening/screening_decisions.csv`
- 10% random audit of screening decisions conducted by supervisory committee
  (rows flagged `audit_sample = TRUE`)
- QUADAS-2 assessments across all 4 domains: `data/quality_assessment/quadas2_assessment.csv`
- Dataset overlap and double-counting analysis: `data/appendix/dataset_study_mapping.csv`

---

## License

- Manuscript, figures, and research data: [CC BY 4.0](LICENSE-CC)
- Python scripts: [MIT](LICENSE-MIT)
