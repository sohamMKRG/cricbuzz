import streamlit as st
import pandas as pd
from utils.db_connection import get_connection

st.title("📊 SQL Queries & Analytics")

# Get DB connection
conn = get_connection()
cursor = conn.cursor()

# Query all players
st.subheader("All Players in Database")
players = cursor.execute("SELECT * FROM players").fetchall()
df = pd.DataFrame(players, columns=["ID", "Name", "Runs", "Wickets"])
st.dataframe(df)

# Run custom queries
st.subheader("Run Your Own SQL Query")
query = st.text_area("Enter SQL query:", "SELECT * FROM players;")

if st.button("Run Query"):
    try:
        results = cursor.execute(query).fetchall()
        cols = [description[0] for description in cursor.description]
        df_query = pd.DataFrame(results, columns=cols)
        st.dataframe(df_query)
    except Exception as e:
        st.error(f"Error: {e}")

conn.close()
