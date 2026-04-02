# 🧠 Dev Quiz App

An interactive multiple-choice quiz app built with **Python (Flask)** + a polished **HTML/CSS/JS** frontend. Questions are randomized on every round, covering Python, Web Dev, Git & CS basics.

## Features
- 🎲 8 randomly selected questions per round
- ✅ Instant answer feedback (correct/wrong highlighting)
- 📊 Progress bar and category badges per question
- 🏆 Results screen with score, percentage & motivational message
- 🔄 Play again without refreshing
- 🌙 Dark gradient UI with smooth transitions

## Tech Stack
| Layer    | Tech              |
|----------|-------------------|
| Backend  | Python, Flask     |
| Frontend | HTML, CSS, JS     |

## Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/dev-quiz-app.git
cd dev-quiz-app

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run
python app.py

# 4. Open in browser
# http://127.0.0.1:5000
```

## How to Add Your Own Questions

Open `app.py` and add entries to the `QUESTIONS` list:

```python
{
    "question": "Your question here?",
    "options": ["Option A", "Option B", "Option C", "Option D"],
    "answer": 0,           # index of the correct option (0-based)
    "category": "Python"   # category label shown on the card
},
```

## Project Structure
```
dev-quiz-app/
├── app.py              # Flask backend + question bank
├── requirements.txt
├── templates/
│   └── index.html      # Full frontend (HTML/CSS/JS)
└── README.md
```

## What I Learned
- Serving dynamic data from a Python backend
- Building multi-screen UIs with vanilla JS (no framework)
- Using `random.sample()` to shuffle quiz questions
- CSS transitions and gradient UI design
- Giving users feedback with dynamic class toggling
