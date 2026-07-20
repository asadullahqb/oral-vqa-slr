# Search Strings — Systematic Literature Review

**Review title:** Lightweight Visual Question Answering for Oral Lesion Classification:
A Systematic Review of Edge-Cloud Architectures

**Search period:** 1 May – 15 May 2026 (Google Scholar: 3 May 2026)
**Date range covered:** January 2021 – May 2026

---

## Core Boolean String (applied to all databases)

```
("oral lesion" OR "oral cancer" OR "oral squamous cell carcinoma"
 OR "oral potentially malignant disorder" OR "OPMD")
AND
("deep learning" OR "convolutional neural network" OR "vision-language model"
 OR "visual question answering" OR "VQA" OR "large language model"
 OR "explainable AI")
AND
("edge computing" OR "lightweight" OR "mobile" OR "parameter-efficient"
 OR "model compression")
```

---

## Database-Specific Adaptations

### Scopus
- **Fields searched:** Title-Abstract-Keyword (TITLE-ABS-KEY)
- **Date filter:** PUBYEAR > 2020
- **Document types:** Article, Review, Conference Paper
- **Records retrieved:** **187**
- **Interface:** Scopus Advanced Search (Elsevier)

```
TITLE-ABS-KEY(
  ("oral lesion" OR "oral cancer" OR "oral squamous cell carcinoma"
   OR "oral potentially malignant disorder" OR "OPMD")
  AND
  ("deep learning" OR "convolutional neural network" OR "vision-language model"
   OR "visual question answering" OR "VQA" OR "large language model"
   OR "explainable AI")
  AND
  ("edge computing" OR "lightweight" OR "mobile" OR "parameter-efficient"
   OR "model compression")
) AND PUBYEAR > 2020 AND DOCTYPE(ar OR re OR cp)
```

---

### PubMed
- **Date filter:** 2021/01/01:2026/05/15[dp]
- **Interface:** Entrez API
- **Records retrieved:** **42**

MeSH terms combined with free-text:

```
("Mouth Neoplasms"[MeSH] OR "oral lesion"[tiab] OR "oral cancer"[tiab]
 OR "oral squamous cell carcinoma"[tiab] OR "OPMD"[tiab])
AND
("Deep Learning"[MeSH] OR "Neural Networks, Computer"[MeSH]
 OR "deep learning"[tiab] OR "convolutional neural network"[tiab]
 OR "vision-language model"[tiab] OR "visual question answering"[tiab]
 OR "large language model"[tiab] OR "explainable AI"[tiab])
AND
("edge computing"[tiab] OR "lightweight"[tiab] OR "mobile"[tiab]
 OR "parameter-efficient"[tiab] OR "model compression"[tiab])
AND ("2021/01/01"[PDAT] : "2026/05/15"[PDAT])
```

---

### arXiv
- **Categories queried:** cs.CV, cs.AI, cs.LG, eess.IV
- **Interface:** arXiv API
- **Date range:** 2021-01-01 to 2026-05-15
- **Records retrieved:** **22**

```
ti_abs:(
  (oral lesion OR oral cancer OR oral squamous cell carcinoma OR OPMD)
  AND (deep learning OR convolutional neural network OR vision language model
       OR visual question answering OR VQA OR large language model OR explainable AI)
  AND (edge computing OR lightweight OR mobile OR parameter efficient
       OR model compression)
)
category:(cs.CV OR cs.AI OR cs.LG OR eess.IV)
submittedDate:[2021-01-01 TO 2026-05-15]
```

---

### Google Scholar
- **Interface:** SerpAPI (top 200 results by relevance ranking)
- **Query date:** 3 May 2026
- **Date parameters:** `as_ylo=2021`, `as_yhi=2026`
- **Records retrieved:** **200**
- **Limitation:** Google Scholar does not expose a programmatic API; results are
  limited to the top-200 returned by Google's proprietary relevance algorithm.
  Results beyond rank 200 were not retrieved. The ranking algorithm is proprietary
  and may introduce recency or citation-count biases.

```
"oral lesion" OR "oral cancer" OR "OPMD"
"deep learning" OR "vision-language model" OR "VQA" OR "large language model"
"edge computing" OR "lightweight" OR "parameter-efficient" OR "model compression"
```

---

## Retrieval Summary

| Database      | Records Retrieved | Search Date    |
|---------------|-------------------|----------------|
| Scopus        | 187               | 1–15 May 2026  |
| Google Scholar| 200               | 3 May 2026     |
| PubMed        | 42                | 1–15 May 2026  |
| arXiv         | 22                | 1–15 May 2026  |
| **Total**     | **451**           |                |

---

## Screening Flow

| Stage | Count |
|---|---|
| Total retrieved (all databases) | 451 |
| Duplicates removed (DOI + fuzzy title-author matching) | 98 |
| After deduplication | 353 |
| Excluded at Phase 1 (automated scoring, threshold < 3/5) | 287 |
| Advanced to Phase 2 full-text review | 66 |
| Excluded at Phase 2 (full-text, structured justification) | 36 |
| **Included** | **30** |

Phase 2 exclusion reasons:
- E1 — no edge/efficiency metrics: 15 records
- E2 — wrong imaging modality (CT, MRI, histopathological slides only): 12 records
- E3 — non-English without available translation: 9 records

---

## Duplicate Detection Method

1. Primary: exact or near-exact DOI matching
2. Secondary: fuzzy title-author string matching (Levenshtein distance < 10%)
   for records without DOIs

Multi-source metadata enrichment (Semantic Scholar, OpenAlex, CrossRef, Unpaywall)
was used exclusively for metadata retrieval; no additional primary records were
contributed by these APIs.
