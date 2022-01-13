def three_man_board_data():
    triples = [
        {0,1,2},
        {0,4,8},
        {0,3,6},
        {2,4,6},
        {3,4,5},
        {6,7,9},
        {1,4,7},
        {2,5,8}
    ]

    doubles = [
        {0,1},
        {1,2},
        {3,4},
        {4,5},
        {6,7},
        {7,8},
        {0,3},
        {3,6},
        {1,4},
        {4,7},
        {2,5},
        {5,8},
        {0,4},
        {4,8},
        {2,4},
        {4,6}
    ]
    return doubles, triples

data = three_man_board_data()

for item in data[1]:
    if 4 in item:
        print(item)
