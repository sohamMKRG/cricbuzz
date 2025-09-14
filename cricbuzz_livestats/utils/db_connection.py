import sqlite3
import streamlit as st

DB_PATH = "cricbuzz.db"  # database file will be created in project root

def get_connection():
    try:
        conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        return conn
    except Exception as e:
        st.error(f"Database connection failed: {e}")
        return None
