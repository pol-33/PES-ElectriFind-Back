from sudoku import Sudoku
import random

def generate_sudoku():

    random_seed = random.randint(0, 1000)

    puzzle = Sudoku(3, seed=random_seed).difficulty(0.5)
    solution = puzzle.solve()

    return puzzle.board, solution.board