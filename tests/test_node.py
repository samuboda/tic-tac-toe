import pytest

from tictactoev2.game import game
from tictactoev2.node import Node


@pytest.fixture
def board1():
    return Node([0, 0, 0, 0, 0, 0, 0, 0, 0, 0], -1)


@pytest.fixture
def board2():
    return Node([1, 0, -1, 1, -1, -1, 1, 0, 0], -1)


@pytest.fixture
def board3():
    return Node([1, 0, -1, 1, -1, -1, 0, 0, 0], 1)


@pytest.fixture
def board4():
    return Node([0, 0, 0, 0, 0, 0, 0, 0, 0], -1)


def test_board1(board1):
    with pytest.raises(ValueError):
        board1.explore()
        board1.bestmove()


def test_board2(board2):
    assert board2.evaluate() == 1


def test_board3(board3):
    board3.explore()
    board3.bestmove()
    assert board3.move == 6


def test_board4(board4):
    board4.explore()
    board4.bestmove()
    assert board4.move == 8


def test_main(monkeypatch):
    answers = iter(["1", "1", "hello", "1", "2", "2", "1"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    assert game() == 1
