class SmallBoard:

    def __init__(self):

        self.grid = [["" for _ in range(3)] for _ in range(3)]

        self.winner = None

    def place_symbol(self, row, col, symbol):

        if self.grid[row][col] == "":

            self.grid[row][col] = symbol

            return True

        return False

    def is_full(self):

        for row in self.grid:
            for cell in row:

                if cell == "":
                    return False

        return True

    def check_winner(self):

        for row in range(3):

            if (
                self.grid[row][0]
                == self.grid[row][1]
                == self.grid[row][2]
                != ""
            ):

                self.winner = self.grid[row][0]

                return self.winner

        for col in range(3):

            if (
                self.grid[0][col]
                == self.grid[1][col]
                == self.grid[2][col]
                != ""
            ):

                self.winner = self.grid[0][col]

                return self.winner

        if (
            self.grid[0][0]
            == self.grid[1][1]
            == self.grid[2][2]
            != ""
        ):

            self.winner = self.grid[0][0]

            return self.winner

        if (
            self.grid[0][2]
            == self.grid[1][1]
            == self.grid[2][0]
            != ""
        ):

            self.winner = self.grid[0][2]

            return self.winner

        return None