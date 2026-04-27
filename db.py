import sqlite3

def init_db():
    conn = sqlite3.connect("routes.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS decisions (
            query TEXT,
            route TEXT,
            score REAL
        )
    """)
    conn.commit()
    return conn


def log_decision(conn, query, route, score):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO decisions VALUES (?, ?, ?)",
        (query, route, score)
    )
    conn.commit()