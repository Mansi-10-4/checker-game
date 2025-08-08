import tkinter as tk
from tkinter import messagebox

class CheckersGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Checkers")
        
        self.board = self.create_board()
        self.current_player = "Red"
        self.red_pieces = 12
        self.black_pieces = 12
        self.selected_piece = None
        
        self.buttons = {}
        self.create_widgets()
        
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
    
    def create_widgets(self):
        for row in range(8):
            for col in range(8):
                color = "light gray" if (row + col) % 2 == 0 else "dark gray"
                button = tk.Button(self.root, width=4, height=2, bg=color, command=lambda r=row, c=col: self.on_click(r, c))
                button.grid(row=row, column=col)
                self.buttons[(row, col)] = button
                
        self.turn_label = tk.Label(self.root, text=f"Current Player: {self.current_player}", font=("Helvetica", 16))
        self.turn_label.grid(row=8, column=0, columnspan=8)
    
    def on_click(self, row, col):
        if self.selected_piece:
            start_row, start_col = self.selected_piece
            if self.valid_move((start_row, start_col), (row, col)):
                self.move_piece((start_row, start_col), (row, col))
                self.check_game_status()
                self.selected_piece = None
                self.current_player = "Black" if self.current_player == "Red" else "Red"
                self.turn_label.config(text=f"Current Player: {self.current_player}")
            else:
                self.selected_piece = None
        elif self.board[row][col] == self.current_player[0].upper():
            self.selected_piece = (row, col)
    
    def move_piece(self, start, end):
        start_row, start_col = start
        end_row, end_col = end
        piece = self.board[start_row][start_col]
        self.board[start_row][start_col] = " "
        self.board[end_row][end_col] = piece
        
        # Update the button visuals
        color = "light gray" if (end_row + end_col) % 2 == 0 else "dark gray"
        self.buttons[(end_row, end_col)].config(bg=color, text=piece)
        self.buttons[(start_row, start_col)].config(bg=color, text="")
        
        if abs(start_row - end_row) == 2:  # Capture move
            mid_row, mid_col = (start_row + end_row) // 2, (start_col + end_col) // 2
            captured_piece = self.board[mid_row][mid_col]
            self.board[mid_row][mid_col] = " "
            if captured_piece == "R":
                self.red_pieces -= 1
            else:
                self.black_pieces -= 1
    
    def valid_move(self, start, end):
        start_row, start_col = start
        end_row, end_col = end
        piece = self.board[start_row][start_col]
        if piece == " ":
            return False
        if self.board[end_row][end_col] != " ":
            return False
        if abs(start_row - end_row) == 1 and abs(start_col - end_col) == 1:
            return True
        if abs(start_row - end_row) == 2 and abs(start_col - end_col) == 2:
            mid_row, mid_col = (start_row + end_row) // 2, (start_col + end_col) // 2
            if self.board[mid_row][mid_col] in ["R", "B"] and self.board[mid_row][mid_col] != piece:
                return True
        return False
    
    def check_game_status(self):
        if self.red_pieces == 0:
            messagebox.showinfo("Game Over", "Black wins!")
            self.root.quit()
        elif self.black_pieces == 0:
            messagebox.showinfo("Game Over", "Red wins!")
            self.root.quit()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = CheckersGUI()
    game.run()
