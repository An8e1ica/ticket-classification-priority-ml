import sqlite3
from datetime import datetime
import pandas as pd
import os

DB_PATH = "tickets_organizer.db"
def crea_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        oggetto TEXT,
        descrizione TEXT,
        categoria TEXT,
        priorita TEXT,
        data_creazione TEXT
    )
    """)

    conn.commit()

    conn.close()
def salva_ticket(oggetto, descrizione, categoria, priorita):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    data_creazione = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cur.execute("""
        INSERT INTO tickets (oggetto, descrizione, categoria, priorita, data_creazione)
        VALUES (?, ?, ?, ?, ?)
        """, (oggetto, descrizione, categoria, priorita, data_creazione))

    conn.commit()
    print("rowcount:", cur.rowcount)

    cur.execute("SELECT COUNT(*) FROM tickets")
    print("totale righe nel db:", cur.fetchone()[0])


    conn.close()

