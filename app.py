"""app.py - The web version of the Is This Working? check-in"""

import json
from datetime import datetime

import streamlit as st

from emotions import EMOTIONS, choose_quadrant
from medication import load_medications, parse_strength
from models import DayEntry, Emotion, Medication
from stats import report
from storage import entry_to_dict, load_entries


# Titles / Header
st.set_page_config(page_title="Is This Working?", page_icon="🩺")
st.title("Is This Working?")
st.write("Track your mood alongside your medication, so you have a real "
         "answer at your next doctor's appointment.")

# Each visitor gets their own journal, kept only for their visit
if "entries" not in st.session_state:
    st.session_state.entries = []

demo_col, clear_col = st.columns(2)

# Fill the journal with a year of fake check-ins
if demo_col.button("Try the demo", type="primary", width="stretch"):
    st.session_state.entries = load_entries("data/sample_entries.jsonl")

# Empty the journal so demo and real check-ins don't mix
if clear_col.button("Clear journal", width="stretch"):
    st.session_state.entries = []

st.page_link("pages/Findings.py", label="See your findings")

# Search the RxTerms list, or pick None for no medication
med_list = load_medications()
med_choice = st.selectbox("Which medication did you take?",
                          ["None"] + list(med_list))

# Give the user a options to select and build a Medication object
medication = None
if med_choice != "None":
    strength = st.selectbox("Which strength?", med_list[med_choice])
    times_per_day = st.number_input("How many times a day do you take it?",
                                    1, 10, 1)
    dose, unit = parse_strength(strength)
    medication = Medication(med_choice, dose, unit, times_per_day)

# Acquire information from the user ot build out the Emotion object
pleasantness = st.slider("How pleasant are you feeling?", 1, 10, 5)
energy = st.slider("How much energy do you have?", 1, 10, 5)
quadrant = choose_quadrant(pleasantness, energy)
feeling = st.selectbox("Which feeling fits best?", list(EMOTIONS[quadrant]))

if st.button("Save check-in"):
    emotion = Emotion(pleasantness, energy, feeling)
    entry = DayEntry(datetime.now().astimezone(), medication, emotion)
    st.session_state.entries.append(entry_to_dict(entry))
    st.success("Check-in saved!")

# Provides the report i created report() in text on the app
st.text(report(st.session_state.entries))

# Turn the journal into JSON Lines text, one check-in per line
lines = []
for entry in st.session_state.entries:
    lines.append(json.dumps(entry))

# Add a button do that the user can download their journal.
st.download_button("Download my journal", "\n".join(lines),
                   file_name="my_journal.jsonl",
                   disabled=len(lines) == 0)

st.write("Created by Taj Clachar :D")
