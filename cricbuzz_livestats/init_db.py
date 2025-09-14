from utils.db_connection import get_connection

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Players table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS players (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        country TEXT,
        role TEXT,
        batting_style TEXT,
        bowling_style TEXT
    )""")

    # Teams table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        country TEXT,
        coach TEXT
    )""")

    # Matches table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS matches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT,
        date DATE,
        venue TEXT,
        team1_id INTEGER,
        team2_id INTEGER,
        winner_id INTEGER,
        FOREIGN KEY (team1_id) REFERENCES teams(id),
        FOREIGN KEY (team2_id) REFERENCES teams(id),
        FOREIGN KEY (winner_id) REFERENCES teams(id)
    )""")

    # Series table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS series (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        host_country TEXT,
        format TEXT,
        start_date DATE,
        end_date DATE
    )""")

    # Player Stats table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS player_stats (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        player_id INTEGER,
        match_id INTEGER,
        runs INTEGER,
        wickets INTEGER,
        catches INTEGER,
        FOREIGN KEY (player_id) REFERENCES players(id),
        FOREIGN KEY (match_id) REFERENCES matches(id)
    )""")

    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

if __name__ == "__main__":
    init_db()
