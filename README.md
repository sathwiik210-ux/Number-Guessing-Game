# Number Guessing Game 🎯

A number guessing game built using Python, featuring both a **Terminal Version** and a **Graphical User Interface (GUI) Version** using Tkinter.

The computer generates a random secret number between 1 and 100. The player gets 5 valid attempts to guess the number, with hints provided after each incorrect guess.

## Project Versions

### 1. Terminal Version
A command-line number guessing game that allows players to:
- Guess a randomly generated number between 1 and 100.
- Get "Too Low" or "Too High" hints.
- Play with 5 valid attempts per game.
- Choose whether to play again.

### 2. GUI Version
A graphical version developed using Python's Tkinter library.

Features include:
- Simple graphical interface.
- Input field to enter guesses.
- Guess button to submit answers.
- Feedback displayed directly in the application.
- Maximum of 5 valid attempts per game.
- Invalid input handling.
- Play Again option through a popup message box.
- Automatic reset when starting a new game.
- Guess button gets disabled when the game ends.

## Project Structure

```text
Number_Guessing_Game/
│
├── number_guessing_game.py
├── number_guessing_gui.py
└── README.md
```

## How to Run

Make sure Python is installed on your system.

**Run the Terminal Version:**

```bash
python number_guessing_game.py
```

**Run the GUI Version:**

```bash
python number_guessing_gui.py
```

## Concepts Used

- Python Functions
- Random Number Generation
- Conditional Statements
- Loops
- Exception Handling (`try-except`)
- Global Variables
- Module Imports
- Tkinter GUI Development
- Event-Driven Programming

## Future Improvements

- Difficulty Levels (Easy, Medium, Hard)
- Score Tracking


## Learning Experience

This project was built as a hands-on approach to learning Python. Starting with a simple terminal-based game, it was later extended into a graphical application using Tkinter.

The goal was not just to make the game work, but to understand the logic, functions, error handling, and GUI interactions behind it.