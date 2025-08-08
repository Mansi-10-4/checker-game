class Checkers:
    def __init__(self):
        self.board = self.create_board()
        self.current_player = "Red"
        self.red_pieces = 12
        self.black_pieces = 12

    def create_board(self):
        board = [[" " for _ in range(8)] for _ in range(8)]
        for row in range(3):
            for col in range(8):
                if (row + col) % 2 == 1:
                    board[row][col] = "B"
        for row in range(5, 8):
            for col in range(8):
                if (row + col) % 2 == 1:
                    board[row][col] = "R"
        return board

    def print_board(self):
        for row in self.board:
            print(" ".join(row))
        print()

    def move_piece(self, start, end):
        start_row, start_col = start
        end_row, end_col = end
        piece = self.board[start_row][start_col]
        self.board[start_row][start_col] = " "
        self.board[end_row][end_col] = piece

    def valid_move(self, start, end):
        start_row, start_col = start
        end_row, end_col = end
        if self.board[start_row][start_col] == " ":
            return False
        if self.board[end_row][end_col] != " ":
            return False
        if abs(start_row - end_row) == 1 and abs(start_col - end_col) == 1:
            return True
        return False

    def play_game(self):
        while self.red_pieces > 0 and self.black_pieces > 0:
            self.print_board()
            print(f"{self.current_player}'s turn")
            start = tuple(map(int, input("Enter start position (row col): ").split()))
            end = tuple(map(int, input("Enter end position (row col): ").split()))
            if self.valid_move(start, end):
                self.move_piece(start, end)
                if self.current_player == "Red":
                    self.current_player = "Black"
                else:
                    self.current_player = "Red"
            else:
                print("Invalid move! Try again.")

        if self.red_pieces == 0:
            print("Black wins!")
        else:
            print("Red wins!")

if __name__ == "__main__":
    game = Checkers()
    game.play_game()
