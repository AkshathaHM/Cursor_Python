import tkinter as tk
from tkinter import messagebox


class TicTacToeGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic Tac Toe")
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons: list[list[tk.Button]] = []

        self.status_label = tk.Label(
            self.root,
            text="Player X's turn",
            font=("Arial", 14),
            pady=10,
        )
        self.status_label.pack()

        self.board_frame = tk.Frame(self.root)
        self.board_frame.pack(padx=10, pady=10)

        self.create_board()

        self.reset_button = tk.Button(
            self.root,
            text="Reset Game",
            font=("Arial", 12),
            command=self.reset_game,
        )
        self.reset_button.pack(pady=(0, 10))

    def create_board(self) -> None:
        for r in range(3):
            row_buttons: list[tk.Button] = []
            for c in range(3):
                btn = tk.Button(
                    self.board_frame,
                    text="",
                    width=5,
                    height=2,
                    font=("Arial", 24),
                    command=lambda row=r, col=c: self.handle_click(row, col),
                )
                btn.grid(row=r, column=c, padx=5, pady=5)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

    def handle_click(self, row: int, col: int) -> None:
        if self.board[row][col] != "":
            return  # already filled

        self.board[row][col] = self.current_player
        self.buttons[row][col].config(text=self.current_player)

        winner = self.check_winner()
        if winner:
            self.status_label.config(text=f"Player {winner} wins!")
            messagebox.showinfo("Game Over", f"Player {winner} wins!")
            self.disable_board()
            return

        if self.is_board_full():
            self.status_label.config(text="It's a draw!")
            messagebox.showinfo("Game Over", "It's a draw!")
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self.status_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self) -> str | None:
        lines = []

        # Rows and columns
        lines.extend(self.board)
        lines.extend([[self.board[r][c] for r in range(3)] for c in range(3)])

        # Diagonals
        lines.append([self.board[i][i] for i in range(3)])
        lines.append([self.board[i][2 - i] for i in range(3)])

        for line in lines:
            if line[0] != "" and all(cell == line[0] for cell in line):
                return line[0]
        return None

    def is_board_full(self) -> bool:
        return all(cell != "" for row in self.board for cell in row)

    def disable_board(self) -> None:
        for row in self.buttons:
            for btn in row:
                btn.config(state="disabled")

    def reset_game(self) -> None:
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        for row in self.buttons:
            for btn in row:
                btn.config(text="", state="normal")
        self.status_label.config(text="Player X's turn")


def main() -> None:
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()


