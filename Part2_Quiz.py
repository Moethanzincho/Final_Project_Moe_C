# Part 2: Create a Quiz 

import json

import setting
from Part1_Gemini import ask_gemini, clean_json_text

def get_quiz(words):
    """Ask Gemini to create a multiple choice quiz from the vocabulary words.

    Enters the list of word dictionaries from Part 1.
    Returns a list of question dictionaries. Each dictionary has these keys:
             question (string), options (list of 4 strings), answer (a letter)
    """
    
    word_lines = []
    for item in words:
        word_lines.append(f"{item['word']} = {item['translation']}")
    word_text = "\n".join(word_lines)

    prompt = (
        f"Here are vocabulary words:\n{word_text}\n\n"
        f"Create a quiz with {setting.NUM_QUESTIONS} multiple choice questions "
        "using ONLY these words. Mix these question types: choose the "
        "correct translation, or choose the word that completes a sentence.\n"
        "Return ONLY a JSON list. Each item must be an object with these keys:\n"
        '"question": the question text,\n'
        '"options": a list of exactly 4 answer choices (plain text, no letters),\n'
        '"answer": the letter of the correct choice, one of A, B, C or D.\n'
        "Do not write anything outside the JSON list."
    )

    answer = ask_gemini(prompt)
    answer = clean_json_text(answer)
    questions = json.loads(answer)

    # Keep only questions that are built correctly
    kept_questions = []
    for q in questions:
        has_keys = "question" in q and "options" in q and "answer" in q
        if has_keys and len(q["options"]) == 4 and q["answer"] in "ABCD":
            kept_questions.append(q)

    return kept_questions
