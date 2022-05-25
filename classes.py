from board_early_prints import three_men_board_print, six_men_board_print
from board_early_prints import nine_men_board_print, twelve_men_board_print
from board_data import nine_man_board_data, six_man_board_data
from board_data import three_man_board_data, twelve_man_board_data
from random import choice


class InvalidPlayerError(Exception):
    pass


class InvalidMoveError(Exception):
    pass


class InvalidBoardError(Exception):
    pass


class InvalidFieldError(Exception):
    pass


class Board:
    def __init__(self, number_of_men):
        self._number_of_men = number_of_men
        if self._number_of_men == 3:
            self._board_template = [i for i in range(9)]
            self._board = ["o" for i in range(9)]
            self._adjacent = three_man_board_data()[0]
            self._triples = three_man_board_data()[1]
        elif self._number_of_men == 6:
            self._board_template = [i for i in range(16)]
            self._board = ["o" for i in range(16)]
            self._adjacent = six_man_board_data()[0]
            self._triples = six_man_board_data()[1]
        elif self._number_of_men == 9:
            self._board_template = [i for i in range(24)]
            self._board = ["o" for i in range(24)]
            self._adjacent = nine_man_board_data()[0]
            self._triples = nine_man_board_data()[1]
        elif self._number_of_men == 12:
            self._board_template = [i for i in range(24)]
            self._board = ["o" for i in range(24)]
            self._adjacent = twelve_man_board_data()[0]
            self._triples = twelve_man_board_data()[1]
        else:
            raise InvalidBoardError

    def get_men(self):
        return self._number_of_men

    # function that shows board as a list instead of string
    def get_board_data(self):
        return self._board

    # function to check whether given player has mill on given position
    def is_mill(self, position, player):
        n1 = 0
        position = int(position)
        player = str(player)
        if player not in ["1", "2"]:
            raise InvalidPlayerError

        for possible_mill in self._triples:
            if n1 == 3:
                return True
            if position in possible_mill:
                for element in possible_mill:
                    if self.is_player(element, player):
                        n1 += 1
                    else:
                        n1 = 0
            else:
                pass
        return False

    # fucntion to check if certain player has any non-mill fields
    def is_any_not_in_mill(self, player):
        spots = [x for x in range(len(self._board))]
        for spot in spots:
            if self.check_position(spot) == player:
                if self.is_mill(spot, player) is False:
                    return True
        return False

    # function to check whether placing in phase 1 would be possible
    def can_place(self, position):
        if self._board[position] == "o":
            return True
        else:
            return False

    # function to place in phase 1 if possible
    def place_if_can(self, position, player):
        if self.can_place(position) is True:
            self._board[position] = player
        else:
            raise InvalidFieldError

    # function to remove after forming a mill
    # allows to remove fields from the mill
    # if its the only possible way
    # else doesnt allow it
    def remove(self, field, oponent):
        if self.check_position(field) == oponent:
            if not self.is_mill(field, oponent):
                self.empty_field(field)
            else:
                if not self.is_any_not_in_mill(oponent):
                    self.empty_field(field)
                else:
                    if self.is_mill(field, oponent):
                        raise InvalidFieldError
                    else:
                        self.empty_field(field)
        else:
            raise InvalidFieldError

    # function to move in phase 2 if possible
    def move(self, player, position_from, pos_to):
        if not self._board[position_from] == player:
            raise InvalidPlayerError
        if not self._board[pos_to] == "o":
            raise InvalidFieldError
        if self.can_flight(player):
            self.sudo_move(position_from, pos_to)
        else:
            if self.is_adjacent(position_from, pos_to):
                self.sudo_move(position_from, pos_to)
            else:
                raise InvalidMoveError

    # function to force move in phase 2
    def sudo_move(self, position_from, position_to):
        self._board[position_to] = self._board[position_from]
        self._board[position_from] = "o"

    # function to chceck whether
    # player has flight mode
    def can_flight(self, player):
        if self._board.count(player) == 3:
            return True
        else:
            return False

    # function to chceck whether phase 2 is in progress
    def is_p2_in_the_process(self):
        if self._board.count("1") >= 3 and self._board.count("2") >= 3:
            return True
        else:
            return False
    
    def check_winner(self):
        if self._board.count("1") < 3:
            return "2"
        elif self._board.count("2") < 3:
            return "1"
        else:
            pass

    # function to chceck whether 2 positions are adjacent
    def is_adjacent(self, position1, position2):
        if {position1, position2} in self._adjacent:
            return True
        else:
            return False

    # function to chcek whether position is empty or occupied by a player
    def check_position(self, position):
        "method that returns what is on given position"
        return self._board[position]

    # function to check whether given player is on given position
    def is_player(self, position, player):
        "method to check if given player is on given position"
        if self._board[position] == player:
            return True
        else:
            return False
    # function to show remaining possible moves for phase 1(placing)
    # or possible moves for removing

    def possible_moves_phase_one(self, field="o"):
        "method that returns list of possible moves in phase one"
        possible_moves = []
        for number in range(len(self._board)):
            if self._board[number] == field:
                possible_moves.append(number)
        return possible_moves

    def possible_moves_removal(self, player_to_remove):
        possible_moves = []
        for number in range(len(self._board)):
            if self._board[number] == player_to_remove:
                possible_moves.append(number)
        possible_non_mill_moves = []
        for number in possible_moves:
            if self.is_mill(number, player_to_remove) is False:
                possible_non_mill_moves.append(number)
        if len(possible_non_mill_moves) == 0:
            return possible_moves
        else:
            return possible_non_mill_moves

    def possible_moves_phase_two_no_flight(self, player):
        possible_moves_from = []
        for number in range(len(self._board)):
            if self._board[number] == player:
                possible_moves_from.append(number)
        possible_moves = []
        for number_from in possible_moves_from:
            number_from = int(number_from)
            for number_to in self.possible_moves_phase_one():
                number_to = int(number_to)
                if {number_from, number_to} in self._adjacent:
                    possible_moves.append((number_from, number_to))
        return possible_moves

    def possible_moves_phase_two_flight(self, player):
        possible_moves_from = []
        for number in range(len(self._board)):
            if self._board[number] == player:
                possible_moves_from.append(number)
        possible_moves = []
        for number_from in possible_moves_from:
            number_from = int(number_from)
            for number_to in self.possible_moves_phase_one():
                number_to+int(number_to)
                possible_moves.append((number_from, number_to))
        return possible_moves

    def possible_moves_phase_two(self, player):
        if self.can_flight(player):
            return self.possible_moves_phase_two_flight(player)
        else:
            return self.possible_moves_phase_two_no_flight(player)

    def is_any_move_possible(self, player):
        if len(self.possible_moves_phase_two(player)) > 0:
            return True
        else:
            return False

    def empty_field(self, position):
        self._board[position] = "o"

    def will_be_mill(self, position, player):
        if self.check_position(position) == "o":
            self._board[position] = player
            if self.is_mill(position, player):
                self._board[position] = "o"
                return True
            else:
                self._board[position] = "o"
                return False

    def ai_moves_phase_1(self, player):
        for place in self.possible_moves_phase_one():
            if self.will_be_mill(place, player):
                return place
        random_place = int(choice(self.possible_moves_phase_one()))
        return random_place

    def ai_moves_phase_2(self, player):
        # if can make a mill with moving then use that move
        for possible_move in self.possible_moves_phase_two(player):
            if self.will_be_mill(possible_move[1], player):
                return possible_move
        # if can get out of the mill (and by doing this prepare
        # for forming it again) then do it
        for possible_move in self.possible_moves_phase_two(player):
            if self.is_mill(possible_move[0], player):
                return possible_move
        # if none of the above then choose random move
        rand_move = choice(self.possible_moves_phase_two(player))
        return rand_move

