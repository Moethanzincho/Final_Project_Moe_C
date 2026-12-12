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
