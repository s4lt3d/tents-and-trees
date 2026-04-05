import random
from dataclasses import dataclass
from typing import Tuple, Dict, Set

# =======================
# CONFIG
# =======================

GRID_SIZE = 5
PAIR_COUNT = 9
NUM_COLORS = 4
SEED = None
MAX_ATTEMPTS = 3000

# =======================

Pos = Tuple[int, int]

PALETTE = [
    "\033[91m", "\033[92m", "\033[94m",
    "\033[95m", "\033[93m", "\033[96m"
]
RESET = "\033[0m"


def colored(symbol: str, color_index: int) -> str:
    return PALETTE[color_index % len(PALETTE)] + symbol + RESET


def in_bounds(n, r, c):
    return 0 <= r < n and 0 <= c < n


def ortho_neighbors(n, p):
    r, c = p
    return [(rr, cc) for rr, cc in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)] if in_bounds(n, rr, cc)]


def king_neighbors(n, p):
    r, c = p
    return [(rr, cc)
            for dr in (-1,0,1)
            for dc in (-1,0,1)
            if not (dr==0 and dc==0)
            if in_bounds(n, rr:=r+dr, cc:=c+dc)]


def tents_conflict(n: int, tents: Set[Pos], p: Pos) -> bool:
    return p in tents or any(q in tents for q in king_neighbors(n, p))


def same_color_tree_conflict(tree_colors: Dict[Pos, int], p: Pos, color: int) -> bool:
    return any(q in tree_colors and tree_colors[q] == color for q in king_neighbors(GRID_SIZE, p))


@dataclass
class Puzzle:
    size: int
    tree_colors: Dict[Pos, int]


@dataclass
class Solution:
    tents: Dict[Pos, int]
    pairing: Dict[Pos, Pos]


# =======================
# Generator
# =======================

def generate_layout(n, pairs, num_colors, rng):
    tents: Dict[Pos, int] = {}
    tree_colors: Dict[Pos, int] = {}
    pairing: Dict[Pos, Pos] = {}

    cells = [(r,c) for r in range(n) for c in range(n)]
    rng.shuffle(cells)

    for p in cells:
        if len(tents) >= pairs:
            break

        # Tent spacing rule
        if tents_conflict(n, set(tents.keys()), p):
            continue

        adj = ortho_neighbors(n, p)
        rng.shuffle(adj)

        for tpos in adj:
            if tpos in tree_colors or tpos in tents:
                continue

            # Try colors until one fits adjacency rule
            colors = list(range(num_colors))
            rng.shuffle(colors)
            placed = False

            for color in colors:
                if not same_color_tree_conflict(tree_colors, tpos, color):
                    tents[p] = color
                    tree_colors[tpos] = color
                    pairing[tpos] = p
                    placed = True
                    break

            if placed:
                break

    if len(tents) != pairs:
        return None

    return tree_colors, tents, pairing


# =======================
# Rendering
# =======================

def render_puzzle(puz: Puzzle):
    print("\nPUZZLE")
    grid = [["." for _ in range(puz.size)] for _ in range(puz.size)]
    for (r,c), color in puz.tree_colors.items():
        grid[r][c] = colored("T", color)
    for row in grid:
        print(" ".join(row))


def render_solution(puz: Puzzle, sol: Solution):
    print("\nSOLUTION")
    grid = [["." for _ in range(puz.size)] for _ in range(puz.size)]

    for (r,c), color in puz.tree_colors.items():
        grid[r][c] = colored("T", color)

    for (r,c), color in sol.tents.items():
        grid[r][c] = colored("A", color)

    for row in grid:
        print(" ".join(row))


# =======================
# RUN
# =======================

rng = random.Random(SEED)

for attempt in range(MAX_ATTEMPTS):
    layout = generate_layout(GRID_SIZE, PAIR_COUNT, NUM_COLORS, rng)
    if layout:
        tree_colors, tents, pairing = layout
        puzzle = Puzzle(GRID_SIZE, tree_colors)
        solution = Solution(tents, pairing)
        break
else:
    raise RuntimeError("Generation failed. Try more colors or fewer pairs.")

render_puzzle(puzzle)
render_solution(puzzle, solution)