# method to print current board
    def print_board(self):
        if self._number_of_men == 3:
            three_men_board_print(self._board)
        elif self._number_of_men == 6:
            six_men_board_print(self._board)
        elif self._number_of_men == 9:
            nine_men_board_print(self._board)
        elif self._number_of_men == 12:
            twelve_men_board_print(self._board)

    def print_board_template(self):
        """
        method to print board template(numeration)
        """
        if self._number_of_men == 3:
            three_men_board_print(self._board_template)
        elif self._number_of_men == 6:
            six_men_board_print(self._board_template)
        elif self._number_of_men == 9:
            nine_men_board_print(self._board_template)
        elif self._number_of_men == 12:
            twelve_men_board_print(self._board_template)

    def pick_position_phase_1(self, player, mode):
        if player == "1":
            position = int(input(f"Player {player} choose position: "))
        else:
            if mode == 1:
                position = int(input(f"Player {player} choose position: "))
            elif mode == 2:
                position = int(choice(self.possible_moves_phase_one("o")))
                print(f'Computer picked position {position}')
            elif mode == 3:
                position = self.ai_moves_phase_1(player)
                print(f'Computer picked position {position}')
        return position

    def pick_positions_phase_2(self, player, mode):
        if player == "1":
            position_from = int(input(
                f"Player {player} choose position to move from: "))
            position_to = int(input(
                f"Player {player} choose position to move to: "))
            positions = (position_from, position_to)
        else:
            if mode == 1:
                position_from = int(input(
                    f"Player {player} choose position to move from: "))
                position_to = int(input(
                    f"Player {player} choose position to move to: "))
                positions = (position_from, position_to)
            elif mode == 2:
                positions = choice(self.possible_moves_phase_two(player))
                print(
                    f'Random picked positions {positions[0]} to {positions[1]}'
                    )
            elif mode == 3:
                positions = self.ai_moves_phase_2(player)
                print(f'Ai picked positions {positions[0]} to {positions[1]}')
        return positions

    def pick_position(self, player, mode, phase):
        if phase == 1:
            return self.pick_position_phase_1(player, mode)
        if phase == 2:
            return self.pick_positions_phase_2(player, mode)

    def pick_position_remove(self, player, mode):
        if player == "1":
            position = int(input(
                f"Player {player} choose position to remove: "))
        else:
            if mode == 1:
                position = int(input(
                    f"Player {player} choose position to remove: "))
            elif (mode == 2) or (mode == 3):
                position = int(choice(self.possible_moves_removal("1")))
                print(f"Computer picked to remove : {position}")
        return position


if __name__ == "__main__":
    print("main")
