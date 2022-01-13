from classes import Board

if __name__ == "__main__":
    number_of_men = int(input("Pick number of men "))
    bord = Board(number_of_men)
    bord.print_board_template()