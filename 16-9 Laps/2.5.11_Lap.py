line1 = input("Enter the first line of the Sudoku board: ")
line2 = input("Enter the second line of the Sudoku board: ")
line3 = input("Enter the third line of the Sudoku board: ")
line4 = input("Enter the fourth line of the Sudoku board: ")
line5 = input("Enter the fifth line of the Sudoku board: ")
line6 = input("Enter the sixth line of the Sudoku board: ")
line7 = input("Enter the seventh line of the Sudoku board: ")
line8 = input("Enter the eighth line of the Sudoku board: ")
line9 = input("Enter the ninth line of the Sudoku board: ")
board = [line1, line2, line3, line4, line5, line6, line7, line8, line9]

solved = False
for i in range(9):
    row = set()
    col = set()
    for j in range(9):
        if board[i][j] in row or board[j][i] in col:
            solved = True
            break
        row.add(board[i][j])
        col.add(board[j][i])
    if solved:
        print("The Sudoku board is solved")
        break
if not solved:
    print("The Sudoku board is not solved")
            