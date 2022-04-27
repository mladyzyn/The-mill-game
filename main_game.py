from random import choice
from classes import Board, InvalidFieldError


def main_game():
    print("Welcome to the mill game")
    print("Choose gamemode")
    print('1.Player vs player\n2.Player vs Random\n3.Player vs AI')
    gamemode = int(input())
    number_of_men = int(input("Choose number of men: "))
    while number_of_men not in [3, 6, 9, 12]:
        number_of_men = int(input("Choose number of men again: "))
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
                game.place(position, player)
                game.print_board()
                if game.is_mill(position, player) is False:
                    move_finished = True
                else:
                    while move_finished is False:
                        if game.is_any_not_in_mill(opponent) is True:
                            position = int(input('Type position to remove'))
                            if game.is_mill(position, opponent) is False:
                                game.empty_field(position)
                                game.print_board()
                                move_finished = True
                            else:
                                print("Invalid position")
                        else:
                            position = int(input('Type position to remove'))
                            if game.is_player(position, opponent):
                                game.empty_field(position)
                                game.print_board()
                                move_finished = True
                            else:
                                move_finished = False

            except InvalidFieldError:
                print("Choose an empty field")
                continue
            except IndexError:
                print("Choose valid field")
                continue
            except ValueError:
                print("Field has to be a number")
        if player == "1" and opponent == "2":
            player = "2"
            opponent = "1"
        else:
            player = "1"
            opponent = "2"

    # Phase 2 of the game
    print("Phase Two Started")
    while game._board.count("1") >= 3 and game._board.count("2") >= 3:
        move_finished = False
        while move_finished is False:
            try:
                if game._board.count(player) > 3:
                    print("No flight mode")
                    position_from = int(input(
                        f'Player {player} move from what position:'))
                    position_to = int(input(
                        f'Player {player} to what position: '))
                    if game.can_move(
                            player, position_from, position_to) is True:
                        game.move(position_from, position_to)
                        if game.is_mill(position_to, player) is False:
                            game.print_board()
                            move_finished = True
                        else:
                            while move_finished is False:
                                try:
                                    if game.is_any_not_in_mill(
                                            opponent) is True:
                                        position = int(input(
                                            'Type position to remove'))
                                        if game.is_mill(
                                                position, opponent) is False:
                                            game.empty_field(position)
                                            game.print_board()
                                            move_finished = True
                                        else:
                                            print("Invalid position")
                                    else:
                                        position = int(input(
                                            'Type position to remove'))
                                        if game.is_player(position, opponent):
                                            game.empty_field(position)
                                            game.print_board()
                                            move_finished = True
                                        else:
                                            print("Invalid field")
                                except InvalidFieldError:
                                    print("Choose an empty field")
                                    continue
                                except IndexError:
                                    print("Choose valid field")
                                    continue
                                except ValueError:
                                    print("Field has to be a number")
                    else:
                        print("Choose different positions")
                else:
                    print("Flight mode on for current player")
                    position_from = int(input(
                        f'Player {player} move from what position:'))
                    position_to = int(
                        input(f'Player {player} to what position: '))
                    if game.can_flight(player, position_from, position_to):
                        game.move(position_from, position_to)
                    if game.is_mill(position_to, player) is False:
                        game.print_board()
                        move_finished = True
                    else:
                        while move_finished is False:
                            if game.is_any_not_in_mill(opponent) is True:
                                position = int(input(
                                    'Type position to remove'))
                                if game.is_mill(position, opponent) is False:
                                    game.empty_field(position)
                                    game.print_board()
                                    move_finished = True
                                else:
                                    print("Invalid position")
                            else:
                                position = int(input(
                                    'Type position to remove'))
                                if game.is_player(position, opponent):
                                    game.empty_field(position)
                                    game.print_board()
                                    move_finished = True
                                else:
                                    print("Invalid field")
            except InvalidFieldError:
                print("Choose an empty field")
                continue
            except IndexError:
                print("Choose valid field")
                continue
            except ValueError:
                print("Field has to be a number")

        if player == "1" and opponent == "2":
            player = "2"
            opponent = "1"
        else:
            player = "1"
            opponent = "2"
    if game._board.count(opponent) == 2:
        print(f'Player {player} won')
    else:
        print(f'Player {opponent} won')


