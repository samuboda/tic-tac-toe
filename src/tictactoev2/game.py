from tictactoev2.node import Node

board = Node([0, 0, 0, 0, 0, 0, 0, 0, 0], -1)


def game():
    while board.evaluate() == 0 and 0 in board.board:
        print(board)
        try:
            chosenColumn = int(input("\ncolumn -> "))
            chosenRow = int(input("row -> "))
        except:  # noqa: E722
            print("Provide a normal value.")
            round()

        if chosenColumn == 1 and chosenRow == 1 and board.board[0] == 0:
            board.board[0] = -1
        elif chosenColumn == 1 and chosenRow == 2 and board.board[3] == 0:
            board.board[3] = -1
        elif chosenColumn == 1 and chosenRow == 3 and board.board[6] == 0:
            board.board[6] = -1
        elif chosenColumn == 2 and chosenRow == 1 and board.board[1] == 0:
            board.board[1] = -1
        elif chosenColumn == 2 and chosenRow == 2 and board.board[4] == 0:
            board.board[4] = -1
        elif chosenColumn == 2 and chosenRow == 3 and board.board[7] == 0:
            board.board[7] = -1
        elif chosenColumn == 3 and chosenRow == 1 and board.board[2] == 0:
            board.board[2] = -1
        elif chosenColumn == 3 and chosenRow == 2 and board.board[5] == 0:
            board.board[5] = -1
        elif chosenColumn == 3 and chosenRow == 3 and board.board[8] == 0:
            board.board[8] = -1
        else:
            print("Provide a normal spot.")
            game()

        if board.evaluate() != 0:
            break
        if 0 not in board.board:
            break

        board.player = board.player * -1
        board.explore()
        board.bestmove()
        board.board[board.move] = 1
        board.player = board.player * -1

    if board.evaluate() == 1:
        print(board)
        print("I won!")
    if board.evaluate() == -1:
        print(board)
        print("You won!")
    if board.evaluate() == 0:
        print("It's a draw.")
