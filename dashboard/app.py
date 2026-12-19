from pathlib import Path
import json
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="AnimeLens", layout="wide")
path = Path(__file__).resolve().parents[1] / "results" / "dashboard.json"
if not path.exists():
    st.error("Run AnimeLens.ipynb to generate results/dashboard.json first.")
    st.stop()
data = json.loads(path.read_text(encoding="utf-8"))
st.title("AnimeLens")
st.caption("Spark recommendation results on historical anime ratings")
tabs = st.tabs(["Overview", "Data", "Models", "Recommendations", "Scalability", "Activity", "About"])
def bar(rows, x, y, title):
    fig = go.Figure(go.Bar(x=[r[x] for r in rows], y=[r[y] for r in rows]))
    fig.update_layout(title=title, xaxis_title=x, yaxis_title=y)
    st.plotly_chart(fig, width="stretch")
with tabs[0]:
    cols = st.columns(4)
    for col, key in zip(cols, ["clean", "users", "catalog", "ranking_users"]):
        col.metric(key.replace("_", " ").title(), f'{data["run"]["counts"][key]:,}')
    st.write("CSV → Spark cleaning → Parquet → Four models → Shared evaluation")
    st.write("K = 10, relevant rating ≥ 8. Ranking uses a fixed cohort and unseen training-known items.")
with tabs[1]:
    bar(data["histogram"], "rating", "count", "Explicit ratings")
    bar(data["genres"], "genre", "count", "Frequent genres")
    bar(data["types"], "type", "count", "Metadata types")
    bar(data["popular"], "name", "count", "Popular training items")
    bar(data["activity"], "group", "count", "User activity")
    bar(data["item_distribution"], "group", "count", "Item activity")
with tabs[2]:
    st.dataframe([{k: (f"{v:.4f}" if isinstance(v, float) else v if v is not None else "N/A")
                   for k,v in row.items()} for row in data["comparison"]], width="stretch")
    metric = st.selectbox("Metric", ["ndcg", "precision", "recall", "rmse", "mae"])
    bar([r for r in data["comparison"] if r[metric] is not None], "model", metric, metric)
    winner = max(data["comparison"], key=lambda r: r["ndcg"])
    st.write("Highest NDCG:", winner["model"])
    for phase in ["build_seconds","recommendation_seconds","evaluation_seconds"]:
        bar(data["comparison"],"model",phase,phase.replace("_"," ").capitalize())
    comparison_runs = [r for r in data["before_after"] if r["metric"] == "ndcg"]
    fig = go.Figure([go.Bar(name=run,x=[r["model"] for r in comparison_runs if r["run"]==run],
        y=[r["value"] for r in comparison_runs if r["run"]==run]) for run in ["Original","Audited"]])
    fig.update_layout(title="Original vs audited NDCG@10",barmode="group")
    st.plotly_chart(fig,width="stretch")
    st.caption("Precision uses K=10. Recall uses eligible relevant items. NDCG discounts lower ranks.")
with tabs[3]:
    demo = st.selectbox("Demo user", sorted({r["demo"] for r in data["examples"]}))
    model = st.selectbox("Model", ["All"] + [r["model"] for r in data["comparison"]])
    st.caption("Precomputed examples. Scores have different scales across models.")
    for name in ([r["model"] for r in data["comparison"]] if model=="All" else [model]):
        st.subheader(name)
        rows = [{**r,"score": "Popularity fallback" if r["_fallback"] else f'{r["score"]:.4f}'}
                for r in data["examples"] if r["demo"] == demo and r["model"]==name]
        st.dataframe([{k:v for k,v in r.items() if k not in {"demo","model","_fallback"}} for r in rows],width="stretch")
with tabs[4]:
    bar(data["benchmark"], "rows", "seconds", "Cached aggregation scaling")
    st.dataframe(data["benchmark"],width="stretch")
    st.write("Warm-up and median of three runs.", data["run"]["memory_note"])
with tabs[5]:
    st.dataframe(data["segments"], width="stretch")
    for model in [r["model"] for r in data["comparison"]]:
        st.write(model)
        bar([r for r in data["segments"] if r["model"] == model], "group", "ndcg", "NDCG by activity")
with tabs[6]:
    a = data["academic"]
    st.subheader(a["university"])
    st.write(a["title"], a["course"], a["semester"], a["year"])
    st.write("Course Instructor",a["instructor"])
    st.write("Supervising Teaching Assistant",a["ta"])
    st.dataframe(a["members"],width="stretch")
    st.caption("Responsibilities are proposed. Evaluation and integration are joint work.")
