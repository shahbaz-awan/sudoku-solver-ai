# Sudoku Solver AI

Intelligent Sudoku puzzle solver using AI algorithms. Implements backtracking and constraint satisfaction techniques to solve puzzles of varying difficulty levels efficiently.

## Features

- **Multiple AI Algorithms**:
  - **Backtracking Algorithm**: Classic depth-first search with constraint checking
  - **Arc Consistency 3 (AC-3)**: Constraint propagation for efficient solving
  
- **Interactive GUI**: Built with Tkinter for seamless user interaction
- **Multiple Difficulty Levels**: Easy, Medium, and Hard puzzles
- **Pre-loaded Puzzles**: 4 unique puzzles per difficulty level (12 total)
- **Animated Solution**: Watch the AI solve the puzzle step-by-step
- **Visual Feedback**: Color-coded grid with victory animation

## Algorithms

### Backtracking Algorithm
A recursive algorithm that:
- Attempts to fill empty cells with valid numbers (1-9)
- Backtracks when a constraint violation is detected
- Uses constraint checking to ensure Sudoku rules are maintained
- Guarantees finding a solution if one exists

### Arc Consistency 3 (AC-3)
A constraint satisfaction algorithm that:
- Maintains domain consistency across all variables
- Reduces the search space through forward checking
- Propagates constraints to eliminate invalid values
- More efficient than pure backtracking for many puzzles

## Requirements

```
tkinter
numpy
Pillow
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/shahbaz-awan/sudoku-solver-ai.git
cd sudoku-solver-ai
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

**Note**: `tkinter` usually comes pre-installed with Python. If not, install it using your system package manager.

## Usage

Run the application:
```bash
python main.py
```

### How to Use:

1. **Select Difficulty**: Use the menu bar to choose difficulty level (Easy, Medium, Hard)

2. **Choose Puzzle**: Select from 4 different puzzles using radio buttons

3. **Select Algorithm**: Choose between:
   - Arc Consistency 3
   - Backtracking

4. **Reset**: Click the "Reset" button to load a new puzzle

5. **Solve**: Click the "Solve" button to watch the AI solve the puzzle

### Controls

- **Menu Bar → Difficulty Level**: Change puzzle difficulty
- **Reset Button**: Load selected puzzle
- **Solve Button**: Start the solving algorithm
- **Algorithm Selection**: Choose solving method via radio buttons
- **Puzzle Selection**: Choose from 4 puzzles per difficulty

## Visual Guide

- **Black Numbers**: Pre-filled puzzle values (original puzzle)
- **Sea Green Numbers**: AI-filled values during solving
- **Blue Lines**: Major 3x3 block separators
- **Gray Lines**: Cell separators
- **Dark Orange Circle**: Victory indicator when puzzle is solved

## Technical Details

### Sudoku Rules

The solver ensures:
- Each row contains digits 1-9 without repetition
- Each column contains digits 1-9 without repetition
- Each 3x3 sub-grid contains digits 1-9 without repetition

### Grid Representation

- **Grid Size**: 9x9
- **Cell Size**: 50x50 pixels
- **Total Dimensions**: 490x490 pixels
- **Data Structure**: 2D list (9 lists of 9 elements each)

### Solving Strategy

1. **Domain Initialization**: Each empty cell starts with domain [1,2,3,4,5,6,7,8,9]
2. **Constraint Propagation**: Values are eliminated based on Sudoku rules
3. **Search**: Algorithm searches for valid assignments
4. **Backtracking**: Invalid paths are abandoned and alternatives explored
5. **Solution Verification**: Final grid is validated against all constraints

## Performance

- **Animated Solving**: 0.5-second delay between moves for visualization
- **Random Move Display**: Moves are displayed in random order for visual effect
- **Efficient Solving**: AC-3 typically faster than pure backtracking

## Project Structure

```
sudoku-solver-ai/
│
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
├── back.jpg            # Background image for main window
├── back2.png           # Background image for control panel
└── README.md           # This file
```

## Puzzles Included

- **Easy**: 4 puzzles with ~40+ prefilled cells
- **Medium**: 4 puzzles with ~30-35 prefilled cells
- **Hard**: 4 puzzles with fewer prefilled cells

## License

This project is open source and available for educational purposes.

## Author

Shahbaz Awan

## Future Enhancements

- Custom puzzle input
- Difficulty analyzer
- Solution statistics (time, moves)
- Hint system
- Multiple solution detection
- Puzzle generator
