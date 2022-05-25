from classes import Board, InvalidFieldError, InvalidMoveError
from classes import InvalidPlayerError
from random import choice
from help_functions import print_start_message, is_someone_stuck
from help_functions import remove


def main_game():
    print("Welcome to the mill game")
    print("Choose gamemode")
    print('1.Player vs player\n2.Player vs Random\n3.Player vs AI')
    gamemode = int(input())
    while gamemode not in [1, 2, 3]:
        gamemode = int(input(
            "Choose valid gamemode(1, 2, 3): "))
    number_of_men = int(input("Choose number of men(3,6,9,12): "))
    while number_of_men not in [3, 6, 9, 12]:
        number_of_men = int(input(
            "Choose valid number of men again(3,6,9,12): "))
    game(number_of_men, gamemode)
    

def game(number_of_men, mode):
    print_start_message(number_of_men, mode)
    game = Board(number_of_men)
    game.print_board()
    player = "1"
    opponent = "2"

    # Phase 1 of the game
    print("Phase one started")
    for i in range(2*number_of_men):
        move_finished = False
        while move_finished is False:
            try:
                position = game.pick_position(player, mode, phase=1)
                game.place_if_can(position, player)
                game.print_board()
                # If mill wasnt formed finish move
                if game.is_mill(position, player) is False:
                    move_finished = True
                # If mill was formed
                else:
                    while move_finished is False:
                        # Try to remove given position
                        try:
                            position = game.pick_position_remove(player, mode)
                            game.remove(position, opponent)
                            # If evverything went okay finish move and print
                            move_finished = True
                            game.print_board()
                        # If there is something wrong try again
                        except InvalidFieldError:
                            print("Choose valid field to remove")

            except InvalidFieldError:
                print("Choose an empty field")
                continue
            except IndexError:
                print("Choose valid field")
                continue
            except ValueError:
                print("Field has to be a number")
        # Swap current player
        player, opponent = opponent, player

    # Phase two of the game (moving)
    print("Phase two of the game - moving")

    # Check whether both players can move
    while game.is_p2_in_the_process():
        if is_someone_stuck(game, player, opponent):
            return
        # All players can move so let's move
        move_finished = False
        while move_finished is False:
            try:
                position_from, position_to = (
                    game.pick_position(player, mode, phase=2))
                game.move(player, position_from, position_to)
                game.print_board()
                if game.is_mill(position_to, player) is False:
                    move_finished = True
                    # REMOVE SEQUENCE USED EARLIER
                else:
                    while move_finished is False:
                        # Try to remove given position
                        try:
                            position = game.pick_position_remove(player, mode)
                            game.remove(position, opponent)
                            # If evverything went okay finish move and print
                            move_finished = True
                            game.print_board()
                        # If there is something wrong try again
                        except InvalidFieldError:
                            print("Choose valid field to remove")
            except InvalidPlayerError:
                print(f'Choose field that belongs to player {player}')
            except InvalidFieldError:
                print('You can only move to an empty field try again')
            except InvalidMoveError:
                print('You can only move to adjacent fields unless flight')
        player, opponent = opponent, player
    print(f'Player {opponent} won')
    return

if __name__ == "__main__":
    main_game()
    game(6, 3)
