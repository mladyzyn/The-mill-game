from classes import Board, InvalidFieldError, InvalidMoveError
from classes import InvalidPlayerError
from random import choice
from help_functions import print_start_message, is_someone_stuck


def main_game():
    print("Welcome to the mill game")
    print("Choose gamemode")
    print('1.Player vs player\n2.Player vs Random\n3.Player vs AI')
    gamemode = int(input())
    number_of_men = int(input("Choose number of men(3,6,9,12): "))
    while number_of_men not in [3, 6, 9, 12]:
        number_of_men = int(input(
            "Choose valid number of men again(3,6,9,12): "))
    if gamemode == 1:
        player_vs_player(number_of_men)
    elif gamemode == 2:
        player_vs_random(number_of_men)
    elif gamemode == 3:
        player_vs_AI(number_of_men)
    else:
        print("Invalid number of man.")


def player_vs_player(number_of_men):
    print(f"Player vs Player on {number_of_men} men board started")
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
                position = int(input(f"Player {player} choose position: "))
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
                            position = int(input(
                                f"Player {player} choose position to remove: ")
                                                )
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
                position_from = int(input(
                    f"Player {player} choose position to move from: "))
                position_to = int(input(
                    f"Player {player} choose position to move to: "))
                game.move(player, position_from, position_to)
                game.print_board()
                if game.is_mill(position_to, player) is False:
                    move_finished = True
                    # REMOVE SEQUENCE USED EARLIER
                else:
                    while move_finished is False:
                        # Try to remove given position
                        try:
                            position = int(input(
                                f"Player {player} choose position to remove: ")
                                                )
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


def player_vs_random(number_of_men):
    print(f"Player vs Random on {number_of_men} men board started")
    game = Board(number_of_men)
    game.print_board()
    player = "1"
    opponent = "2"

    # Phase 1 of the game
    print("Phase one started")
    for i in range(number_of_men):
        # Player phase 1
        move_finished = False
        while move_finished is False:
            try:
                position = int(input(f"Player {player} choose position: "))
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
                            position = int(input(
                                f"Player {player} choose position to remove: ")
                                                )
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
        move_finished = False

        # Random phase 1 (no need for exceptions since it picks only possible)
        while move_finished is False:
            position = int(choice(game.possible_moves_phase_one("o")))
            game.place_if_can(position, player)
            game.print_board()
            # If mill wasnt formed finish move
            if game.is_mill(position, player) is False:
                move_finished = True
            # If mill was formed
            else:
                while move_finished is False:
                    position = int(choice(
                        game.possible_moves_phase_one("1")))
                    game.remove(position, opponent)
                    move_finished = True
                    game.print_board()
        player, opponent = opponent, player
    # Phase 2 start
    print("Phase two of the game - moving")
    # Check whether both players can move
    while game.is_p2_in_the_process():
        if is_someone_stuck(game, player, opponent):
            return
        # All players can move so let's move
        # Player 1 phase 2
        move_finished = False
        while move_finished is False:
            try:
                position_from = int(input(
                    f"Player {player} choose position to move from: "))
                position_to = int(input(
                    f"Player {player} choose position to move to: "))
                game.move(player, position_from, position_to)
                game.print_board()
                if game.is_mill(position_to, player) is False:
                    move_finished = True
                    # REMOVE SEQUENCE USED EARLIER
                else:
                    while move_finished is False:
                        # Try to remove given position
                        try:
                            position = int(input(
                                f"Player {player} choose position to remove: ")
                                                )
                            game.remove(position, opponent)
                            # If evverything went okay finish move and print
                            move_finished = True
                            game.print_board()
                        # If there is something wrong try again
                        except InvalidFieldError:
                            print("Choose valid field to remove")
            except InvalidPlayerError:
                print('Choose field that belongs to correct player')
            except InvalidFieldError:
                print('You can only move to an empty field try again')
            except InvalidMoveError:
                print('You can only move to adjacent fields unless flight')
        player, opponent = opponent, player

        # Random phase 2
        move_finished = False
        while move_finished is False:
            positions = choice(game.possible_moves_phase_two(player))
            position_from = positions[0]
            position_to = positions[1]
            game.move(player, position_from, position_to)
            print(f"Player {player} moved")
            game.print_board()
            if game.is_mill(position_to, player) is False:
                move_finished = True
                # REMOVE SEQUENCE USED EARLIER
            else:
                while move_finished is False:
                    # Try to remove given position
                    print(f"Player {player} removes")
                    position = int(choice
                                   (game.possible_moves_removal("1")))
                    game.remove(position, opponent)
                    # If evverything went okay finish move and print
                    move_finished = True
                    game.print_board()
                    # Mistakes cant happen since it looks at only possible
        player, opponent = opponent, player
    print(f'Player {opponent} won')
    return


def player_vs_AI(number_of_men):
    print(f"Player vs AI on {number_of_men} men board started")
    game = Board(number_of_men)
    game.print_board()
    player = "1"
    opponent = "2"

    # Phase 1 of the game
    print("Phase one started")
    for i in range(number_of_men):
        # Player phase 1
        move_finished = False
        while move_finished is False:
            try:
                position = int(input(f"Player {player} choose position: "))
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
                            position = int(input(
                                f"Player {player} choose position to remove: ")
                                                )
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
        move_finished = False

        # AI phase 1 (no need for exceptions since it picks only possible)
        while move_finished is False:
            position = game.ai_moves_phase_1(player)
            game.place_if_can(position, player)
            game.print_board()
            # If mill wasnt formed finish move
            if game.is_mill(position, player) is False:
                move_finished = True
            # If mill was formed
            else:
                while move_finished is False:
                    position = int(choice(
                        game.possible_moves_phase_one("1")))
                    game.remove(position, opponent)
                    move_finished = True
                    game.print_board()
        player, opponent = opponent, player
    # Phase 2 start
    print("Phase two of the game - moving")
    # Check whether both players can move
    while game.is_p2_in_the_process():
        if is_someone_stuck(game, player, opponent):
            return
        # All players can move so let's move
        # Player 1 phase 2
        move_finished = False
        while move_finished is False:
            try:
                position_from = int(input(
                    f"Player {player} choose position to move from: "))
                position_to = int(input(
                    f"Player {player} choose position to move to: "))
                game.move(player, position_from, position_to)
                game.print_board()
                if game.is_mill(position_to, player) is False:
                    move_finished = True
                    # REMOVE SEQUENCE USED EARLIER
                else:
                    while move_finished is False:
                        # Try to remove given position
                        try:
                            position = int(input(
                                f"Player {player} choose position to remove: ")
                                                )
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

        # Random phase 2
        move_finished = False
        while move_finished is False:
            positions = game.ai_moves_phase_2(player)
            position_from = positions[0]
            position_to = positions[1]
            game.move(player, position_from, position_to)
            print(f"Player {player} moved")
            game.print_board()
            if game.is_mill(position_to, player) is False:
                move_finished = True
                # REMOVE SEQUENCE USED EARLIER
            else:
                while move_finished is False:
                    # Try to remove given position
                    print(f"Player {player} removes")
                    position = int(choice
                                   (game.possible_moves_removal("1")))
                    game.remove(position, opponent)
                    # If evverything went okay finish move and print
                    move_finished = True
                    game.print_board()
                    # Mistakes cant happen since it looks at only possible
        player, opponent = opponent, player
    print(f'Player {opponent} won')
    return


if __name__ == "__main__":
    # main_game()
    game(6, 3)
