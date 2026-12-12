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


def save_session(language, topic, words):
    """Save the language, the topic and all the words.

    The score is empty (None) for now because the quiz has not been taken.

    language: the language chosen (a string).
    topic: the topic chosen (a string).
    words: the list of word dictionaries.
    Returns the id number of the new session (an integer).
    """
    conn = connect()
    cursor = conn.cursor()

    # The question marks are placeholders. SQLite fills them in safely.
    today = datetime.now().strftime("%Y/%m/%d %H:%M")
    cursor.execute(
        "INSERT INTO sessions (language, topic, score, total, date_played) "
        "VALUES (?, ?, ?, ?, ?)",
        (language, topic, None, None, today)
    )
    session_id = cursor.lastrowid  # the id SQLite gave to this new row

    # Save each word as its own row
    for item in words:
        cursor.execute(
            "INSERT INTO words (session_id, word, translation, sentence, "
            "sentence_translation) VALUES (?, ?, ?, ?, ?)",
            (session_id, item["word"], item["translation"],
             item["sentence"], item["sentence_translation"])
        )

    conn.commit()
    conn.close()
    return session_id


def save_score(session_id, score, total):
    """Add the quiz score to an existing session.

    session_id: which session to update (an integer).
    score: how many questions the user got right (an integer).
    total: how many questions there were (an integer).
    """
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE sessions SET score = ?, total = ? WHERE id = ?",
        (score, total, session_id)
    )

    conn.commit()
    conn.close()


def get_sessions():
    """
    Get all saved sessions, newest first.

    Returns a list of dictionaries with keys "id", "language", "topic", "date"
    """
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, language, topic, date FROM sessions ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()

    sessions = []
    for row in rows:
        sessions.append({"id": row[0], "language": row[1],
                         "topic": row[2], "date": row[3]})
    return sessions


def get_words(session_id):
    """
    Get the saved words for one session.

    Parameters:
        session_id (int): the session id
    Returns:
        list: a list of word dictionaries
    """
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT word, translation, sentence, sentence_translation
        FROM words WHERE session_id = ?
    """, (session_id,))
    rows = cursor.fetchall()
    conn.close()

    words = []
    for row in rows:
        words.append({"word": row[0], "translation": row[1],
                      "sentence": row[2], "sentence_translation": row[3]})
    return words


def get_scores(session_id):
    """
    Get all quiz scores for one session.

    Parameters:
        session_id (int): the session id
    Returns:
        list: a list of dictionaries with keys "score", "total", "date"
    """
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT score, total, date FROM quiz_results WHERE session_id = ?",
                   (session_id,))
    rows = cursor.fetchall()
    conn.close()

    scores = []
    for row in rows:
        scores.append({"score": row[0], "total": row[1], "date": row[2]})
    return scores
