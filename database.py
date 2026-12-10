import sqlite3
import json
from datetime import datetime

DB_NAME = "psyche_logs.db"

def init_db():
    # Connect to SQLite (creates the file automatically if missing)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Create table for storing journal entries and AI analysis
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            character_or_user TEXT,
            raw_text TEXT,
            analysis_json TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_entry(name, raw_text, analysis_dict):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    json_str = json.dumps(analysis_dict)

    cursor.execute('''
        INSERT INTO entries (timestamp, character_or_user, raw_text, analysis_json)
        VALUES (?, ?, ?, ?)
    ''', (now, name, raw_text, json_str))

    conn.commit()
    conn.close()

def get_all_entries(name=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    if name:
        cursor.execute('SELECT * FROM entries WHERE character_or_user = ? ORDER BY id ASC', (name,))
    else:
        cursor.execute('SELECT * FROM entries ORDER BY id ASC')

    rows = cursor.fetchall()
    conn.close()

    results = []
    for row in rows:
        results.append({
            "id": row[0],
            "timestamp": row[1],
            "name": row[2],
            "raw_text": row[3],
            "analysis": json.loads(row[4])
        })
    return results
