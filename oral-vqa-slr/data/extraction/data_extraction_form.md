# Standardised Data Extraction Form

**Review:** Lightweight Visual Question Answering for Oral Lesion Classification:
A Systematic Review of Edge-Cloud Architectures

**Version:** 1.0 | **Date:** May 2026

---

## Instructions for Use

Complete one form per included study. Populate all fields from the primary paper text.
Use `NR` (Not Reported) where data is absent in the source — do not infer or impute.
All quantitative values should be extracted verbatim including units.

---

## Section A — Bibliographic Details

| Field | Value |
|---|---|
| Study ID (sequential) | |
| First author surname | |
| Full citation (APA 7) | |
| Year of publication | |
| Database source | Scopus / PubMed / arXiv / Google Scholar |
| Publication type | Journal article / Conference paper / Preprint |
| DOI | |
| Open access? | Yes / No / Unknown |

---

## Section B — Study Characteristics

| Field | Value |
|---|---|
| Country of first author | |
| Clinical setting | Primary care / Hospital / Research lab / Not reported |
| Oral lesion types studied | |
| Dataset name (if named) | |
| Dataset source | Public / Institutional (proprietary) / Mixed |
| Total images / samples | |
| Image acquisition modality | Clinical photography / Smartphone / Endoscopy / Other |
| Study design | Retrospective / Prospective / Cross-sectional / Not reported |

---

## Section C — Model Architecture

| Field | Value |
|---|---|
| Model family | CNN / VLM / Hybrid / Classical ML |
| Specific architecture name | |
| Backbone / Base model | |
| Number of parameters (total) | |
| PEFT applied? | Yes / No / API-only (no fine-tuning access) |
| PEFT type (if Yes) | LoRA / QLoRA / Adapter / Prefix-Tuning / Other |
| LoRA rank (r) | |
| Quantisation bits (if QLoRA) | |
| Trainable parameters (PEFT count or %) | |
| Explainability method | Grad-CAM / SHAP / LIME / Attention / CoT / CBR / None |

---

## Section D — Task and Output

| Field | Value |
|---|---|
| Primary task | Classification / Detection / VQA / Report generation |
| Output type | Diagnostic label / Natural language description / Report |
| Number of output classes | |
| Class definitions | |
| Input modality | Image only / Image + text / Image + EHR |

---

## Section E — Performance Metrics

| Metric | Value | Notes |
|---|---|---|
| Accuracy (%) | | |
| AUC / AUROC | | |
| Sensitivity / Recall (%) | | |
| Specificity (%) | | |
| F1-score | | |
| Precision (%) | | |
| BLEU-4 (if applicable) | | |
| ROUGE (if applicable) | | |
| Other reported metric | | specify: |
| Evaluation dataset (test set size) | | |
| Cross-validation strategy | | k-fold / hold-out / LOOCV |
| External validation reported? | Yes / No | |

---

## Section F — Edge Deployment

| Field | Value |
|---|---|
| Edge status | Real-device / Partial / Cloud-only |
| Hardware platform (if real-device) | |
| Inference latency (ms) | |
| Peak RAM during inference (MB) | |
| Model file size (MB) | |
| Post-training quantisation at inference? | Yes / No / NR |
| Quantisation scheme (inference) | INT4 / INT8 / FP16 / Mixed / NR |
| Edge feasibility verdict (reviewer) | Feasible / Marginal / Infeasible / Insufficient data |

---

## Section G — Quality (QUADAS-2)

Rate each domain: **Low Risk** / **High Risk** / **Unclear**

| Domain | Rating | Justification |
|---|---|---|
| Patient Selection | | |
| Index Test | | |
| Reference Standard | | |
| Flow and Timing | | |

Signalling questions per domain should be answered per the QUADAS-2 guidance
(Whiting et al., 2011; updated 2022).

---

## Section H — Reviewer Notes

| Field | Value |
|---|---|
| Extraction date | |
| Extractor (initials) | |
| Supervisor audit? | Yes (audited) / No |
| Discrepancies / ambiguities | |
| Additional notes | |
