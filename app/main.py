import streamlit as st
import os
import sys
from dotenv import load_dotenv

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)
print(f"BASE_DIR: {BASE_DIR}")
from db.database import init_db


st.set_page_config(page_title="Doc Manager", layout="wide")

st.title("Smart Pdf Manager")

init_db()  # Initialize the database if it doesn't exist

st.divider()

tabs =st.tabs(["Upload", "Search & View", "Analytics"])


# Upload
with tabs[0]:
    pass

# Search & View
with tabs[1]:
    pass

#Analytics
with tabs[2]:
    pass