# AnimeLens project specification

The original AID 411 course brief governs academic acceptance. This specification records the final implementation decisions for the five-student project. The academic roster and proposed responsibilities are maintained in the notebook introduction and reproduced in the deliverables.

## Course deliverables

- A PySpark batch recommendation pipeline on at least one million cleaned records with item metadata and Parquet storage.
- Four models on one shared split, including popularity, collaborative filtering, Spark MLlib ALS and content-based filtering.
- Rating prediction errors where applicable and comparable Precision@10, Recall@10 and NDCG@10 for all four models.
- A scalability study on several sizes with measured wall times.
- A mandatory Streamlit dashboard, plus notebook and standalone offline HTML views from a common measured result file.
- A printed report with the original ten sections, editable widescreen presentation and live demonstration.
- A GitHub repository with genuine visible contributions from all five students. Each team member must understand the whole project.

## Notebook and team

One notebook contains all implementation and generation code. Its five main member sections correspond to the roster below. Shared evaluation and integration are joint work. The role assignments are proposed and require confirmation against genuine team activity.

| Student | ID | Proposed responsibility |
|---|---|---|
| Omar Nasser Mahmoud | 320230147 | Spark, data engineering, EDA, splits and integration |
| Mohamed Ahmed Khattab | 320230135 | Popularity, shared recommendation utilities, fallback and benchmarking |
| Ahmed Mohamed Elmasry | 320230112 | Item CF, bounded co-occurrence and similarity analysis |
| Seifeldin Ibrahim | 320230117 | ALS, selection, rating evaluation and diagnostics |
| Mustafa Ahmed Othman | 320230108 | Content TF-IDF, profiles and dashboards |

## Data and shared protocol

Use the local Cooper Union Anime Recommendations Database CSVs and explicit schemas. Keep -1 as an unscored watch in the accounting, require valid positive IDs and explicit ratings in 1–10, and average duplicate explicit pairs deterministically. Retain deterministic usable metadata per item. Global aggregate ratings and member counts are excluded from all features.

Use seed 42 to hash-sort each user's pairs, hold out about 20% for test and then hold out about 10% of train for validation. Keep singleton pairs in training. Store items, clean, train, test, fit and validation in Parquet. Reuse only complete checkpoints whose SHA-256 input fingerprints, split settings and preprocessing version match. Check pair disjointness, split subset membership and conservation of counts.

Rank only unseen training-known items. Select 1,000 eligible test users by deterministic hash. Relevance is an explicit test rating of at least 8 for an item in the training catalog. Validation selection uses 250 independently hash-selected users, the fit-known catalog and fit-only seen items. Report cold exclusions, list and prediction coverage, and the fraction of returned slots filled by fallback. Preserve the original run in results/baseline.json.

## Model decisions

- Popularity ranks by training rating count, mean training rating, then ascending anime ID. For s seen items, the first s + K popularity positions suffice for exact top-K retrieval. Reuse the unseen list to fill missing personalized slots.
- Item CF uses binary positive cosine, threshold 8, minimum three co-likes and 30 directed neighbors per source. Compare the original 25-item cap with ascending ID ties against 35 with seeded hash ties. Select validation NDCG, then refit on full train.
- Explicit ALS measures validation NDCG and RMSE for three fixed configurations using eight iterations. Select validation NDCG with RMSE as tie-breaker, then refit on full train. Report the winning configuration, unmodified predicted rating errors and evidence about the training support for highly ranked items.
- Content uses fitted CountVectorizer and IDF on genre and type, normalized item vectors, and the normalized mean of all liked vectors. Divide sparse weight sums by the full liked-item count. Explain recommendations with matching genres.

## Measurement, presentation and verification

Macro-average precision with fixed denominator 10, recall with each user's eligible relevant count and NDCG with logarithmic discount and ideal ranking. Include all selected users. Check synthetic metric and content fixtures, unique items and ranks, unseen/catalog eligibility, finite scores and attainable list length.

Time CSV materialization, cleaning and splitting, Parquet writes and reads, model building, recommendation generation and evaluation separately. Measure cached item aggregation on nested 100K, 500K, 1M, 2M and full-size subsets after a warm-up and three repetitions. Report actual rows, partitions, median and throughput.

Use the executed notebook to generate local dashboards, results, report and slides. Use the supplied E-JUST logo, real dashboard screenshots and academic details in the notebook. Open the HTML offline, exercise its controls and launch Streamlit against the same measured JSON. Render and inspect the final PDF and PowerPoint. Follow the original course report section order. Restrict publication to files allowed by course and dataset terms. Do not publish without authorization.
