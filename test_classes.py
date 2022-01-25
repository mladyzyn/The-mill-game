from classes import Board, InvalidBoardError, InvalidPlayerError
import pytest


def test_board_init_get_men():
    board = Board(3)
    assert board.get_men() == 3
    board = Board(6)
    assert board.get_men() == 6
    board = Board(9)
    assert board.get_men() == 9
    board = Board(12)
    assert board.get_men() == 12
    with pytest.raises(InvalidBoardError):
        board = Board(34)


def test_board_init_get_board_data():
    board = Board(3)
    assert board.get_board_data() == board._board
    board = Board(6)
    assert board.get_board_data() == board._board
    board = Board(9)
    assert board.get_board_data() == board._board
    board = Board(12)
    assert board.get_board_data() == board._board
    with pytest.raises(InvalidBoardError):
        board = Board(34)


def test_check_position():
    board = Board(3)
    assert board.check_position(8) == "o"


def test_check_position_2():
    board = Board(6)
    board._board
    pass


def test_is_mill_empty():
    board = Board(3)
    with pytest.raises(InvalidPlayerError):
        board.is_mill(1, "o")
