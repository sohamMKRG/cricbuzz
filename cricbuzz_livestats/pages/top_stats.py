import streamlit as st
import pandas as pd

st.title("📊 Top Stats")

# Mock data (replace later with API/DB)
batting_data = pd.DataFrame({
    "Player": ["Virat Kohli", "Rohit Sharma", "Steve Smith"],
    "Runs": [12000, 9500, 8800],
    "Average": [58.2, 47.1, 49.3]
})

bowling_data = pd.DataFrame({
    "Player": ["Jasprit Bumrah", "Mitchell Starc", "Rashid Khan"],
    "Wickets": [320, 280, 250],
    "Economy": [4.6, 5.1, 6.2]
})

st.subheader("🏏 Top Batting Stats")
st.dataframe(batting_data, use_container_width=True)

st.subheader("🎯 Top Bowling Stats")
st.dataframe(bowling_data, use_container_width=True)