def player_vs_random(number_of_men):
    print(f"Player vs Player on {number_of_men} men board started")
    game = Board(number_of_men)
    game.print_board()
    player = "1"
    opponent = "2"

    for i in range(number_of_men):
        move_finished = False

        while move_finished is False:
            try:
                position = int(input(f"Player {player} choose position: "))
                game.place(position, player)
                game.print_board()
                if game.is_mill(position, player) is False:
                    move_finished = True
                else:
                    while move_finished is False:
                        if game.is_any_not_in_mill(opponent) is True:
                            position = int(input('Type position to remove'))
                            if game.is_mill(position, opponent) is False:
                                game.empty_field(position)
                                game.print_board()
                                move_finished = True
                            else:
                                print("Invalid position")
                        else:
                            position = int(input('Type position to remove'))
                            if game.is_player(position, opponent):
                                game.empty_field(position)
                                game.print_board()
                                move_finished = True
                            else:
                                move_finished = False
            except InvalidFieldError:
                print("Choose an empty field")
                continue
            except IndexError:
                print("Choose valid field")
                continue
            except ValueError:
                print("Field has to be a number")

        player = "2"
        opponent = "1"

        move_finished = False
        while move_finished is False:
            try:
                position = choice(range(number_of_men))
                game.place(position, player)
                game.print_board()
                if game.is_mill(position, player) is False:
                    move_finished = True
                else:
                    while move_finished is False:
                        if game.is_any_not_in_mill(opponent) is True:
                            position = choice(range(number_of_men))
                            if game.is_mill(position, opponent) is False:
                                game.empty_field(position)
                                game.print_board()
                                move_finished = True
                            else:
                                print("Invalid position")
                        else:
                            position = choice(range(number_of_men))
                            if game.is_player(position, opponent):
                                game.empty_field(position)
                                game.print_board()
                                move_finished = True
                            else:
                                move_finished = False
            except Exception:
                continue
        player = "1"
        opponent = "2"

    while game._board.count("1") >= 3 and game._board.count("2") >= 3:
        move_finished = False
        while move_finished is False:
            try:
                if game._board.count(player) > 3:
                    print("No flight mode")
                    position_from = int(input(
                        f'Player {player} move from what position:'))
                    position_to = int(input(
                        f'Player {player} to what position: '))
                    if game.can_move(
                            player, position_from, position_to) is True:
                        game.move(position_from, position_to)
                        if game.is_mill(position_to, player) is False:
                            game.print_board()
                            move_finished = True
                        else:
                            while move_finished is False:
                                try:
                                    if game.is_any_not_in_mill(
                                            opponent) is True:
                                        position = int(input(
                                            'Type position to remove'))
                                        if game.is_mill(
                                                position, opponent) is False:
                                            game.empty_field(position)
                                            game.print_board()
                                            move_finished = True
                                        else:
                                            print("Invalid position")
                                    else:
                                        position = int(input(
                                            'Type position to remove'))
                                        if game.is_player(position, opponent):
                                            game.empty_field(position)
                                            game.print_board()
                                            move_finished = True
                                        else:
                                            print("Invalid field")
                                except InvalidFieldError:
                                    print("Choose an empty field")
                                    continue
                                except IndexError:
                                    print("Choose valid field")
                                    continue
                                except ValueError:
                                    print("Field has to be a number")
                    else:
                        print("Choose different positions")
                else:
                    print("Flight mode on for current player")
                    position_from = int(input(
                        f'Player {player} move from what position:'))
                    position_to = int(
                        input(f'Player {player} to what position: '))
                    game.move(position_from, position_to)
                    if game.is_mill(position_to, player) is False:
                        game.print_board()
                        move_finished = True
                    else:
                        while move_finished is False:
                            if game.is_any_not_in_mill(opponent) is True:
                                position = int(input(
                                    'Type position to remove'))
                                if game.is_mill(position, opponent) is False:
                                    game.empty_field(position)
                                    game.print_board()
                                    move_finished = True
                                else:
                                    print("Invalid position")
                            else:
                                position = int(input(
                                    'Type position to remove'))
                                if game.is_player(position, opponent):
                                    game.empty_field(position)
                                    game.print_board()
                                    move_finished = True
                                else:
                                    print("Invalid field")
            except InvalidFieldError:
                print("Choose an empty field")
                continue
            except IndexError:
                print("Choose valid field")
                continue
            except ValueError:
                print("Field has to be a number")
        move_finished = False
        while move_finished is False:
            try:
                if game._board.count(player) > 3:
                    print("No flight mode")
                    position_from = int(input(
                        f'Player {player} move from what position:'))
                    position_to = int(input(
                        f'Player {player} to what position: '))
                    if game.can_move(
                            player, position_from, position_to) is True:
                        game.move(position_from, position_to)
                        if game.is_mill(position_to, player) is False:
                            game.print_board()
                            move_finished = True
                        else:
                            while move_finished is False:
                                try:
                                    if game.is_any_not_in_mill(
                                            opponent) is True:
                                        position = int(input(
                                            'Type position to remove'))
                                        if game.is_mill(
                                                position, opponent) is False:
                                            game.empty_field(position)
                                            game.print_board()
                                            move_finished = True
                                        else:
                                            print("Invalid position")
                                    else:
                                        position = int(input(
                                            'Type position to remove'))
                                        if game.is_player(position, opponent):
                                            game.empty_field(position)
                                            game.print_board()
                                            move_finished = True
                                        else:
                                            print("Invalid field")
                                except InvalidFieldError:
                                    print("Choose an empty field")
                                    continue
                                except IndexError:
                                    print("Choose valid field")
                                    continue
                                except ValueError:
                                    print("Field has to be a number")
                    else:
                        print("Choose different positions")
                else:
                    print("Flight mode on for current player")
                    position_from = int(input(
                        f'Player {player} move from what position:'))
                    position_to = int(
                        input(f'Player {player} to what position: '))
                    game.move(position_from, position_to)
                    if game.is_mill(position_to, player) is False:
                        game.print_board()
                        move_finished = True
                    else:
                        while move_finished is False:
                            if game.is_any_not_in_mill(opponent) is True:
                                position = int(input(
                                    'Type position to remove'))
                                if game.is_mill(position, opponent) is False:
                                    game.empty_field(position)
                                    game.print_board()
                                    move_finished = True
                                else:
                                    print("Invalid position")
                            else:
                                position = int(input(
                                    'Type position to remove'))
                                if game.is_player(position, opponent):
                                    game.empty_field(position)
                                    game.print_board()
                                    move_finished = True
                                else:
                                    print("Invalid field")
            except InvalidFieldError:
                print("Choose an empty field")
                continue
            except IndexError:
                print("Choose valid field")
                continue
            except ValueError:
                print("Field has to be a number")

        if player == "1" and opponent == "2":
            player = "2"
            opponent = "1"
        else:
            player = "1"
            opponent = "2"
    if game._board.count(player) == 2:
        print(f'Player {player} won')
    else:
        print(f'Player {opponent} won')

        if player == "1" and opponent == "2":
            player = "2"
            opponent = "1"
        else:
            player = "1"
            opponent = "2"
    if game._board.count(player) == 2:
        print(f'Player {player} won')
    else:
        print(f'Player {opponent} won')


def player_vs_AI(number_of_men):
    print("This gamemode is not devveloped yet")


if __name__ == "__main__":
    main_game()
