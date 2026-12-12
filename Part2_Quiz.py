# Part 2: Create a Quiz 
# Author: Moe Thanzin Cho
# Date: 12.12.2026

"""
Description: This file asks Gemini API for the Vocabulary Quiz.
             It asks Gemini for 10 vocabulary words and for a 5-questions quiz,
             then turns Gemini's answer (JSON text) into Python lists and
             dictionaries
"""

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


def calculate_score(questions, user_answers):
    """
    Compare the user's answers with the correct answers
    Returns the score and a list of result lines to display
    """
    score = 0
    result_lines = []

    # range(len(...)) gives us 0, 1, 2 so we can match question and answer
    for i in range(len(questions)):
        q = questions[i]
        your_answer = user_answers[i]
        correct = (your_answer == q["answer"])

        if correct:
            score += 1
            mark = "Correct"
        else:
            mark = "Wrong"

        if your_answer == "":
            your_answer = "no answer"

        result_lines.append(f"Question {i + 1}: {mark}")
        result_lines.append(f"    Your answer: {your_answer}")
        result_lines.append(f"    Correct answer: {q['answer']}")
        result_lines.append("")

    return score, result_lines

