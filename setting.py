# setting.py
# shared settings for the project 
import os 

# Export own key in terminal
API_KEY = os.environ.get("GEMINI_API_KEY", "")

# The Gemini model in use
MODEL_NAME = "gemini-3.5-flash-lite"

# The number of words to generate for the vocabulary list (part 1)
NUM_WORDS = 10

# The number of questions to generate for the quiz (part 2)
NUM_QUESTIONS = 5

# The name of the SQLite database file 
DB_FILE = "vocab_quest.db"
