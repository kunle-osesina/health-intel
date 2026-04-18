import streamlit as st
import requests
import time
from datetime import datetime

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Health Intelligence Terminal", layout="wide")

st.title("🧠 Health Intelligence Terminal")
st.caption("Regulatory + Clinical Intelligence Timeline")


# --------------------------
# ACTIONS
# --------------------------
col1, col2 = st.columns(2)

with col1:
    if st.button("▶ Run Pipeline + Refresh"):
        requests.get(f"{API_URL}/run")
        st.success("Pipeline executed")
        time.sleep(1)
        st.rerun()

with col2:
    if st.button("🧹 Reset Database"):
        requests.post(f"{API_URL}/reset")
        st.success("Database reset")
        st.rerun()


# --------------------------
# SEARCH
# --------------------------
search = st.text_input("🔍 Search events")


# --------------------------
# LOAD DATA
# --------------------------
def load_data():
    try:
        return requests.get(f"{API_URL}/feed").json()
    except:
        return []

data = load_data()


# --------------------------
# FILTERS
# --------------------------
if search:
    data = [
        d for d in data
        if search.lower() in d["intelligence"]["event"].lower()
    ]


# --------------------------
# SORT BY TIMESTAMP (NEWEST FIRST)
# --------------------------
data.sort(key=lambda x: x["created_at"], reverse=True)


# --------------------------
# GROUP BY DATE (TIMELINE CORE)
# --------------------------
timeline = {}

for item in data:
    date = item["created_at"][:10]  # YYYY-MM-DD

    if date not in timeline:
        timeline[date] = []

    timeline[date].append(item)


# --------------------------
# ENTITY FILTER STATE
# --------------------------
if "filter" not in st.session_state:
    st.session_state["filter"] = None


if st.session_state["filter"]:
    timeline_filtered = {}

    for date, items in timeline.items():
        filtered_items = [
            i for i in items
            if st.session_state["filter"] in i["intelligence"]["entities"]
        ]
        if filtered_items:
            timeline_filtered[date] = filtered_items

    timeline = timeline_filtered


# --------------------------
# CLEAR FILTER
# --------------------------
if st.session_state["filter"]:
    if st.button(f"❌ Clear filter: {st.session_state['filter']}"):
        st.session_state["filter"] = None
        st.rerun()


# --------------------------
# TIMELINE RENDER
# --------------------------
st.subheader("📅 Intelligence Timeline")

if not timeline:
    st.info("No intelligence data available.")
else:

    for date, items in timeline.items():

        st.markdown(f"## 📆 {date}")

        for item in items:

            intel = item["intelligence"]
            score = intel["impact_score"]

            # --------------------------
            # SIGNAL STYLE
            # --------------------------
            if score >= 8:
                st.error(f"🔴 {intel['event']}")
            elif score >= 5:
                st.warning(f"🟠 {intel['event']}")
            else:
                st.info(f"🟢 {intel['event']}")

            # --------------------------
            # TIMESTAMP
            # --------------------------
            st.caption(f"🕒 {item['created_at']}")

            # --------------------------
            # ENTITIES (CLICKABLE)
            # --------------------------
            cols = st.columns(len(intel["entities"]) if intel["entities"] else 1)

            for i, entity in enumerate(intel["entities"]):
                with cols[i % len(cols)]:
                    if st.button(entity, key=f"{entity}_{item['created_at']}"):
                        st.session_state["filter"] = entity
                        st.rerun()

            # --------------------------
            # DETAILS
            # --------------------------
            st.write(f"**Impact:** {score}/10")
            st.write(intel["why_it_matters"])
            st.write(intel["recommended_action"])

            st.markdown("---")