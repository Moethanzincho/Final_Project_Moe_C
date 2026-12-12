# Part 1: Learning with Gemini 
# Author: Moe Thanzin Cho
# Date: 11.12.2026
"""
Description: The user picks a language and a topic
             Gemini creates 10 vocabulary words for that topic
             Each word is shown with its translation and an example sentence
"""

import json
from google import genai

import setting 

def ask_gemini(prompt):
    """
    Send a question or instruction to Gemini
    Returns a text answer (string)
    """
    client = genai.Client(api_key = setting.API_KEY)
    response = client.models.generate_content(
        model = setting.MODEL_NAME,
        contents = prompt)

    return response.text


def clean_json_text(text):
    """
    Remove extra markdown that Gemini sometimes adds
    Enters raw reply from Gemini and,
    returns text that json.loads can read
    """
    text = text.strip()
    if text.startswith("```"):
        # Remove the first line (```json) and the last ```
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0]
    return text.strip()


def get_vocabulary(language, topic):
    """
    Ask Gemini for vocabulary words about a topic in a chosen language
    Takes a language (string) and a topic (string)
    Returns a list of dictionaries with word, translation, sentence and sentence_translation
    """
    # Build the prompt and ask for JSON so Python can read the answer
    prompt = f"""
Generate {setting.NUM_WORDS} vocabulary words in {language} about the topic: {topic}
Answer ONLY with a JSON list
Each item must look like this:
{{
  "word": "word in {language}",
  "translation": "English translation",
  "sentence": "sentence in {language} using the word",
  "sentence_translation": "English translation of the sentence"
}}
"""
    # Get the answer and clean it up
    answer = ask_gemini(prompt)
    answer = clean_json_text(answer)

    # Turn the JSON text into a real Python list of dictionaries
    words = json.loads(answer)

    # Keep only the words that have all four pieces of information
    kept_keys = ["word", "translation", "sentence", "sentence_translation"]
    kept_words = []
    for item in words:
        if all(key in item for key in kept_keys):
            kept_words.append(item)

    return kept_words


def format_vocabulary(words):
    """
    Turn the list of word dictionaries into text to display
    Returns one string with every word, translation and sentence
    """
    lines = []
    number = 1

    for item in words:
        lines.append(f"{number}. {item['word']} = {item['translation']}")
        lines.append(f"    Sentence: {item['sentence']}")
        lines.append(f"    Meaning: {item['sentence_translation']}")
        lines.append("")
        number += 1

    return "\n".join(lines)
