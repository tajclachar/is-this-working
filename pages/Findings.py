"""Findings.py - Shows what the user's journal says about their mood"""

"""Findings.py - Shows what the user's journal says about their mood"""

import streamlit as st

from analysis import (entries_to_df, last_days, mood_by_medication,
                      mood_by_month, rank_by_medication)

st.title("Your findings")

entries = st.session_state.get("entries", [])
if len(entries) == 0:
    st.info("No check-ins yet. Add one or try the demo on the main page.")
    st.stop()

journal = entries_to_df(entries)

# Let the user choose how far back to look
periods = {"All time": None, "Last 30 days": 30, "Last 90 days": 90}
period = st.selectbox("Time period", list(periods))
if periods[period] is not None:
    journal = last_days(journal, periods[period])

count_col, pleasant_col, energy_col = st.columns(3)
count_col.metric("Check-ins", len(journal), border=True)
pleasant_col.metric("Avg pleasantness",
                    round(journal["pleasantness"].mean(), 1), border=True)
energy_col.metric("Avg energy",
                  round(journal["energy"].mean(), 1), border=True)

st.subheader("Mood by medication")
st.dataframe(mood_by_medication(journal))

st.subheader("Top 3 feelings on each medication")
ranked = rank_by_medication(journal, "feeling")
st.dataframe(ranked.groupby("medication").head(3), hide_index=True)

st.subheader("Mood over time")
st.line_chart(mood_by_month(journal), x="month",
              y=["avg_pleasantness", "avg_energy"])

st.caption("These are patterns in your check-ins, not proof that a "
           "medication is or isn't working. Bring them to your doctor.")