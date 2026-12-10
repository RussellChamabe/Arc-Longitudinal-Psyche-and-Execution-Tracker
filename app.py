import streamlit as st
import pandas as pd
import plotly.express as px
from database import init_db, save_entry, get_all_entries
from analyzer import analyze_entry, generate_arc_review

# Initialize database on startup
init_db()

st.set_page_config(page_title="Arc | Psyche & Execution Tracker", layout="wide")
st.title("Arc: Longitudinal Psyche & Execution Tracker")
st.caption("Track how thinking, emotional processing, and execution evolve over time.")

# Sidebar profile selector
st.sidebar.header("Subject Profile")
subject_name = st.sidebar.text_input("Name / Character", value="Subaru Natsuki")

entries = get_all_entries(subject_name)

# Two main columns: Left for logging, Right for visualizing
col1, col2 = st.columns([1, 1.3])

with col1:
    st.subheader("1. Log a Moment or Decision")
    st.write("Paste a journal entry, a rant, or a scene description to analyze the Think -> Process -> Execute loop.")

    user_input = st.text_area("Entry Text", height=180, placeholder="Example: Everyone expects me to fix this alone...")

    if st.button("Analyze & Save Snapshot", type="primary"):
        if not user_input.strip():
            st.warning("Please enter some text first.")
        else:
            with st.spinner("Extracting psychological state..."):
                past_summaries = [e["analysis"]["arc_stage_summary"] for e in entries]
                result = analyze_entry(user_input, past_summaries)
                save_entry(subject_name, user_input, result)
                st.success("Snapshot saved!")
                st.rerun()

with col2:
    st.subheader("2. Psychological Trajectory")

    if not entries:
        st.info("No entries yet for this profile. Log your first entry on the left to start tracking!")
    else:
        chart_data = []
        for idx, e in enumerate(entries):
            chart_data.append({
                "Entry": f"#{idx + 1}",
                "Locus of Control": e["analysis"]["locus_of_control"],
                "Emotional Regulation": e["analysis"]["emotional_regulation_score"]
            })

        df = pd.DataFrame(chart_data)

        fig = px.line(
            df,
            x="Entry",
            y=["Locus of Control", "Emotional Regulation"],
            markers=True,
            range_y=[0, 10],
            title=f"Growth Metrics Over Time: {subject_name}"
        )
        st.plotly_chart(fig, use_container_width=True)

        if st.button("Generate Full Character Arc Synthesis"):
            with st.spinner("Synthesizing behavioral evolution..."):
                review = generate_arc_review(entries)
                st.markdown(review)

st.divider()
st.subheader("3. Think -> Process -> Execute Timeline")

for idx, e in enumerate(reversed(entries)):
    a = e["analysis"]
    entry_num = len(entries) - idx
    with st.expander(f"Entry #{entry_num} ({e['timestamp']}) — {a['coping_mechanism']}", expanded=(idx == 0)):
        st.write(f"**Summary:** {a['arc_stage_summary']}")
        c1, c2, c3 = st.columns(3)
        c1.info("**Thinking:**\n" + a["cognitive_framing"])
        c2.warning("**Processing:**\n" + a["coping_mechanism"])
        c3.success("**Execution:**\n" + a["execution_pattern"])
        st.caption(f"Original text: {e['raw_text']}")