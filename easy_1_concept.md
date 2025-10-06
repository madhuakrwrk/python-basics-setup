
# Python Basics & Setup — what it actually means in my project

My goal with Python is straightforward: write code that runs the same way on my machine and on anyone else’s. For this assignment I kept things simple and repeatable, and here’s what “Python Basics & Setup” meant in practice.

## 1) A clean place to work (virtual environment)
I made a project folder and created a virtual environment (`.venv`). That gives this project its own copy of Python packages, so other projects on my laptop can’t break it. When I see `(.venv)` in the terminal, I know I’m in the right sandbox.

## 2) One source of truth for packages
Anything the code needs (NumPy, pandas, scikit-learn, etc.) goes into `requirements.txt`. Installing is one command:  
`pip install -r requirements.txt`.  
This makes the setup repeatable for the grader or anyone else.

## 3) Running code is just a terminal command
I run files from the VS Code terminal 
If something looks off, I add a quick `print()` or check shapes and types. Keeping all runs in the same terminal (with the venv active) avoids weird path or version issues.

## 4) The basic building blocks I actually used
- **Variables & types**: numbers, strings, lists, dicts, and arrays (via NumPy).
- **Control flow**: `if` checks and simple loops.
- **Functions**: small, named pieces of logic so I can reuse code.
- **Imports**: pull in libraries (`import numpy as np`, `from sklearn...`) instead of reinventing the wheel.
- **Modules / files**: separate files for each task to keep things tidy.

## 5) How those basics showed up in each challenge
- **Easy 2 (toy example)**: I wrote a tiny script that turns a list of numbers into quick stats (count, mean, min, max, std). It proved the environment works and that I can import and use a package (NumPy).
- **Intermediate 1 (real dataset)**: I loaded a small dataset, split it into train/test, scaled features, fit a ridge regression, and printed R² and MAE. This is the same core Python idea—clear steps, readable code—but applied to real data.
- **Intermediate 2 (library best-practice)**: I used a scikit-learn `Pipeline` and `GridSearchCV` to avoid manual preprocessing and to tune hyperparameters in a clean, reproducible way.
- **Hard 1 (performance)**: I compared a slow Python loop to a fast NumPy vectorized version. The lesson: write Python, but let optimized libraries do the heavy lifting when speed matters.
- **Hard 2 (mini project)**: I glued everything together—train a model, save it with `joblib`, and load it to make a prediction. The project structure (a `pipeline.py` plus a simple `app.py`) shows how to turn code into a tiny, end-to-end workflow.

## 6) Project hygiene and sharing
- **`.gitignore`** keeps junk like `.venv/` and `__pycache__/` out of the repo.
- **README** explains how to run each file.
- **Git + GitHub** record each change and make it easy to share a clean snapshot for review.

## 7) What I learned (the short list)
- Create a venv, activate it, and keep installs scoped to the project.
- Capture dependencies in `requirements.txt` so anyone can recreate the setup.
- Run scripts consistently from the VS Code terminal.
- Use simple, readable Python first; use libraries (NumPy / scikit-learn) for speed and structure.
- Keep the repo tidy and version-controlled so results are easy to reproduce.

**In one sentence:** Python Basics & Setup is about giving my code a stable home (venv), a clear recipe for dependencies (`requirements.txt`), and a simple way to run and share everything (VS Code terminal + Git/GitHub) — the rest of the assignment is just applying those basics to data, modeling, performance, and a tiny end-to-end project.

