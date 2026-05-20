import tkinter as tk
from tkinter import messagebox, simpledialog, colorchooser
import time

from settings import *
from player import Player
from small_board import SmallBoard
from records import load_records, save_record, clear_records


class UltimateXO:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Ultimate Tic Tac Toe")

        self.root.geometry("1000x950")

        self.root.configure(bg=BG_COLOR)

        self.root.resizable(False, False)

        self.start_time = 0

        self.buttons = []

        self.show_main_menu()

    def show_main_menu(self):

        self.clear_window()

        self.menu_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        self.menu_frame.pack(expand=True)

        title = tk.Label(
            self.menu_frame,
            text="ULTIMATE TIC TAC TOE",
            font=("Segoe UI", 32, "bold"),
            bg=BG_COLOR,
            fg=BOARD_COLOR
        )

        title.pack(pady=30)

        records = load_records()

        record_text = "RECORDS\n\n"

        if len(records) == 0:

            record_text += "No records yet"

        else:

            sorted_records = sorted(
                records,
                key=lambda x: x["time"]
            )

            for record in sorted_records[:5]:

                record_text += (
                    f'{record["player"]} - '
                    f'{record["time"]} sec\n'
                )

        self.records_label = tk.Label(
            self.menu_frame,
            text=record_text,
            font=("Segoe UI", 14),
            bg=BG_COLOR,
            fg="white",
            justify="left"
        )

        self.records_label.pack(pady=20)

        start_button = tk.Button(
            self.menu_frame,
            text="START GAME",
            font=("Segoe UI", 18, "bold"),
            bg="#00b894",
            fg="white",
            width=20,
            relief="flat",
            bd=0,
            pady=10,
            command=self.start_game
        )

        start_button.pack(pady=10)

        settings_button = tk.Button(
            self.menu_frame,
            text="SETTINGS",
            font=("Segoe UI", 18, "bold"),
            bg="#0984e3",
            fg="white",
            width=20,
            relief="flat",
            bd=0,
            pady=10,
            command=self.open_settings
        )

        settings_button.pack(pady=10)

        clear_button = tk.Button(
            self.menu_frame,
            text="CLEAR RECORDS",
            font=("Segoe UI", 18, "bold"),
            bg="#e17055",
            fg="white",
            width=20,
            relief="flat",
            bd=0,
            pady=10,
            command=self.reset_records
        )

        clear_button.pack(pady=10)

        exit_button = tk.Button(
            self.menu_frame,
            text="EXIT",
            font=("Segoe UI", 18, "bold"),
            bg="#d63031",
            fg="white",
            width=20,
            relief="flat",
            bd=0,
            pady=10,
            command=self.root.destroy
        )

        exit_button.pack(pady=10)

    def start_game(self):

        self.clear_window()

        self.start_time = time.time()

        while True:

            player1_name = simpledialog.askstring(
                "Player X",
                "Enter Player X name:"
            )

            if player1_name and player1_name.strip() != "":
                break

            messagebox.showerror(
                "ERROR",
                "Player X name cannot be empty!"
            )

        while True:

            player2_name = simpledialog.askstring(
                "Player O",
                "Enter Player O name:"
            )

            if player2_name and player2_name.strip() != "":
                break

            messagebox.showerror(
                "ERROR",
                "Player O name cannot be empty!"
            )

        self.player_x = Player(player1_name, "X")

        self.player_o = Player(player2_name, "O")

        self.current_player = self.player_x

        self.allowed_board = None

        self.boards = [
            [SmallBoard() for _ in range(3)]
            for _ in range(3)
        ]

        self.buttons = []

        title = tk.Label(
            self.root,
            text="ULTIMATE TIC TAC TOE",
            font=("Segoe UI", 28, "bold"),
            bg=BG_COLOR,
            fg=BOARD_COLOR
        )

        title.pack(pady=10)

        self.turn_label = tk.Label(
            self.root,
            text=f"{self.player_x.name} Turn",
            font=("Segoe UI", 18, "bold"),
            bg=BG_COLOR,
            fg="white"
        )

        self.turn_label.pack(pady=10)

        self.main_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        self.main_frame.pack()

        self.create_board()

        self.highlight_allowed_board()

        button_frame = tk.Frame(
            self.root,
            bg=BG_COLOR
        )

        button_frame.pack(pady=20)

        restart_button = tk.Button(
            button_frame,
            text="RESTART",
            font=("Segoe UI", 16, "bold"),
            bg="#00b894",
            fg="white",
            relief="flat",
            bd=0,
            padx=20,
            pady=10,
            command=self.start_game
        )

        restart_button.grid(
            row=0,
            column=0,
            padx=10
        )

        menu_button = tk.Button(
            button_frame,
            text="MAIN MENU",
            font=("Segoe UI", 16, "bold"),
            bg="#6c5ce7",
            fg="white",
            relief="flat",
            bd=0,
            padx=20,
            pady=10,
            command=self.show_main_menu
        )

        menu_button.grid(
            row=0,
            column=1,
            padx=10
        )

    def create_board(self):

        for big_row in range(3):

            big_button_row = []

            for big_col in range(3):

                frame = tk.Frame(
                    self.main_frame,
                    bg=BOARD_COLOR,
                    bd=4,
                    relief="ridge"
                )

                frame.grid(
                    row=big_row,
                    column=big_col,
                    padx=4,
                    pady=4
                )

                small_buttons = []

                for row in range(3):

                    button_row = []

                    for col in range(3):

                        button = tk.Button(
                            frame,
                            text="",
                            width=3,
                            height=1,
                            font=("Segoe UI", 16, "bold"),
                            bg="#1f1f1f",
                            fg="white",
                            relief="flat",
                            bd=0,
                            command=lambda br=big_row, bc=big_col, r=row, c=col:
                            self.make_move(br, bc, r, c)
                        )

                        button.grid(
                            row=row,
                            column=col,
                            padx=1,
                            pady=1
                        )

                        button_row.append(button)

                    small_buttons.append(button_row)

                big_button_row.append(small_buttons)

            self.buttons.append(big_button_row)

    def make_move(self, big_row, big_col, row, col):

        if self.allowed_board is not None:

            if (big_row, big_col) != self.allowed_board:
                return

        board = self.boards[big_row][big_col]

        if board.winner is not None:
            return

        if board.place_symbol(row, col, self.current_player.symbol):

            color = X_COLOR

            if self.current_player.symbol == "O":
                color = O_COLOR

            self.buttons[big_row][big_col][row][col].config(
                text=self.current_player.symbol,
                fg=color
            )

            winner = board.check_winner()

            if winner:

                game_time = round(
                    time.time() - self.start_time,
                    2
                )

                save_record(
                    self.current_player.name,
                    game_time
                )

                messagebox.showinfo(
                    "GAME OVER",
                    f"{self.current_player.name} wins!\nTime: {game_time} sec"
                )

                self.show_main_menu()

                return

            next_board = self.boards[row][col]

            if next_board.is_full() or next_board.winner is not None:

                self.allowed_board = None

            else:

                self.allowed_board = (row, col)

            self.highlight_allowed_board()

            self.switch_player()

    def highlight_allowed_board(self):

        for br in range(3):
            for bc in range(3):
                for r in range(3):
                    for c in range(3):

                        self.buttons[br][bc][r][c].config(
                            bg="#1f1f1f"
                        )

        if self.allowed_board is not None:

            br, bc = self.allowed_board

            for r in range(3):
                for c in range(3):

                    self.buttons[br][bc][r][c].config(
                        bg="#264653"
                    )

    def switch_player(self):

        if self.current_player == self.player_x:

            self.current_player = self.player_o

        else:

            self.current_player = self.player_x

        turn_text = self.current_player.name + " Turn"

        if self.allowed_board is not None:

            turn_text += (
                f" | Play in board "
                f"{self.allowed_board}"
            )

        self.turn_label.config(
            text=turn_text
        )

    def open_settings(self):

        settings_window = tk.Toplevel(self.root)

        settings_window.title("Settings")

        settings_window.geometry("450x650")

        settings_window.configure(bg=BG_COLOR)

        settings_window.resizable(False, False)

        title = tk.Label(
            settings_window,
            text="SETTINGS",
            font=("Segoe UI", 28, "bold"),
            bg=BG_COLOR,
            fg=BOARD_COLOR
        )

        title.pack(pady=20)

        def change_x_color():

            global X_COLOR

            color = colorchooser.askcolor(title="Choose X Color")[1]

            if color:

                X_COLOR = color

                x_preview.config(fg=X_COLOR)

        def change_o_color():

            global O_COLOR

            color = colorchooser.askcolor(title="Choose O Color")[1]

            if color:

                O_COLOR = color

                o_preview.config(fg=O_COLOR)

        def change_board_color():

            global BOARD_COLOR

            color = colorchooser.askcolor(title="Choose Board Color")[1]

            if color:

                BOARD_COLOR = color

                board_preview.config(bg=BOARD_COLOR)

        x_preview = tk.Label(
            settings_window,
            text="X",
            font=("Segoe UI", 40, "bold"),
            bg=BG_COLOR,
            fg=X_COLOR
        )

        x_preview.pack(pady=5)

        x_button = tk.Button(
            settings_window,
            text="CHANGE X COLOR",
            font=("Segoe UI", 14, "bold"),
            bg="#00b894",
            fg="white",
            width=25,
            relief="flat",
            bd=0,
            pady=10,
            command=change_x_color
        )

        x_button.pack(pady=10)

        o_preview = tk.Label(
            settings_window,
            text="O",
            font=("Segoe UI", 40, "bold"),
            bg=BG_COLOR,
            fg=O_COLOR
        )

        o_preview.pack(pady=5)

        o_button = tk.Button(
            settings_window,
            text="CHANGE O COLOR",
            font=("Segoe UI", 14, "bold"),
            bg="#e84393",
            fg="white",
            width=25,
            relief="flat",
            bd=0,
            pady=10,
            command=change_o_color
        )

        o_button.pack(pady=10)

        board_title = tk.Label(
            settings_window,
            text="BOARD COLOR",
            font=("Segoe UI", 22, "bold"),
            bg=BG_COLOR,
            fg="white"
        )

        board_title.pack(pady=10)

        board_preview = tk.Frame(
            settings_window,
            bg=BOARD_COLOR,
            width=220,
            height=50
        )

        board_preview.pack(pady=10)

        board_button = tk.Button(
            settings_window,
            text="CHANGE BOARD COLOR",
            font=("Segoe UI", 14, "bold"),
            bg="#0984e3",
            fg="white",
            width=25,
            relief="flat",
            bd=0,
            pady=10,
            command=change_board_color
        )

        board_button.pack(pady=10)

        close_button = tk.Button(
            settings_window,
            text="CLOSE",
            font=("Segoe UI", 14, "bold"),
            bg="#d63031",
            fg="white",
            width=25,
            relief="flat",
            bd=0,
            pady=10,
            command=settings_window.destroy
        )

        close_button.pack(pady=25)

    def reset_records(self):

        clear_records()

        self.show_main_menu()

    def clear_window(self):

        for widget in self.root.winfo_children():

            widget.destroy()

    def run(self):

        self.root.mainloop()