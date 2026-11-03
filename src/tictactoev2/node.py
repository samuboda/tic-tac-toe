class Node:
    def __init__(self, board, player):
        self.board = board  # the board in a list of 9 numbers
        self.player = player  # whose turn is is
        self.children = []
        self.parent = 0
        self.move = 0
        self.bestscore = 0
        self.modified = 0

    def evaluate(self):
        if (
            self.board[0] == -1
            and self.board[3] == -1
            and self.board[6] == -1
            or self.board[1] == -1
            and self.board[4] == -1
            and self.board[7] == -1
            or self.board[2] == -1
            and self.board[5] == -1
            and self.board[8] == -1
            or self.board[0] == -1
            and self.board[1] == -1
            and self.board[2] == -1
            or self.board[3] == -1
            and self.board[4] == -1
            and self.board[5] == -1
            or self.board[6] == -1
            and self.board[7] == -1
            and self.board[8] == -1
            or self.board[0] == -1
            and self.board[4] == -1
            and self.board[8] == -1
            or self.board[2] == -1
            and self.board[4] == -1
            and self.board[6] == -1
        ):
            return -1
        elif (
            self.board[0] == 1
            and self.board[3] == 1
            and self.board[6] == 1
            or self.board[1] == 1
            and self.board[4] == 1
            and self.board[7] == 1
            or self.board[2] == 1
            and self.board[5] == 1
            and self.board[8] == 1
            or self.board[0] == 1
            and self.board[1] == 1
            and self.board[2] == 1
            or self.board[3] == 1
            and self.board[4] == 1
            and self.board[5] == 1
            or self.board[6] == 1
            and self.board[7] == 1
            and self.board[8] == 1
            or self.board[0] == 1
            and self.board[4] == 1
            and self.board[8] == 1
            or self.board[2] == 1
            and self.board[4] == 1
            and self.board[6] == 1
        ):
            return 1
        else:
            return 0

    def __str__(self):
        visualstate = {0: " ", -1: "o", 1: "*"}
        return f"| {visualstate[self.board[0]]} | {visualstate[self.board[1]]} | {visualstate[self.board[2]]} |\n| {visualstate[self.board[3]]} | {visualstate[self.board[4]]} | {visualstate[self.board[5]]} |\n| {visualstate[self.board[6]]} | {visualstate[self.board[7]]} | {visualstate[self.board[8]]} |"

    visitednodes = []

    def explore(self):
        self.children = []
        if self.evaluate() != 0:
            return
        if 0 not in self.board:
            return
        for i in range(9):
            if self.board[i] != 0:
                continue
            newboard = self.board.copy()
            newboard[i] = self.player
            """ if newboard in self.visitednodes:
                continue """
            newnode = Node(newboard, (-1 * self.player))
            newnode.modified = i
            newnode.parent = self
            newnode.explore()
            self.children.append(newnode)
            self.visitednodes.append(newboard)

    def bestmove(self):
        if self.evaluate() != 0 or 0 not in self.board:
            self.move = None
            return
        childscores = []
        for child in self.children:
            if child.children == []:
                child.bestscore = child.evaluate()
                childscores.append(child.bestscore)
            else:
                child.bestscore = child.bestmove()
                childscores.append(child.bestscore)
        if len(childscores) > 0:
            if self.player == -1:
                for c in self.children:
                    if c.bestscore == min(childscores):
                        self.move = c.modified
                return min(childscores)
            else:
                for c in self.children:
                    if c.bestscore == max(childscores):
                        self.move = c.modified
                return max(childscores)


example = Node([0, 0, 0, 0, 0, 0, 0, 0, 0], 1)
example.explore()
example.bestmove()
print(example.move)
