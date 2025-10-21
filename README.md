# 8-Puzzle Solver

## Overview

This project is a web-based 8-puzzle solver that lets users upload any image, which is then sliced into tiles and turned into a sliding puzzle. Users can play the puzzle interactively or let the **A* algorithm** solve it automatically.

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python (Flask)
- **Algorithm:** A* Search Algorithm with Manhattan Distance Heuristic

## Features

- 🖼️ Upload an image and generate a puzzle grid
- 🎮 Interactive tile movement and arrow key support
- 🤖 A* solver to automatically solve the puzzle
- 📊 Move counter and session best score
- ↩️ Undo last move
- 🎉 Confetti animation and full image reveal on success
- 🔄 Play again button for replaying with the same image

## Heuristic Used

The **A* algorithm** uses the **Manhattan Distance heuristic**, which calculates the total number of horizontal and vertical moves each tile is away from its goal position. This heuristic is admissible and ensures optimal pathfinding for the 8-puzzle.

## Key Implementation Highlights

- The frontend is built with semantic HTML and enhanced with CSS for aesthetics. JavaScript handles grid rendering and tile movement.
- The backend is implemented in Flask, which handles image uploads, tile slicing using **Pillow**, and solving the puzzle using A* algorithm with a priority queue.
- Upon solving, the full original image fades in with confetti and a congratulatory message. Session tracking includes move count, best score, and undo stack.

## How to Run

1. Make sure Python 3 is installed on your system.

2. Install the required libraries:
```bash
pip install flask pillow numpy
```

3. Open a terminal and navigate to the project folder.

4. Run the application using:
```bash
python app.py
```

5. Open your browser and go to:
```
http://127.0.0.1:5000
```
Or the URL provided in the terminal.

## How to Play

### Manual Mode
1. Upload any image of your choice
2. The image will be automatically sliced into a 3x3 grid
3. Click tiles adjacent to the empty space or use arrow keys to move them
4. Try to arrange the tiles to recreate the original image

### Auto-Solve Mode
1. Click the "Solve" button after uploading an image
2. Watch as the A* algorithm finds the optimal solution
3. The puzzle will automatically animate through the solution steps

## Algorithm Details

### A* Search
A* is an informed search algorithm that uses a combination of:
- **g(n):** The actual cost from the start to the current node
- **h(n):** The heuristic estimate from the current node to the goal (Manhattan Distance)
- **f(n) = g(n) + h(n):** The total estimated cost

The algorithm explores nodes with the lowest f(n) value first, guaranteeing an optimal solution when using an admissible heuristic.

### Manhattan Distance
For each tile, the Manhattan Distance is calculated as:
```
distance = |current_row - goal_row| + |current_col - goal_col|
```

The total heuristic is the sum of Manhattan Distances for all tiles (excluding the empty space).

## Project Structure

```
8-puzzle-solver/
├── app.py              # Flask backend with A* implementation
├── templates/
│   └── index.html      # Main game interface
├── static/
│   ├── style.css       # Styling
│   └── script.js       # Game logic and interactions
└── uploads/            # Temporary storage for uploaded images
```
