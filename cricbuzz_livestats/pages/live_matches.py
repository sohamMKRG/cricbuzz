import streamlit as st
import requests

st.title("🔴 Live Matches")

# Cricbuzz RapidAPI endpoint
URL = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

# Your API Key (replace with your own!)
HEADERS = {
    "X-RapidAPI-Key": "d48565e98fmsh23d1f1e108eefe0p17190fjsnf7f8f46ce027",  # 👈 paste key here
    "X-RapidAPI-Host": "cricbuzz-cricket.p.rapidapi.com"
}

def fetch_live_matches():
    try:
        response = requests.get(URL, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"⚠️ Failed to fetch (status {response.status_code})")
            return None
    except Exception as e:
        st.error(f"Error: {e}")
        return None

data = fetch_live_matches()

if data:
    # Explore structure (useful for debugging)
    # st.json(data)

    matches = data.get("typeMatches", [])
    if matches:
        for match_type in matches:  # ODI, Test, T20I, etc.
            st.subheader(f"🏏 {match_type.get('matchType', 'Unknown')}")
            series_list = match_type.get("seriesMatches", [])
            
            for series in series_list:
                series_obj = series.get("seriesAdWrapper", {})
                series_name = series_obj.get("seriesName", "Unknown Series")
                st.markdown(f"### 📌 {series_name}")
                
                matches = series_obj.get("matches", [])
                for m in matches:
                    info = m.get("matchInfo", {})
                    team1 = info.get("team1", {}).get("teamName", "Team A")
                    team2 = info.get("team2", {}).get("teamName", "Team B")
                    venue = info.get("venueInfo", {}).get("ground", "Unknown Venue")
                    status = info.get("status", "N/A")
                    
                    st.write(f"**{team1} vs {team2}**")
                    st.write(f"🏟️ Venue: {venue}")
                    st.write(f"📊 Status: {status}")
                    st.write("---")
    else:
        st.info("No live matches right now 💤")
else:
    st.warning("Could not load live match data.")
