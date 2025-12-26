import sqlite3

conn = sqlite3.connect("simulations.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS simulations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    start TEXT,
    end TEXT,
    cost INTEGER
)
""")
conn.commit()

def save_simulation(start, end, cost):
    cursor.execute(
        "INSERT INTO simulations (start, end, cost) VALUES (?, ?, ?)",
        (str(start), str(end), cost)
    )
    conn.commit()
