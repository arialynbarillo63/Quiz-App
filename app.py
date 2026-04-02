from flask import Flask, render_template, jsonify
import json, random

app = Flask(__name__)

# ── Quiz bank ─────────────────────────────────────────────────────────────────
QUESTIONS = [
    {
        "question": "What does HTML stand for?",
        "options": ["Hyper Text Markup Language", "High Tech Modern Language",
                    "Hyper Transfer Markup Level", "Hyper Text Modern Links"],
        "answer": 0, "category": "Web Dev"
    },
    {
        "question": "Which Python keyword is used to define a function?",
        "options": ["func", "define", "def", "function"],
        "answer": 2, "category": "Python"
    },
    {
        "question": "What does CSS stand for?",
        "options": ["Computer Style Sheets", "Cascading Style Sheets",
                    "Creative Style System", "Cascading Script Syntax"],
        "answer": 1, "category": "Web Dev"
    },
    {
        "question": "Which data structure uses LIFO (Last In, First Out)?",
        "options": ["Queue", "Stack", "Array", "Linked List"],
        "answer": 1, "category": "CS Basics"
    },
    {
        "question": "What is the output of: print(type([]))?",
        "options": ["<class 'tuple'>", "<class 'dict'>", "<class 'list'>", "<class 'set'>"],
        "answer": 2, "category": "Python"
    },
    {
        "question": "Which HTTP method is used to send data to a server?",
        "options": ["GET", "DELETE", "POST", "FETCH"],
        "answer": 2, "category": "Web Dev"
    },
    {
        "question": "What symbol is used for comments in Python?",
        "options": ["//", "/*", "#", "--"],
        "answer": 2, "category": "Python"
    },
    {
        "question": "What does 'git commit' do?",
        "options": ["Uploads to GitHub", "Saves a snapshot of your changes",
                    "Merges two branches", "Deletes a file"],
        "answer": 1, "category": "Git"
    },
    {
        "question": "Which tag creates a hyperlink in HTML?",
        "options": ["<link>", "<url>", "<href>", "<a>"],
        "answer": 3, "category": "Web Dev"
    },
    {
        "question": "What does API stand for?",
        "options": ["Application Programming Interface", "Applied Python Integration",
                    "Automated Protocol Input", "Advanced Program Index"],
        "answer": 0, "category": "CS Basics"
    },
    {
        "question": "How do you start a virtual environment in Python (Windows)?",
        "options": ["source venv/activate", "venv\\Scripts\\activate",
                    "python venv start", "activate venv"],
        "answer": 1, "category": "Python"
    },
    {
        "question": "What is the correct way to declare a variable in JavaScript?",
        "options": ["var x = 5", "let x = 5", "const x = 5", "All of the above"],
        "answer": 3, "category": "Web Dev"
    },
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/questions")
def get_questions():
    questions = random.sample(QUESTIONS, min(8, len(QUESTIONS)))
    # Strip the answer index before sending to client
    return jsonify([{
        "id":       i,
        "question": q["question"],
        "options":  q["options"],
        "category": q["category"],
    } for i, q in enumerate(questions)])

@app.route("/answers")
def get_answers():
    # Returns answers separately (after quiz is done)
    questions = random.sample(QUESTIONS, min(8, len(QUESTIONS)))
    # In a real app you'd store the session's question set; this is simplified.
    return jsonify([q["answer"] for q in questions])

@app.route("/full-quiz")
def full_quiz():
    """Returns questions WITH answers embedded (client checks after each answer)."""
    questions = random.sample(QUESTIONS, min(8, len(QUESTIONS)))
    return jsonify([{
        "id":       i,
        "question": q["question"],
        "options":  q["options"],
        "answer":   q["answer"],
        "category": q["category"],
    } for i, q in enumerate(questions)])

if __name__ == "__main__":
    app.run(debug=True)
