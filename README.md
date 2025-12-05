# Tic-Tac-Toe AI with Minimax (CIS 479 Project)

This project is an **unbeatable Tic-Tac-Toe game** built in Python.  
A human player competes against an AI agent that uses the **Minimax algorithm** to always play optimally.  
The project also includes a **Pygame graphical interface** for interactive play.

> Course: CIS 479 – Introduction to Artificial Intelligence  
> Team: Eman Sedqi, Sebastian Beta, Lulu Chen, Alex Boccaccio

---

## Project Overview

- Implements **Minimax** for a two-player, zero-sum game (Tic-Tac-Toe)
- AI evaluates future board states and chooses the **optimal move**
- Uses **Pygame** for a clickable 3×3 grid and visual feedback
- Supports:
  - Human vs AI
  - Start menu (choose who goes first)
  - Restart after a game ends

This project demonstrates core AI concepts such as adversarial search, state representation, and game-tree evaluation in a simple and visual way.

---

## How the AI Works

- The board is represented as a list of 9 cells (`X`, `O`, or empty).
- The **Minimax algorithm**:
  - Recursively explores all legal moves
  - Alternates between maximizing (AI) and minimizing (human) turns
  - Assigns scores to terminal states:
    - `+1` → AI wins  
    - `-1` → Human wins  
    - `0` → Tie
- The AI selects the move with the **highest Minimax score**, guaranteeing it will never lose.

---

## User Interface (Pygame)

The Pygame UI provides:

- A 3×3 Tic-Tac-Toe grid
- Mouse input for human moves
- Visual X and O drawing
- Start menu:
  - Press **1** → Human goes first (X)
  - Press **2** → AI goes first (O)
- End-of-game message and **R** to return to the menu

---

## How to Run

### 1. Install dependencies

We recommend using Python 3.10+.

```bash
pip install pygame
```

### 2. Run the game
```bash
python tic_tac_toe_pygame.py
```
