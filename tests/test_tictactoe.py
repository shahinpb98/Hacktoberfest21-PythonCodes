import pytest

from conftest import load_script

tictactoe = load_script("tictactoe.py")


@pytest.fixture
def game():
    game = tictactoe.TicTacToe()
    game.create_board()
    return game


def test_create_board_builds_an_empty_3x3_board(game):
    assert game.board == [["-"] * 3 for _ in range(3)]


def test_fix_spot_sets_the_player_symbol(game):
    game.fix_spot(1, 2, "X")
    assert game.board[1][2] == "X"


def test_get_random_first_player_returns_zero_or_one(game):
    assert {game.get_random_first_player() for _ in range(50)} <= {0, 1}


def test_is_player_win_detects_a_full_row(game):
    for col in range(3):
        game.fix_spot(0, col, "X")
    assert game.is_player_win("X") is True
    assert game.is_player_win("O") is False


def test_is_player_win_detects_a_full_column(game):
    for row in range(3):
        game.fix_spot(row, 1, "O")
    assert game.is_player_win("O") is True


def test_is_player_win_detects_the_main_diagonal(game):
    for i in range(3):
        game.fix_spot(i, i, "X")
    assert game.is_player_win("X") is True


def test_is_player_win_detects_the_anti_diagonal(game):
    for i in range(3):
        game.fix_spot(i, 2 - i, "O")
    assert game.is_player_win("O") is True


def test_is_player_win_is_false_on_an_empty_board(game):
    assert game.is_player_win("X") is False


def test_is_board_filled(game):
    assert game.is_board_filled() is False

    for row in range(3):
        for col in range(3):
            game.fix_spot(row, col, "X")

    assert game.is_board_filled() is True


@pytest.mark.parametrize("player, expected", [("X", "O"), ("O", "X")])
def test_swap_player_turn(game, player, expected):
    assert game.swap_player_turn(player) == expected


def test_show_board_prints_one_line_per_row(game, capsys):
    game.fix_spot(0, 0, "X")

    game.show_board()

    lines = capsys.readouterr().out.splitlines()
    assert lines == ["X - - ", "- - - ", "- - - "]
