import sqlite3
from datetime import datetime

import config
def _now():
    return datetime.now().isoformat(sep=" ", timespec="seconds")   # time '2026-12-17 08:56:03'

#create tables
def init_db():
    conn = sqlite3.connect(config.DB_FILE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            time   TEXT NOT NULL,
            device TEXT NOT NULL,
            value  TEXT NOT NULL
        )""")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            time    TEXT NOT NULL,
            level   TEXT NOT NULL,
            device  TEXT NOT NULL,
            message TEXT NOT NULL
        )""")
    conn.commit()
    conn.close()

#add to readings table
def add_reading(device, value):
    conn = sqlite3.connect(config.DB_FILE)
    conn.execute("INSERT INTO readings (time, device, value) VALUES (?, ?, ?)",
                 (_now(), device, str(value)))
    conn.commit()
    conn.close()

#add to aleart table
def add_alert(level, device, message):
    conn = sqlite3.connect(config.DB_FILE)
    conn.execute("INSERT INTO alerts (time, level, device, message) VALUES (?, ?, ?, ?)",
                 (_now(), level, device, message))
    conn.commit()
    conn.close()

# read readings
def get_readings(device, limit=100):
    """Last `limit` readings of one device, oldest first: [(time, value), ...]"""
    conn = sqlite3.connect(config.DB_FILE)
    rows = conn.execute("SELECT time, value FROM readings WHERE device = ? "
                        "ORDER BY id DESC LIMIT ?", (device, limit)).fetchall()
    conn.close()
    return rows[::-1]

#read alerts
def get_alerts(limit=50):
    """Last `limit` alerts, newest first: [(time, level, device, message), ...]"""
    conn = sqlite3.connect(config.DB_FILE)
    rows = conn.execute("SELECT time, level, device, message FROM alerts "
                        "ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    conn.close()
    return rows


