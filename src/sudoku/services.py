from sudoku import Sudoku
import random

def generate_sudoku():

    random_seed = random.randint(0, 1000)

    difficulty_seed = random.uniform(0.45, 0.85)
    #print(difficulty_seed)

    puzzle = Sudoku(3, seed=random_seed).difficulty(difficulty_seed)
    solution = puzzle.solve()

    return puzzle.board, solution.board