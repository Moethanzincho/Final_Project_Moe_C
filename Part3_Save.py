# Part 3: Saving Results 
# Author: Moe Thanzin Cho
# Date: 12.12.2026
"""
Description: This file uses SQLite to save language, data and vocabulary words 
             The user's quiz score is saved with them and 
             they can review saved words and scores later
"""

import sqlite3
from datetime import datetime


def connect():
    """Open a connection to the database file.

    Returns a sqlite3 connection object.
    """
    return sqlite3.connect(config.DATABASE_FILE)


def create_tables():
    """
    Create the 3 tables if they do not exist yet:
        sessions: one row each time the user learns a language/topic
        words: the 10 words for each session
        quiz_results: the final scores for each session
    """
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language TEXT,
            topic TEXT,
            date TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER,
            word TEXT,
            translation TEXT,
            sentence TEXT,
            sentence_translation TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER,
            score INTEGER,
            total INTEGER,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()

