import pytest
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


def test_board1(board1):
    with pytest.raises(ValueError):
        board1.explore()
        board1.bestmove()


def test_board2(board2):
    assert board2.evaluate() == 1


def test_board3(board3):
    board3.explore()
    assert board3.bestmove() == 6
