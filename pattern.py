for row in range(3):
    for col in range(3):
        print("* ", end = "")
    print()

for row in range(3):
    for col in range(3):
        if (row == 1 and col == 1):
            print(" ", end = " ")
        else: 
            print("*", end = " ")
    print()

coordinates = [(0,0), (2,0), (1, 1), (0, 2), (2,2)]
for row in range(3):
    for col in range(3):
        if (row, col) in coordinates:
            print("*", end = " ")
        else: 
            print(" ", end = " ")
    print()
