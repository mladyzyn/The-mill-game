from classes import InvalidFieldError


def print_start_message(number_of_men, mode):
    if mode == 1:
        enemy = "player"
    if mode == 2:
        enemy = "random"
    if mode == 3:
        enemy = "ai"
    print(f'Player vs {enemy} on {number_of_men}-man board started')


def is_someone_stuck(game, player, opponent):
    if ((not game.is_any_move_possible(player)) and
       (not game.is_any_move_possible(opponent))):
        print('Draw')
        return True
    if not game.is_any_move_possible(player):
        print(f'Player {opponent} wins')
        return True
    if not game.is_any_move_possible(opponent):
        print(f'Player {player} wins')
        return True
    else:
        return False


def remove(game, player, opponent, mode):
    move_finished = False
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
