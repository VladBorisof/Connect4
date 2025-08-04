from argparse import ArgumentParser
from dataclasses import dataclass

from connect4 import Connect4Game


@dataclass
class Player:
    name: str
    piece: str


def main(num_rows: int = 6, num_cols: int = 7):
    game = Connect4Game(num_rows, num_cols)
    game_over = False
    turn = 0

    player1 = input("Choose your first player(Format:name,piece): ")
    player2 = input("Choose your second player(Format:name,piece): ")

    print(game.board)

    while not game_over:
        # Ask for Player 1 or Player 2 input
        if turn % 2 == 0:
            name, piece = player1.split(",")
            player = Player(name, piece)
        else:
            name, piece = player2.split(",")
            player = Player(name, piece)

        # Ask for a column input
        col = input(f"{player.name}, choose a column (1-7): ")
        if col == "":
            print("Invalid column. Try again.")
            continue
        else:
            col = int(col) - 1

        if col < 0 or col > num_cols:
            print("Invalid column. Try again.")
            continue

        if game.is_valid_location(col):
            row = game.get_next_open_row(col)
            game.drop_piece(row, col, player.piece)
            game.print_board()

            if game.winning_move(player.piece):
                print(f"{player.name} wins!")
                game_over = True
        else:
            print("Column is full. Try again.")

        turn += 1


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument(
        "--num_rows",
        type=int,
        default=6,
        help="Number of rows in the game"
    )
    parser.add_argument(
        "--num_cols",
        type=int,
        default=7,
        help="Number of columns in the game"
    )
    args = parser.parse_args()
    main(
        num_rows=args.num_rows,
        num_cols=args.num_cols,
    )
