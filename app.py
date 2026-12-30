"""app.py - Starts the web app and sets up the page menu"""

import streamlit as st

st.set_page_config(page_title="Is This Working?", page_icon="🩺")

page = st.navigation([
    st.Page("pages/Home.py", title="Home", default=True),
    st.Page("pages/Findings.py", title="Findings")])
page.run()