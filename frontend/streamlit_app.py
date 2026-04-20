import streamlit as st
import requests
import time
import streamlit.components.v1 as components

from entity_graph import build_entity_graph, render_graph

API_URL = "http://127.0.0.1:8000"

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Health Intelligence Terminal",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# SESSION STATE (CRITICAL FOR INTERACTIVITY)
# =========================================================
if "selected_entity" not in st.session_state:
    st.session_state.selected_entity = None


# =========================================================
# HEADER
# =========================================================
st.markdown("## 🧠 Health Intelligence Terminal")
st.caption("Regulatory + Clinical Intelligence System")


colA, colB, colC = st.columns([1, 1, 3])

with colA:
    if st.button("▶ Run Pipeline"):
        try:
            requests.get(f"{API_URL}/run")
            st.success("Pipeline executed")
            time.sleep(1)
            st.rerun()
        except Exception as e:
            st.error("Backend not reachable")

with colB:
    if st.button("🔄 Refresh"):
        st.rerun()

with colC:
    search = st.text_input("🔍 Search events / signals")


# =========================================================
# LOAD DATA
# =========================================================
def load_data():
    try:
        return requests.get(f"{API_URL}/feed").json()
    except:
        return []


data = load_data()


# =========================================================
# SEARCH FILTER
# =========================================================
if search:
    data = [
        d for d in data
        if search.lower() in d["intelligence"]["event"].lower()
    ]


# =========================================================
# ENTITY FILTER (CLICK-DRIVEN)
# =========================================================
if st.session_state.selected_entity:
    data = [
        d for d in data
        if st.session_state.selected_entity in d["intelligence"]["entities"]
    ]


# =========================================================
# LAYOUT
# =========================================================
left, center, right = st.columns([1, 2, 1])


# =========================================================
# LEFT PANEL (CONTEXT)
# =========================================================
with left:
    st.markdown("### 📌 Context")

    st.markdown("""
    **Domains**
    - Oncology AI
    - Radiology
    - Clinical Trials

    **Regulators**
    - EMA
    - MDR
    - IVDR
    """)

    if st.session_state.selected_entity:
        st.info(f"Filter: {st.session_state.selected_entity}")

        if st.button("❌ Clear Filter"):
            st.session_state.selected_entity = None
            st.rerun()


# =========================================================
# CENTER PANEL (INTELLIGENCE FEED)
# =========================================================
with center:
    st.markdown("### 📡 Intelligence Stream")

    if not data:
        st.info("No data available")
    else:
        for item in data:

            intel = item["intelligence"]
            score = intel["impact_score"]

            bar = "█" * score + "░" * (10 - score)

            if score >= 8:
                st.markdown(f"🔴 **{intel['event']}** `{bar}`")
            elif score >= 5:
                st.markdown(f"🟠 **{intel['event']}** `{bar}`")
            else:
                st.markdown(f"🟢 **{intel['event']}** `{bar}`")

            st.caption(f"{intel['category']} | Score {score}/10")

            with st.expander("Details"):
                st.write("Why it matters:", intel["why_it_matters"])
                st.write("Action:", intel["recommended_action"])
                st.write("Entities:", ", ".join(intel["entities"]))


# =========================================================
# RIGHT PANEL (ALERTS)
# =========================================================
with right:
    st.markdown("### 🚨 Alerts")

    if not data:
        st.info("No alerts")
    else:
        for item in data:

            alert = item["alert"]

            if alert["alert_level"] == "HIGH":
                st.error(alert["title"])
            elif alert["alert_level"] == "MEDIUM":
                st.warning(alert["title"])
            else:
                st.info(alert["title"])

            st.caption(f"Impact: {alert['impact_score']}")
            st.markdown("---")


# =========================================================
# ENTITY SELECTION PANEL (CLICK FILTER)
# =========================================================
st.markdown("### 🔎 Entity Explorer (Click to Filter)")

all_entities = set()

for item in data:
    for e in item["intelligence"]["entities"]:
        all_entities.add(e)

cols = st.columns(4)

for i, entity in enumerate(sorted(all_entities)):

    with cols[i % 4]:
        if st.button(entity, key=f"entity_{entity}"):

            st.session_state.selected_entity = entity
            st.rerun()


# =========================================================
# ENTITY INTELLIGENCE GRAPH
# =========================================================
st.markdown("### 🌐 Entity Intelligence Graph")

graph_col1, graph_col2 = st.columns([1, 3])

with graph_col1:

    generate = st.button("Generate Graph")

    st.caption("Visualize entity-event relationships")

    if st.session_state.selected_entity:
        st.info(f"Focused on: {st.session_state.selected_entity}")

with graph_col2:

    if generate:

        if not data:
            st.warning("No data available for graph")
        else:
            G = build_entity_graph(data)
            path = render_graph(G)

            with open(path, "r", encoding="utf-8") as f:
                html = f.read()

            components.html(html, height=650, scrolling=True)