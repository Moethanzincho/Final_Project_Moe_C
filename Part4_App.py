# Part 4: Integrate the application to a GUI
# Author: Moe Thanzin Cho
# Date: 12.12.2026
"""
Description: A tkinter window connects Parts 1, 2 and 3
             The user enters a language and a topic and then clicks buttons to learn words and take the quiz
             The words, the quiz and the saved results all appear in the window
"""

from tkinter import *

from Part1_Gemini import get_vocabulary, format_vocabulary
from Part2_Quiz import get_quiz, calculate_score
from Part3_Save import (create_tables, save_session, save_score,
                            get_sessions, get_words, get_scores)

class Window():
    """The main window of the Vocabulary Quest application."""

    def __init__(self):
        """Build every part of the window and start the program."""
        create_tables()

        # Variables that remember things between button clicks
        self.words = []          # the current vocabulary words
        self.questions = []      # the current quiz questions
        self.session_id = None   # the database id of the current session
        self.answer_vars = []    # one StringVar per question (holds A, B, C or D)

        self.window = Tk()
        self.window.title("Vocabulary Quest")

        # Row 0 and 1: language
        Label(self.window, text="Enter language: ").grid(row=0, column=0, sticky=W)
        self.language_entry = Entry(self.window, width=20)
        self.language_entry.grid(row=1, column=0, sticky=W)

        # Row 0 and 1: topic
        Label(self.window, text="Enter topic: ").grid(row=0, column=1, sticky=W)
        self.topic_entry = Entry(self.window, width=20)
        self.topic_entry.grid(row=1, column=1, sticky=W)

        # Row 2: the main buttons
        Button(self.window, text="LEARN WORDS", width=14,
               command=self.handle_learn).grid(row=2, column=0, sticky=W)
        Button(self.window, text="TAKE QUIZ", width=14,
               command=self.handle_quiz).grid(row=2, column=1, sticky=W)
        Button(self.window, text="SAVED RESULTS", width=14,
               command=self.handle_saved).grid(row=2, column=2, sticky=W)

        # Row 3: view the words of one saved session
        Label(self.window, text="Session number to view: ").grid(row=3, column=0, sticky=W)
        self.session_entry = Entry(self.window, width=8)
        self.session_entry.grid(row=3, column=1, sticky=W)
        Button(self.window, text="VIEW WORDS", width=14,
               command=self.handle_view_session).grid(row=3, column=2, sticky=W)

        # Row 4: the big text box where all the output appears
        self.output = Text(self.window, width=75, height=14, wrap=WORD)
        self.output.grid(row=4, column=0, columnspan=3, sticky=W)

        # Row 5: an empty frame. The quiz questions will be placed inside it.
        self.quiz_frame = Frame(self.window)
        self.quiz_frame.grid(row=5, column=0, columnspan=3, sticky=W)

        self.show_message("Welcome to Vocabulary Quest!\n"
                          "Type a language and a topic, then click LEARN WORDS.")

        self.window.mainloop()


    def show_message(self, text):
        """Clear the output box and show new text.

        text: the message to display (a string).
        """
        self.output.delete("1.0", END)
        self.output.insert(END, text)
      

    def clear_quiz(self):
        """Remove any quiz questions that are currently on the screen."""
        for widget in self.quiz_frame.winfo_children():
            widget.destroy()
        self.answer_vars = []

  
    def handle_learn(self):
        """Called by LEARN WORDS. Gets words from Gemini, shows and saves them."""
        language = self.language_entry.get().strip()
        topic = self.topic_entry.get().strip()

        # Check that the user typed something in both boxes
        if language == "" or topic == "":
            self.show_message("Please enter both a language and a topic.")
            return

        self.clear_quiz()
        self.show_message("Asking Gemini for words... please wait.")
        self.window.update()  # redraw the window so the message appears now

        # try/except stops the program from crashing if something goes wrong
        try:
            self.words = get_vocabulary(language, topic)
        except Exception as error:
            self.show_message(f"Sorry, something went wrong:\n{error}")
            return

        # Save to the database and remember the session id for the quiz score
        self.session_id = save_session(language, topic, self.words)

        self.show_message(f"{language}: {topic}\n\n" + format_vocabulary(self.words)
                          + "\nClick TAKE QUIZ when you are ready.")


    def handle_quiz(self):
        """Called by TAKE QUIZ. Gets a quiz from Gemini and shows the questions."""
        if len(self.words) == 0:
            self.show_message("Please click LEARN WORDS first.")
            return

        self.clear_quiz()
        self.show_message("Asking Gemini for a quiz... please wait.")
        self.window.update()

        try:
            self.questions = get_quiz(self.words)
        except Exception as error:
            self.show_message(f"Sorry, something went wrong:\n{error}")
            return

        self.show_message("Choose one answer for each question.\n"
                          "Then click SUBMIT QUIZ at the bottom.")
        self.build_quiz_widgets()

  
    def build_quiz_widgets(self):
        """Create a label and four radio buttons for every quiz question."""
        row = 0
        letters = ["A", "B", "C", "D"]

        for i in range(len(self.questions)):
            q = self.questions[i]

            # The question text
            Label(self.quiz_frame, text=f"{i + 1}. {q['question']}",
                  wraplength=520, justify=LEFT).grid(row=row, column=0, sticky=W)
            row = row + 1

            # One StringVar holds the chosen letter for this question
            var = StringVar(value="")
            self.answer_vars.append(var)

            # Four radio buttons, one for each option
            for j in range(4):
                Radiobutton(self.quiz_frame, text=f"{letters[j]}. {q['options'][j]}",
                            variable=var, value=letters[j]).grid(row=row, column=0, sticky=W)
                row = row + 1

        Button(self.quiz_frame, text="SUBMIT QUIZ", width=14,
               command=self.handle_submit).grid(row=row, column=0, sticky=W)


    def handle_submit(self):
        """Called by SUBMIT QUIZ. Scores the quiz, shows results and saves the score."""
        # Collect the chosen letter from every question
        user_answers = []
        for var in self.answer_vars:
            user_answers.append(var.get())

        # Python calculates the score (not Gemini)
        score, result_lines = calculate_score(self.questions, user_answers)
        total = len(self.questions)

        save_score(self.session_id, score, total)

        self.show_message(f"Your score: {score} out of {total}\n\n"
                          + "\n".join(result_lines))
        self.clear_quiz()
      

    def handle_saved(self):
        """Called by SAVED RESULTS. Shows every saved session with its scores."""
        sessions = get_sessions()
        self.clear_quiz()

        if len(sessions) == 0:
            self.show_message("No saved sessions yet.")
            return

        text = "Saved sessions:\n\n"
        for s in sessions:
            text += f"#{s['id']}  {s['language']}, {s['topic']}  {s['date']}\n"
            for result in get_scores(s["id"]):
                text += f"    Score: {result['score']} out of {result['total']}\n"
        text += "\nType a session number above and click VIEW WORDS."
        self.show_message(text)

  
    def handle_view_session(self):
        """Called by VIEW WORDS. Shows the saved words of one session."""
        number_text = self.session_entry.get().strip()

        # Make sure the user typed a real number
        if not number_text.isdigit():
            self.show_message("Please type a session number (for example 1).")
            return

        words = get_words(int(number_text))
        if len(words) == 0:
            self.show_message("No words found for that session number.")
            return

        self.clear_quiz()
        self.show_message(f"Words from session {number_text}:\n\n" + format_vocabulary(words))


if __name__ == "__main__":
    main_window = Window()
