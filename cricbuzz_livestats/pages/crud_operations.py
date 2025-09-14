import streamlit as st
import pandas as pd
from utils.db_connection import get_connection

st.title("🛠️ CRUD Operations - Player Management")

# Connect to database
conn = get_connection()
if conn is None:
    st.stop()
cursor = conn.cursor()

# Create table if not exists (works for SQLite/MySQL/Postgres)
cursor.execute("""
CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    runs INTEGER,
    wickets INTEGER
)
""")
conn.commit()

# --- READ: Show all players ---
st.subheader("📋 Current Players in Database")
cursor.execute("SELECT * FROM players")
rows = cursor.fetchall()
df = pd.DataFrame(rows, columns=["ID", "Name", "Runs", "Wickets"])
st.dataframe(df)

# --- CREATE: Add new player ---
st.subheader("➕ Add a New Player")
with st.form("add_player_form"):
    name = st.text_input("Player Name")
    runs = st.number_input("Runs", min_value=0, step=1)
    wickets = st.number_input("Wickets", min_value=0, step=1)
    submitted = st.form_submit_button("Add Player")
    if submitted and name:
        cursor.execute("INSERT INTO players (name, runs, wickets) VALUES (?, ?, ?)",
                       (name, runs, wickets))
        conn.commit()
        st.success(f"✅ {name} added successfully!")

# --- UPDATE: Modify player ---
st.subheader("✏️ Update Player Stats")
player_ids = [row[0] for row in rows]
if player_ids:
    selected_id = st.selectbox("Select Player ID to Update", player_ids)
    new_runs = st.number_input("New Runs", min_value=0, step=1)
    new_wickets = st.number_input("New Wickets", min_value=0, step=1)
    if st.button("Update Player"):
        cursor.execute("UPDATE players SET runs = ?, wickets = ? WHERE id = ?",
                       (new_runs, new_wickets, selected_id))
        conn.commit()
        st.success("✅ Player updated successfully!")

# --- DELETE: Remove player ---
st.subheader("🗑️ Delete Player")
if player_ids:
    del_id = st.selectbox("Select Player ID to Delete", player_ids, key="delete")
    if st.button("Delete Player"):
        cursor.execute("DELETE FROM players WHERE id = ?", (del_id,))
        conn.commit()
        st.warning(f"⚠️ Player with ID {del_id} deleted!")

conn.close()
