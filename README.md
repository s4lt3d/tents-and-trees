# Tents and Trees

A puzzle generator for the "Tents and Trees" logic puzzle. Places colour-coded tent and tree pairs on a grid following specific adjacency and spacing constraints.

## Features

- **Random generation:** Uses backtracking to generate solvable puzzles
- **Constraint checking:**
  - Each tent is orthogonally adjacent to exactly one tree (both same colour)
  - Tents cannot touch each other (even diagonally)
  - Trees of the same colour cannot be diagonally adjacent
- **Colour coding:** Multiple colours distinguish different tree/tent pairs
- **Terminal rendering:** ANSI colour-coded output in the terminal
- **Configurable puzzle size:** Adjust grid dimensions, pair count, colour count, and randomness

## Requirements

- Python 3.6+ (standard library only)

## Installation

No external dependencies needed.

## Usage

```bash
python tents_and_trees.py
```

Output: Coloured grid showing the generated puzzle printed to the terminal.

## Configuration

Edit these constants at the top of the file:

- `GRID_SIZE` — Grid dimensions (default: 5, creates 5×5 grid)
- `PAIR_COUNT` — Number of tent/tree pairs (default: 9)
- `NUM_COLORS` — Number of colours to use (default: 4; limits pair variety)
- `SEED` — Random seed for reproducible generation (default: None for randomness)
- `MAX_ATTEMPTS` — Maximum generation attempts before giving up (default: 3000)

## Output

Terminal-printed colour grid:

- `T` — Tree (colour varies)
- `.` — Empty cell
- `A` — Tent (colour varies)
- ANSI colours distinguish tree/tent pairs

Example output:

```
🟦T 🟩. 🟥A .  .
. 🟫A 🟦T .  .
...
```

## How It Works

1. **Setup:** Shuffles all grid cells randomly
2. **Placement:** For each cell:
   - Try to place a tent at that cell
   - Check adjacent cells for a place to put a matching tree
   - Verify no conflicts with existing tents or trees
   - Use colour constraints to avoid same-colour adjacency
3. **Retry:** If placement fails, try the next cell
4. **Backtrack:** If generation fails, restart from scratch (up to `MAX_ATTEMPTS`)

## Notes

- Larger `PAIR_COUNT` makes generation harder; increase `MAX_ATTEMPTS` if generation fails
- `SEED` is useful for reproducible puzzle generation (e.g., daily puzzle challenges)
- The puzzle is only valid if all pairs are placed; the generator ensures this before returning
- ANSI colours require a terminal that supports them (most modern terminals do)

## Constraints Enforced

✓ Each tent is orthogonally adjacent to exactly one tree  
✓ Each tree is orthogonally adjacent to exactly one tent  
✓ Tents cannot be diagonally adjacent (no touching corners)  
✓ Trees of the same colour cannot be diagonally adjacent  
✓ Each tent/tree pair has a unique colour
