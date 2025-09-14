from utils.db_connection import get_connection

def seed_data():
    conn = get_connection()
    cursor = conn.cursor()

    # Insert Teams
    cursor.executemany("""
    INSERT INTO teams (name, country, coach)
    VALUES (?, ?, ?)
    """, [
        ("India", "India", "Rahul Dravid"),
        ("Australia", "Australia", "Andrew McDonald")
    ])

    # Insert Players
    cursor.executemany("""
    INSERT INTO players (name, country, role, batting_style, bowling_style)
    VALUES (?, ?, ?, ?, ?)
    """, [
        ("Virat Kohli", "India", "Batsman", "Right-hand bat", None),
        ("Rohit Sharma", "India", "Batsman", "Right-hand bat", None),
        ("Jasprit Bumrah", "India", "Bowler", "Right-hand bat", "Right-arm fast"),
        ("Steve Smith", "Australia", "Batsman", "Right-hand bat", None),
        ("Pat Cummins", "Australia", "Bowler", "Right-hand bat", "Right-arm fast")
    ])

    # Insert Series
    cursor.execute("""
    INSERT INTO series (name, host_country, format, start_date, end_date)
    VALUES (?, ?, ?, ?, ?)
    """, (
        "Border-Gavaskar Trophy 2023", "India", "Test", "2023-02-09", "2023-03-13"
    ))

    # Insert Match
    cursor.execute("""
    INSERT INTO matches (description, date, venue, team1_id, team2_id, winner_id)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        "India vs Australia - 1st Test", "2023-02-09", "Nagpur", 1, 2, 1
    ))

    # Insert Player Stats
    cursor.executemany("""
    INSERT INTO player_stats (player_id, match_id, runs, wickets, catches)
    VALUES (?, ?, ?, ?, ?)
    """, [
        (1, 1, 120, 0, 1),   # Virat Kohli
        (2, 1, 90, 0, 0),    # Rohit Sharma
        (3, 1, 15, 5, 0),    # Jasprit Bumrah
        (4, 1, 75, 0, 1),    # Steve Smith
        (5, 1, 20, 4, 0)     # Pat Cummins
    ])

    conn.commit()
    conn.close()
    print("✅ Sample data inserted successfully!")

if __name__ == "__main__":
    seed_data()
