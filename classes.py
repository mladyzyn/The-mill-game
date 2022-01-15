from numpy import False_
from board_early_prints import three_men_board_print, six_men_board_print
from board_early_prints import nine_men_board_print, twelve_men_board_print
from board_data import three_man_board_data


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
        elif self._number_of_men == 9 or self._number_of_men == 12:
            self._board_template = [i for i in range(24)]
            self._board = ["o" for i in range(24)]

    def get_men(self):
        return self._number_of_men

    #function that shows board as a list instead of string
    def get_board_data(self):
        return self._board
    
    #function to check whether given player has mill on given position
    def is_mill(self, position, player):
        n1 = 0
        for possible_mill in self._triples:
            if n1 == 3:
                return True
            if position in possible_mill:
                for element in possible_mill:
                    if self.isplayer(element, player):
                        n1 += 1
                    else:
                        n1 = 0
        return False
    
    def can_move(self, player, position_from, position_to):
        if self._board[position_from] == player and self._board[position_to] == "o":
            return True
        else:
            return False

    def is_adjacent(self):
        pass

    def check_winner(self):
        pass

#method to chcek whether position is empty or occupied by a player
    def check_position(self, position):
        return self._board[position]

#method to check whether player is on given position    
    def is_player(self, position, player):
        if self._board[position] == player:
            return True
        else:
            return False

#method to print current board
    def print_board(self):
        if self._number_of_men == 3:
            three_men_board_print(self._board)
        elif self._number_of_men == 6:
            six_men_board_print(self._board)
        elif self._number_of_men == 9:
            nine_men_board_print(self._board)
        elif self._number_of_men == 12:
            twelve_men_board_print(self._board)

#method to print board template(numeration)
    def print_board_template(self):
        if self._number_of_men == 3:
            three_men_board_print(self._board_template)
        elif self._number_of_men == 6:
            six_men_board_print(self._board_template)
        elif self._number_of_men == 9:
            nine_men_board_print(self._board_template)
        elif self._number_of_men == 12:
            twelve_men_board_print(self._board_template)

if __name__ == "__main__":
    print("main")
