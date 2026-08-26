import pytest

from conftest import load_script

quiz = load_script("QuizGame.py", "quiz_game")


@pytest.fixture(autouse=True)
def reset_score(monkeypatch):
    monkeypatch.setattr(quiz, "score", 0)


def test_correct_answer_increases_the_score(capsys):
    quiz.check_guess("polar bear", "Polar Bear")

    assert quiz.score == 1
    assert "Correct Answer" in capsys.readouterr().out


def test_correct_answer_on_a_retry_increases_the_score(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda *_: "cheetah")

    quiz.check_guess("lion", "Cheetah")

    assert quiz.score == 1


def test_three_wrong_answers_reveal_the_answer(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda *_: "lion")

    quiz.check_guess("lion", "Blue Whale")

    assert quiz.score == 0
    assert "The Correct answer is" in capsys.readouterr().out
