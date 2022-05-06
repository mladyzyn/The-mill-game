from classes import Board, InvalidBoardError, InvalidFieldError
from classes import InvalidPlayerError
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


def test_isplayer():
    board = Board(6)
    board.place_if_can(0, "1")
    board.place_if_can(1, "2")
    board.place_if_can(2, "1")
    board.place_if_can(3, "2")
    assert board.is_player(0, "1") is True
    assert board.is_player(0, "2") is False
    assert board.is_player(1, "1") is False
    assert board.is_player(1, "2") is True
    assert board.is_player(2, "1") is True
    assert board.is_player(2, "2") is False
    assert board.is_player(3, "1") is False
    assert board.is_player(3, "2") is True


def test_is_mill_empty():
    board = Board(3)
    with pytest.raises(InvalidPlayerError):
        board.is_mill(1, "o")


def test_can_place():
    board = Board(6)
    assert board.can_place(0) is True
    board._board[0] = "1"
    assert board.can_place(0) is False


def test_place_if_can():
    board = Board(6)
    board.place_if_can(0, "1")
    board.place_if_can(1, "2")
    board.place_if_can(2, "1")
    board.place_if_can(3, "2")
    assert board.check_position(0) == "1"
    assert board.check_position(1) == "2"
    assert board.check_position(2) == "1"
    assert board.check_position(3) == "2"
    with pytest.raises(InvalidFieldError):
        board.place_if_can(3, "1")


def test_is_mill_and_is_any_not_in():
    board = Board(6)
    board.place_if_can(0, "1")
    board.place_if_can(1, "1")
    board.place_if_can(2, "1")
    assert board.check_position(0) == "1"
    assert board.check_position(1) == "1"
    assert board.check_position(2) == "1"
    assert board.is_mill(0, "1") is True
    assert board.is_mill(1, "1") is True
    assert board.is_mill(2, "1") is True
    assert board.is_any_not_in_mill("1") is False
    board.place_if_can(3, "1")
    assert board.is_mill(3, "1") is False
    assert board.is_any_not_in_mill("1") is True


def test_remove():
    board = Board(6)
    board.place_if_can(0, "1")
    board.place_if_can(1, "1")
    board.place_if_can(2, "1")
    board.place_if_can(3, "2")
    board.remove(0, "1")
    assert board.check_position(0) == "o"
    board.place_if_can(0, "1")
    board.place_if_can(4, "1")
    with pytest.raises(InvalidFieldError):
        board.remove(0, "1")
    board.remove(4, "1")
    assert board.check_position(4) == "o"


def test_possible_moves_phase_1():
    board = Board(6)
    board.place_if_can(0, "1")
    board.place_if_can(1, "2")
    board.place_if_can(2, "1")
    board.place_if_can(3, "2")
    assert board.possible_moves_phase_one() == [4, 5, 6, 7, 8,
                                                9, 10, 11, 12,
                                                13, 14, 15]
    board.place_if_can(12, "2")
    assert board.possible_moves_phase_one() == [4, 5, 6, 7, 8,
                                                9, 10, 11,
                                                13, 14, 15]
