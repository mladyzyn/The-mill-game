
def nine_men_board_print(board):
    print(f'{board[0]}-----{board[1]}-----{board[2]}')
    print(r'|     |     |')
    print(f'| {board[3]}---{board[4]}---{board[5]} |')
    print(r'| |   |   | |')
    print(f'| | {board[6]}-{board[7]}-{board[8]} | |')
    print(r'| | |   | | |')
    print(f'{board[9]}-{board[10]}-{board[11]}'
          f'   {board[12]}-{board[13]}-{board[14]}')
    print(r'| | |   | | |')
    print(f'| | {board[15]}-{board[16]}-{board[17]} | |')
    print(r'| |   |   | |')
    print(f'| {board[18]}---{board[19]}---{board[20]} |')
    print(r'|     |     |')
    print(f'{board[21]}-----{board[22]}-----{board[23]}')


def twelve_men_board_print(board):
    print(f'{board[0]}-----{board[1]}-----{board[2]}')
    print(r'|\    |    /|')
    print(f'| {board[3]}---{board[4]}---{board[5]} |')
    print(r'| |\  |  /| |')
    print(f'| | {board[6]}-{board[7]}-{board[8]} | |')
    print(r'| | |   | | |')
    print(f'{board[9]}-{board[10]}-{board[11]}'
          f'   {board[12]}-{board[13]}-{board[14]}')
    print(r'| | |   | | |')
    print(f'| | {board[15]}-{board[16]}-{board[17]} | |')
    print(r'| |/  |  \| |')
    print(f'| {board[18]}---{board[19]}---{board[20]} |')
    print(r'|/    |    \|')
    print(f'{board[21]}-----{board[22]}-----{board[23]}')


def three_men_board_print(board):
    print(f'{board[0]}-{board[1]}-{board[2]}')
    print(r'|\|/|')
    print(f'{board[3]}-{board[4]}-{board[5]}')
    print(r'|/|\|')
    print(f'{board[6]}-{board[7]}-{board[8]}')


def six_men_board_print(board):
    print(f'{board[0]}---{board[1]}---{board[2]}')
    print(r'|   |   |')
    print(f'| {board[3]}-{board[4]}-{board[5]} |')
    print(r'| |   | |')
    print(f'{board[6]}-{board[7]}   {board[8]}-{board[9]}')
    print(r'| |   | |')
    print(f'| {board[10]}-{board[11]}-{board[12]} |')
    print(r'|   |   |')
    print(f'{board[13]}---{board[14]}---{board[15]}')


if __name__ == "__main__":
    twelve_men_board_print(board=["o" for i in range(243)])
