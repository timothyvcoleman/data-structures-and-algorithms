# You are given a chess board (of 8×8 dimension), and there are 8 queens placed
# randomly on the board. Each of the 8 queens is in different columns, and that
# means no two queens are attacking each other vertically. But some queens are
# attacking each other horizontally and/or diagonally. You have to move the queens
# so that no two queens are attacking each other from any direction. You are
# allowed to move the queens vertically, and thus, you can only change the row'
# positions of each queen and not the column. A move consists of moving a queen 
# from (R1, C) to (R2, C) where 1 ≤ R1, R2 ≤ 8 and R1 ̸= R2. You have to find the
# minimum number of moves required to complete the task.

# Each input consists of a line containing 8 integers. All these integers will be
# in the range [1, 8]. The i-th integer indicates the row position of a queen in
# the i-th column.


class Chessboard:
    def __init__(self, ints):
        self.elements = []
        self.original = list(ints)
        self.moves = 0
        self.root = 0
        self.pos_diag = []
        self.neg_diag = []
        self.rows = []
        self.counts = []

    def arrange(self):  # root, left ST, right ST (root first); O(n) time & space
        if self.root == 8:
            self.counts.append(self.moves)
            return

        i = 1
        while i <= 8:
            row = i
            pos_diag = row + self.root
            neg_diag = row - self.root

            if pos_diag in self.pos_diag or neg_diag in self.neg_diag or row in self.rows:
                pass
            else:
                self.elements.append(row)
                if row != self.original[self.root]:
                    self.moves += 1
                self.root += 1
                self.pos_diag.append(pos_diag)
                self.neg_diag.append(neg_diag)
                self.rows.append(row)

                self.arrange()

                self.root -= 1
                if row != self.original[self.root]:
                    self.moves -= 1
                self.elements.pop()
                self.pos_diag.pop()
                self.neg_diag.pop()
                self.rows.pop()

            i += 1

        if self.root == 0:
            return min(self.counts)

# random layouts
board1 = Chessboard([1, 2, 3, 4, 5, 6, 7, 8])
board2 = Chessboard([1, 6, 7, 8, 2, 3, 4, 5])
board6 = Chessboard([1, 1, 1, 1, 1, 1, 1, 1])

# sorted layouts
board3 = Chessboard([1, 5, 8, 6, 3, 7, 2, 4])
board4 = Chessboard([1, 6, 8, 3, 7, 4, 2, 5])
board5 = Chessboard([8, 4, 1, 3, 6, 2, 7, 5])


print(f"\n minimum of {board1.arrange()} moves required to sort {board1.original}")

print(f"\n minimum of {board2.arrange()} moves required to sort {board2.original}")

print(f"\n minimum of {board6.arrange()} moves required to sort {board6.original}")

print(f"\n minimum of {board3.arrange()} moves required to sort {board3.original}")

print(f"\n minimum of {board4.arrange()} moves required to sort {board4.original}")

print(f"\n minimum of {board5.arrange()} moves required to sort {board5.original}")