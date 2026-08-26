import copy

from conftest import load_script

sudoku = load_script("sudoku-game-solver.py")

PUZZLE = [
    [7, 8, 0, 4, 0, 0, 1, 2, 0],
    [6, 0, 0, 0, 7, 5, 0, 0, 9],
    [0, 0, 0, 6, 0, 1, 0, 7, 8],
    [0, 0, 7, 0, 4, 0, 2, 6, 0],
    [0, 0, 1, 0, 5, 0, 9, 3, 0],
    [9, 0, 4, 0, 6, 0, 0, 0, 5],
    [0, 7, 0, 3, 0, 0, 0, 1, 2],
    [1, 2, 0, 0, 0, 7, 4, 0, 0],
    [0, 4, 9, 2, 0, 6, 0, 0, 7],
]


def test_empty_coord_returns_first_empty_cell_in_row_major_order():
    assert sudoku.empty_coord(copy.deepcopy(PUZZLE)) == (0, 2)


def test_empty_coord_returns_none_for_a_full_board():
    full = [[(row * 3 + row // 3 + col) % 9 + 1 for col in range(9)] for row in range(9)]
    assert sudoku.empty_coord(full) is None


def test_rule_rejects_value_already_in_row():
    assert sudoku.rule(copy.deepcopy(PUZZLE), 0, 2, 7) == 1


def test_rule_rejects_value_already_in_column():
    assert sudoku.rule(copy.deepcopy(PUZZLE), 2, 0, 6) == 1


def test_rule_rejects_value_already_in_the_same_3x3_box():
    board = [[0] * 9 for _ in range(9)]
    board[0][0] = 5
    assert sudoku.rule(board, 2, 2, 5) == 1


def test_rule_accepts_a_legal_value():
    assert sudoku.rule(copy.deepcopy(PUZZLE), 0, 2, 5) == 0


def test_back_tracking_solves_the_puzzle():
    board = copy.deepcopy(PUZZLE)

    assert sudoku.back_tracking(board) is True

    for row in board:
        assert sorted(row) == list(range(1, 10))
    for col in range(9):
        assert sorted(board[row][col] for row in range(9)) == list(range(1, 10))
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            box = [
                board[r][c]
                for r in range(box_row, box_row + 3)
                for c in range(box_col, box_col + 3)
            ]
            assert sorted(box) == list(range(1, 10))


def test_back_tracking_keeps_the_given_values():
    board = copy.deepcopy(PUZZLE)

    sudoku.back_tracking(board)

    for row in range(9):
        for col in range(9):
            if PUZZLE[row][col] != 0:
                assert board[row][col] == PUZZLE[row][col]


def test_back_tracking_returns_false_for_an_unsolvable_puzzle():
    board = copy.deepcopy(PUZZLE)
    sudoku.back_tracking(board)

    # Empty the last cell and duplicate its value elsewhere in the same row,
    # so no digit can legally complete the board any more.
    missing = board[8][8]
    board[8][8] = 0
    board[8][0] = missing

    assert sudoku.back_tracking(board) is False


def test_board_prints_nine_rows_and_two_separators(capsys):
    sudoku.board(copy.deepcopy(PUZZLE))

    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 11
    assert lines.count("-------------------------") == 2
