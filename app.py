"""app.py - The web version of the Is This Working? check-in"""

import json
from datetime import datetime

import streamlit as st

from emotions import EMOTIONS, choose_quadrant
from medication import medication_library
from models import DayEntry, Emotion
from stats import report
from storage import entry_to_dict, load_entries


# Titles / Header
st.title("Is This Working?")
st.subheader("Created by Taj Clachar :D")

# Each visitor gets their own journal, kept only for their visit
if "entries" not in st.session_state:
    st.session_state.entries = []

# Fill the journal with a year of fake check-ins
if st.button("Try the demo"):
    st.session_state.entries = load_entries("data/sample_entries.jsonl")

# Empty the journal so demo and real check-ins don't mix
if st.button("Clear journal"):
    st.session_state.entries = []

# Same medications as main.py, plus the option of not taking one
med_dict = medication_library()
med_dict["none"] = None


def med_label(key):
    """Show the medication's real name in the dropdown"""
    if med_dict[key] is None:
        return "None"
    return med_dict[key].name


med_choice = st.selectbox("Which medication did you take?",
                          list(med_dict), format_func=med_label)
pleasantness = st.slider("How pleasant are you feeling?", 1, 10, 5)
energy = st.slider("How much energy do you have?", 1, 10, 5)

# The feelings list depends on where the two sliders are
quadrant = choose_quadrant(pleasantness, energy)
feeling = st.selectbox("Which feeling fits best?", list(EMOTIONS[quadrant]))

if st.button("Save check-in"):
    emotion = Emotion(pleasantness, energy, feeling)
    entry = DayEntry(datetime.now().astimezone(), med_dict[med_choice],
                     emotion)
    st.session_state.entries.append(entry_to_dict(entry))
    st.success("Check-in saved!")

st.text(report(st.session_state.entries))

# Turn the journal into JSON Lines text, one check-in per line
lines = []
for entry in st.session_state.entries:
    lines.append(json.dumps(entry))

# Add a button do that the user can download their journal.
st.download_button("Download my journal", "\n".join(lines),
                   file_name="my_journal.jsonl",
                   disabled=len(lines) == 0)