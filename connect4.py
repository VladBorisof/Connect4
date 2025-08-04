import numpy as np

EMPTY = ""


class Connect4Game:
    """
    This class encapsulates the logic for the Connect 4 game, managing the game state,
    player turns, move validation, win checking, and board updates.
    It provides methods for both players to interact with the game and
    controls the flow from start to finish.
    """

    def __init__(self, num_rows, num_columns):
        self.num_rows = num_rows
        self.num_columns = num_columns
        self.board = np.zeros((self.num_rows, self.num_columns), str)

    def drop_piece(self, row, col, piece):
        self.board[row][col] = piece

    def is_valid_location(self, col):
        return self.board[self.num_rows - 1][col] == EMPTY

    def get_next_open_row(self, col):
        for row in range(self.num_rows):
            if self.board[row][col] == EMPTY:
                return row

    def winning_move(self, piece):
        # Check horizontal locations
        for c in range(self.num_columns - 3):
            for r in range(self.num_rows):
                if (self.board[r][c] == piece and
                        self.board[r][c + 1] == piece and
                        self.board[r][c + 2] == piece and
                        self.board[r][c + 3] == piece):
                    return True

        # Check vertical locations
        for c in range(self.num_columns):
            for r in range(self.num_rows - 3):
                if (self.board[r][c] == piece and
                        self.board[r + 1][c] == piece and
                        self.board[r + 2][c] == piece and
                        self.board[r + 3][c] == piece):
                    return True

        # Check positively sloped diagonals
        for c in range(self.num_columns - 3):
            for r in range(self.num_rows - 3):
                if (self.board[r][c] == piece and
                        self.board[r + 1][c + 1] == piece and
                        self.board[r + 2][c + 2] == piece and
                        self.board[r + 3][c + 3] == piece):
                    return True

    def print_board(self):
        print(np.flip(self.board, 0))
