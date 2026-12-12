# Part 4: Integrate the application to a GUI
# Author: Moe Thanzin Cho
# Date: 12.12.2026
"""
Description: A tkinter window connects Parts 1, 2 and 3
             The user enters a language and a topic and then clicks buttons to learn words and take the quiz
             The words, the quiz and the saved results all appear in the window
"""

from tkinter import *

import setting
from Part1_Gemini import get_vocabulary, format_vocabulary
from Part2_Quiz import get_quiz, calculate_score
from Part3_Save import (create_tables, save_session, save_score,
                            get_sessions, get_words, get_scores)
