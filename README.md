# AnimeLens

AnimeLens compares four Spark recommenders for explicit anime ratings. The same frozen test split and candidate catalog are used across the comparison. All model, dashboard and report generation code lives in AnimeLens.ipynb.

## Academic information

**Egypt-Japan University of Science and Technology (E-JUST)**  
**AID 411 — Big Data**  
**AnimeLens — Anime Recommendation System using Apache Spark**  
**Academic Year 2026/2027 · Fall 2026**  
**Course Instructor** Prof. Marghny Hassan Mohamed  
**Supervising Teaching Assistant** Eng. Nada Essam

| Team member | Student ID |
|---|---|
| Omar Nasser Mahmoud | 320230147 |
| Mohamed Ahmed Khattab | 320230135 |
| Ahmed Mohamed Elmasry | 320230112 |
| Seifeldin Ibrahim | 320230117 |
| Mustafa Ahmed Othman | 320230108 |

Proposed responsibilities are documented in the notebook. Shared evaluation and final integration are joint work.

## Installation and full execution

The tested Windows environment uses Python 3.11, Java 17, PySpark 3.5.7, Microsoft Edge for supervised screenshots, and four Spark worker threads with a 4 GB driver heap. GPU acceleration is unnecessary. The environment pins the notebook and dashboard packages. Spark performs all data processing, while pandas is a transitive runtime dependency of the plotting and dashboard libraries.

~~~powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
~~~

Use the extracted anime.csv and rating.csv in the project root. The input source is the [Cooper Union Anime Recommendations Database](https://www.kaggle.com/datasets/CooperUnion/anime-recommendations-database). Do not publish the input files without checking source terms.

Native Windows uses winutils.exe and hadoop.dll in .venv/hadoop/bin, detected by the notebook. The tested installation used the Hadoop 3.3.5 Windows artifacts from [cdarlint/winutils](https://github.com/cdarlint/winutils/tree/master/hadoop-3.3.5/bin). Java 17 is supplied by jdk4py when JAVA_HOME is unset. From the project root, use the virtual-environment kernel in Jupyter or run:

~~~powershell
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 AnimeLens.ipynb
~~~

The notebook checks CSV hashes and preprocessing/split settings before reusing Parquet. Set REBUILD=True in the configuration cell to force a full CSV-to-Parquet rebuild. The export cells start a temporary Streamlit instance on a free localhost port for verification screenshots. They use Microsoft Edge on Windows and Playwright Chromium elsewhere. To install the Playwright browser, run `python -m playwright install chromium`. Set `ANIMELENS_BROWSER_CHANNEL` to an empty value to use Playwright Chromium on Windows.

## Regenerate the submission using frozen results

Start with the **Submission performance benchmarks** cell in the saved notebook and run from there to the end. These cells reuse the measured benchmark JSON, accepted comparison metrics and saved ALS diagnostic sample to regenerate the dashboards, screenshots, report and presentation. To remeasure both supplementary experiments, set `MEASURE_BENCHMARKS = True` in the first submission cell and run it with the saved clean Parquet checkpoint available. Its temporary CSV and Parquet exports are removed automatically.

## Quick demonstration

1. Open AnimeLens.ipynb and use the saved notebook dashboard and split checks.
2. Open dashboard/AnimeLens_Dashboard.html directly in a browser. Explore model metrics and select a precomputed demo user, a model and a genre.
3. Launch the Streamlit view from the project root.

~~~powershell
.\.venv\Scripts\python.exe -m streamlit run dashboard/app.py
~~~

Demo labels refer to 30 precomputed cohort users. Dashboard filters change the displayed results. Model training runs in the notebook.

## Architecture and structure

CSV → Spark cleaning → Parquet → frozen test split and fit-only validation → four models → shared evaluation → compact results and three dashboard views.

| Path | Purpose |
|---|---|
| AnimeLens.ipynb | Spark pipeline, tests, dashboard and report generation |
| data/processed/ | Local ignored Parquet checkpoints |
| results/dashboard.json | Authoritative measured run and demo examples |
| results/baseline.json | Preserved original measured run |
| results/submission_benchmarks.json | Supplementary local parallelism and storage measurements |
| dashboard/ | Generated HTML and Streamlit entry point |
| Report.pdf and Presentation.pptx | Academic deliverables |
| FINAL_AUDIT.md and PROJECT_SPEC.md | Measured audit and final requirements |

## Evaluation and limitations

The four models share a seeded 1,000-user test cohort, a training-known unseen catalog, K=10 and relevance of at least 8. CF and ALS selection use a separate fit-only validation cohort. The dataset has no timestamps or exposure log. Results represent recorded preference recovery under a fixed split. Content uses genre and type. ALS rating coverage excludes cold factors from the error sum and counts them in the coverage denominator. The scalability plot isolates cached aggregation. Full stage and model times appear in the measured artifacts.

## Final measured results

The frozen evaluation analyzed **6,337,232 cleaned explicit pairs**.

| Model | Precision@10 | Recall@10 | NDCG@10 | RMSE | MAE |
|---|---:|---:|---:|---:|---:|
| Popularity | 0.0978 | 0.1202 | 0.1418 | N/A | N/A |
| Item CF | 0.1808 | 0.2517 | 0.2880 | N/A | N/A |
| ALS | 0.0068 | 0.0192 | 0.0112 | 1.1567 | 0.8932 |
| Content | 0.0280 | 0.0505 | 0.0497 | N/A | N/A |

ALS prediction coverage is **99.98%**. See [FINAL_AUDIT.md](FINAL_AUDIT.md) for the original comparison, stage times and submission checklist.

## Submission

Present the PowerPoint and live pipeline, and submit a printed report. Confirm the proposed responsibilities and complete the course-required genuine GitHub contributions. Check the assigned discussion time with the team.
