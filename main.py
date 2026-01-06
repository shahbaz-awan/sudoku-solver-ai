from tkinter import *
from PIL import ImageTk, Image
import time
import random


MARGIN = 20  # Pixels around the board
SIDE = 50  # Width of every board cell.
WIDTH = HEIGHT = MARGIN * 2 + SIDE * 9  # Width and height of the whole board
Original_Puzzle_Selected = [[0, 0, 0, 0, 0, 0, 0, 0, 0] for _ in range(9)]
Game_Domain = {(i, j): [x for x in range(9)] for i in range(9) for j in range(9)}
Game_Puzzle = []


class SudokuUi(Frame):
    def __init__(self, parent):
        Frame.__init__(self, parent)
        self.temp = [[0, 0, 0, 0, 0, 0, 0, 0, 0] for _ in range(9)]
        self.parent = parent
        self.row, self.col = -1, -1
        self.__init_ui()

    def __init_ui(self):
        self.canvas = Canvas(self, width=WIDTH, height=HEIGHT)
        self.canvas.pack()
        self.__draw_grid()
        self.draw_puzzle()

    def __draw_grid(self):
        for i in range(10):
            color = "blue" if i % 3 == 0 else "gray"
            x0 = MARGIN + i * SIDE
            y0 = MARGIN
            x1 = MARGIN + i * SIDE
            y1 = HEIGHT - MARGIN
            self.canvas.create_line(x0, y0, x1, y1, fill=color)
            x0 = MARGIN
            y0 = MARGIN + i * SIDE
            x1 = WIDTH - MARGIN
            y1 = MARGIN + i * SIDE
            self.canvas.create_line(x0, y0, x1, y1, fill=color)

    def draw_puzzle(self):
        self.canvas.delete("numbers")
        self.clear_victory()
        self.temp.clear()
        self.temp = [[0, 0, 0, 0, 0, 0, 0, 0, 0] for _ in range(9)]
        for i in range(9):
            for j in range(9):
                answer = Game_Puzzle[i][j]  # Use global Game_Puzzle
                self.temp[i][j] = answer
                if answer != 0:
                    x = MARGIN + j * SIDE + SIDE / 2
                    y = MARGIN + i * SIDE + SIDE / 2
                    color = "black"
                    self.canvas.create_text(
                        x, y, text=answer, tags="numbers", fill=color, font=("Arial", 12)
                    )
        if check_win(Game_Puzzle):  # Use global Game_Puzzle
            self.__draw_victory()

    def draw_move(self, i, j, val):
        global Game_Puzzle
        if val != 0:
            if self.temp[i][j] != Game_Puzzle[i][j]:
                self.temp[i][j] = val
                x = MARGIN + j * SIDE + SIDE / 2
                y = MARGIN + i * SIDE + SIDE / 2
                color = "sea green"
                self.canvas.create_text(
                    x, y, text=val, tags="numbers", fill=color, font=("Arial", 14, "bold")
                )
                time.sleep(0.5)
                if check_win(self.temp):
                    self.__draw_victory()

    def __draw_victory(self):
        x0 = y0 = MARGIN + SIDE * 2
        x1 = y1 = MARGIN + SIDE * 7
        self.canvas.create_oval(
            x0, y0, x1, y1,
            tags="victory", fill="dark orange", outline="orange"
        )
        x = y = MARGIN + 4 * SIDE + SIDE / 2
        self.canvas.create_text(
            x, y,
            text="You win!", tags="victory",
            fill="white", font=("Arial", 32)
        )

    def clear_victory(self):
        self.canvas.delete("victory")


def initialize_board():
    global game_mode
    global game_puzzle
    global Original_Puzzle_Selected
    global Game_Puzzle
    Original_Puzzle_Selected.clear()
    if game_mode == 'Easy' and game_puzzle.get() == '1':
        Original_Puzzle_Selected = [
            [0, 7, 0, 3, 5, 0, 8, 0, 0],
            [0, 3, 8, 7, 1, 4, 0, 6, 9],
            [6, 4, 5, 0, 0, 0, 7, 1, 3],
            [5, 8, 0, 1, 0, 0, 4, 0, 0],
            [0, 0, 2, 0, 0, 9, 3, 0, 7],
            [3, 9, 0, 4, 7, 8, 2, 5, 1],
            [9, 5, 0, 2, 4, 1, 0, 0, 0],
            [0, 6, 0, 8, 9, 5, 1, 0, 2],
            [8, 2, 1, 6, 3, 7, 0, 0, 5]
        ]
    elif game_mode == 'Easy' and game_puzzle.get() == '2':
        Original_Puzzle_Selected = [
            [0, 7, 1, 0, 8, 0, 0, 3, 0],
            [3, 0, 9, 6, 5, 7, 0, 1, 0],
            [0, 0, 2, 0, 1, 9, 6, 8, 0],
            [0, 6, 0, 2, 3, 5, 8, 0, 1],
            [0, 2, 3, 0, 9, 0, 7, 5, 0],
            [1, 0, 8, 0, 0, 6, 3, 9, 2],
            [8, 1, 6, 0, 0, 3, 0, 2, 5],
            [7, 3, 5, 0, 0, 4, 9, 0, 0],
            [2, 9, 4, 5, 0, 8, 1, 7, 3]
        ]
    elif game_mode == 'Easy' and game_puzzle.get() == '3':
        Original_Puzzle_Selected = [
            [7, 6, 1, 9, 3, 4, 0, 0, 2],
            [5, 0, 0, 8, 2, 1, 0, 6, 0],
            [0, 0, 2, 6, 7, 0, 0, 1, 4],
            [0, 1, 0, 3, 0, 6, 0, 0, 0],
            [9, 3, 0, 0, 0, 7, 0, 8, 5],
            [0, 5, 7, 2, 8, 9, 0, 3, 0],
            [0, 2, 9, 5, 0, 8, 4, 0, 0],
            [0, 0, 5, 7, 9, 3, 0, 2, 6],
            [6, 7, 3, 4, 0, 2, 0, 9, 0]
        ]
    elif game_mode == 'Easy' and game_puzzle.get() == '4':
        Original_Puzzle_Selected = [
            [1, 0, 0, 0, 0, 0, 3, 5, 6],
            [9, 0, 0, 4, 3, 5, 1, 2, 0],
            [0, 0, 0, 1, 2, 0, 0, 0, 4],
            [8, 2, 7, 3, 6, 0, 0, 0, 1],
            [0, 0, 1, 0, 5, 0, 0, 6, 0],
            [0, 3, 6, 0, 1, 9, 8, 4, 0],
            [0, 5, 4, 2, 9, 3, 6, 0, 8],
            [0, 0, 9, 6, 8, 7, 4, 3, 0],
            [6, 8, 3, 5, 4, 0, 2, 7, 9]
        ]
    elif game_mode == 'Medium' and game_puzzle.get() == '1':
        Original_Puzzle_Selected = [
            [2, 7, 3, 0, 0, 0, 0, 8, 5],
            [0, 0, 1, 8, 0, 0, 0, 7, 0],
            [5, 0, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 8, 9, 0, 4, 0],
            [0, 0, 8, 0, 6, 5, 0, 3, 7],
            [4, 0, 7, 0, 0, 2, 8, 5, 0],
            [3, 5, 0, 1, 7, 0, 0, 2, 4],
            [0, 0, 0, 0, 0, 0, 7, 1, 0],
            [7, 0, 0, 9, 0, 3, 0, 6, 8]
        ]
    elif game_mode == 'Medium' and game_puzzle.get() == '2':
        Original_Puzzle_Selected = [
            [3, 5, 6, 0, 8, 0, 9, 0, 1],
            [2, 0, 0, 1, 0, 3, 7, 5, 6],
            [9, 1, 7, 0, 0, 0, 0, 0, 8],
            [4, 8, 0, 6, 0, 0, 3, 0, 0],
            [0, 0, 0, 8, 3, 0, 1, 0, 0],
            [0, 3, 0, 0, 0, 2, 6, 8, 5],
            [5, 6, 4, 0, 0, 9, 8, 1, 0],
            [0, 0, 0, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 4, 0, 0, 0, 0, 7]
        ]
    elif game_mode == 'Medium' and game_puzzle.get() == '3':
        Original_Puzzle_Selected = [
            [9, 6, 2, 0, 4, 0, 0, 7, 0],
            [7, 0, 0, 1, 0, 0, 0, 2, 0],
            [3, 5, 1, 8, 0, 2, 9, 6, 4],
            [0, 0, 3, 7, 8, 4, 0, 1, 0],
            [8, 1, 0, 0, 0, 6, 0, 0, 7],
            [0, 0, 7, 0, 0, 5, 0, 8, 2],
            [0, 0, 0, 9, 0, 0, 0, 4, 0],
            [4, 0, 0, 0, 0, 0, 0, 0, 5],
            [0, 7, 5, 0, 0, 0, 0, 0, 0]
        ]
    elif game_mode == 'Medium' and game_puzzle.get() == '4':
        Original_Puzzle_Selected = [
            [5, 0, 0, 0, 0, 0, 7, 8, 0],
            [0, 0, 0, 8, 0, 0, 0, 1, 0],
            [0, 0, 3, 7, 0, 1, 0, 9, 0],
            [0, 0, 0, 1, 0, 0, 6, 0, 8],
            [9, 8, 0, 3, 2, 6, 0, 0, 0],
            [0, 0, 3, 0, 0, 0, 0, 9, 0],
            [3, 0, 0, 0, 6, 4, 0, 5, 9],
            [0, 7, 9, 2, 5, 0, 3, 4, 0],
            [6, 0, 4, 9, 3, 0, 0, 2, 0]
        ]
    elif game_mode == 'Hard' and game_puzzle.get() == '1':
        Original_Puzzle_Selected = [
            [7, 0, 0, 0, 0, 5, 0, 0, 0],
            [0, 0, 0, 1, 0, 4, 6, 5, 0],
            [0, 0, 0, 0, 6, 0, 3, 0, 1],
            [3, 0, 6, 4, 0, 0, 0, 0, 0],
            [0, 0, 4, 8, 0, 0, 1, 0, 9],
            [9, 0, 0, 0, 7, 0, 4, 6, 0],
            [0, 0, 0, 0, 0, 3, 0, 0, 2],
            [5, 0, 0, 0, 0, 0, 9, 0, 0],
            [1, 0, 8, 0, 4, 0, 5, 0, 0]
        ]
    elif game_mode == 'Hard' and game_puzzle.get() == '2':
        Original_Puzzle_Selected = [
            [0, 0, 9, 0, 0, 0, 3, 0, 0],
            [0, 0, 1, 0, 0, 4, 9, 6, 0],
            [0, 6, 0, 0, 8, 0, 0, 0, 4],
            [8, 0, 6, 4, 5, 3, 0, 9, 0],
            [0, 0, 0, 0, 0, 0, 0, 8, 0],
            [5, 0, 0, 0, 6, 0, 0, 3, 0],
            [6, 0, 2, 0, 4, 0, 0, 0, 0],
            [0, 1, 3, 5, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 2, 0, 1, 0, 0]
        ]
    elif game_mode == 'Hard' and game_puzzle.get() == '3':
        Original_Puzzle_Selected = [
            [8, 0, 0, 0, 0, 0, 0, 0, 3],
            [0, 0, 3, 0, 0, 4, 7, 0, 0],
            [0, 0, 2, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 5, 8, 0, 9, 7, 0],
            [3, 0, 0, 0, 0, 0, 8, 5, 1],
            [0, 0, 5, 0, 0, 0, 0, 0, 4],
            [9, 0, 0, 0, 0, 7, 0, 0, 0],
            [0, 0, 0, 4, 0, 6, 2, 0, 0],
            [0, 0, 0, 8, 0, 0, 6, 4, 9]
        ]
    elif game_mode == 'Hard' and game_puzzle.get() == '4':
        Original_Puzzle_Selected = [
            [5, 7, 9, 0, 0, 2, 8, 0, 0],
            [2, 0, 0, 8, 0, 0, 7, 0, 9],
            [0, 0, 8, 0, 0, 0, 2, 6, 0],
            [0, 0, 7, 0, 0, 0, 0, 0, 6],
            [0, 5, 4, 0, 9, 6, 0, 0, 0],
            [0, 1, 0, 0, 7, 0, 0, 0, 0],
            [0, 6, 0, 7, 2, 0, 4, 0, 0],
            [0, 0, 3, 6, 0, 0, 0, 0, 7],
            [0, 2, 0, 4, 0, 0, 6, 0, 0]
        ]
    Game_Puzzle.clear()
    Game_Puzzle = Original_Puzzle_Selected.copy()
    for i in range(9):
        for j in range(9):
            if Game_Puzzle[i][j] != 0:
                normalize_domain(i, j, Game_Puzzle[i][j])


def check_win(puzzle):
    for row in range(9):
        if not set(puzzle[row]) == set(range(1, 10)):
            return False
    for column in range(9):
        if not set(puzzle[row][column] for row in range(9)) == set(range(1, 10)):
            return False
    for row in range(3):
        for column in range(3):
            if not set([
                puzzle[r][c]
                for r in range(row * 3, (row + 1) * 3)
                for c in range(column * 3, (column + 1) * 3)
            ]) == set(range(1, 10)):
                return False
    return True


def change_mode(new_mode):
    global game_mode
    game_mode = new_mode
    print(game_mode)


def reset_view():
    global Sudoku
    initialize_board()
    Sudoku.draw_puzzle()


def is_valid_move(i, j, val):
    global Game_Puzzle
    for row in range(9):
        if Game_Puzzle[row][j] == val:
            return False
    for col in range(9):
        if Game_Puzzle[i][col] == val:
            return False
    start_row, start_col = 3 * (i // 3), 3 * (j // 3)
    for row in range(start_row, start_row + 3):
        for col in range(start_col, start_col + 3):
            if Game_Puzzle[row][col] == val:
                return False
    return True


def normalize_domain(i, j, val):
    global Game_Domain
    Game_Domain[(i, j)].clear()
    Game_Domain[(i, j)] = [val]
    for row in range(9):
        if row != i:
            if val in Game_Domain[(row, j)]:
                Game_Domain[(row, j)].remove(val)
    for col in range(9):
        if col != j:
            if val in Game_Domain[(i, col)]:
                Game_Domain[(i, col)].remove(val)
    start_row, start_col = 3 * (i // 3), 3 * (j // 3)
    for row in range(start_row, start_row + 3):
        for col in range(start_col, start_col + 3):
            if row != i or col != j:
                if val in Game_Domain[(row, col)]:
                    Game_Domain[(row, col)].remove(val)


def has_valid_assignment(i, j, val):
    global Game_Puzzle
    for row in range(9):
        if row != i and Game_Puzzle[row][j] == val:
            return False
    for col in range(9):
        if col != j and Game_Puzzle[i][col] == val:
            return False
    start_row, start_col = 3 * (i // 3), 3 * (j // 3)
    for row in range(start_row, start_row + 3):
        for col in range(start_col, start_col + 3):
            if (row, col) != (i, j) and Game_Puzzle[row][col] == val:
                return False
    return True


def find_empty_cell():
    global Game_Puzzle
    for i in range(9):
        for j in range(9):
            if Game_Puzzle[i][j] == 0:
                return i, j
    return None  # Return None if no empty cell is found


def solve_using_ac3():
    global Sudoku, Game_Puzzle, root
    my_moves = []
    if backtrack_helper_ac3():
        for i in range(9):
            for j in range(9):
                my_moves.append((i, j))
        random.shuffle(my_moves)
        for move in my_moves:
            i, j = move
            Sudoku.draw_move(i, j, Game_Puzzle[i][j])
            root.update()
    else:
        print("Backtracking failed to solve the puzzle")


def backtrack_helper_ac3():
    global Game_Puzzle
    if check_win(Game_Puzzle):
        return True
    empty_cell = find_empty_cell()
    if not empty_cell:
        return True
    i, j = empty_cell
    for val in range(1, 10):
        if is_valid_move(i, j, val):
            Game_Puzzle[i][j] = val
            if backtrack_helper_ac3():
                return True
            Game_Puzzle[i][j] = 0
    return False


def solve_using_backtrack():
    global Game_Puzzle, root, Sudoku, Original_Puzzle_Selected
    my_moves = []
    if backtrack_helper(0, 0):
        for i in range(9):
            for j in range(9):
                my_moves.append((i, j))
        random.shuffle(my_moves)
        for move in my_moves:
            i, j = move
            Sudoku.draw_move(i, j, Game_Puzzle[i][j])
            root.update()
    else:
        print("Backtracking failed to solve the puzzle")


def backtrack_helper(row, col):
    global Game_Puzzle, Original_Puzzle_Selected
    if row == 9:
        return True
    if col == 9:
        return backtrack_helper(row + 1, 0)
    if Original_Puzzle_Selected[row][col] != 0:
        return backtrack_helper(row, col + 1)
    for val in range(1, 10):
        if has_valid_assignment(row, col, val):
            Game_Puzzle[row][col] = val
            if backtrack_helper(row, col + 1):
                return True
            Game_Puzzle[row][col] = 0
    return False


def select_algo():
    global game_algorithm
    if game_algorithm.get() == 'Arc Consistency 3':
        solve_using_ac3()
    elif game_algorithm.get() == 'Backtracking':
        solve_using_backtrack()
    else:
        print('Invalid Algorithm!')


game_mode = 'Easy'
root = Tk()
root.title('Sudoku')
game_algorithm = StringVar(value='Backtracking')
game_puzzle = StringVar(value='1')
initialize_board()

background_image = Image.open("back.jpg")
background_image = background_image.resize((WIDTH+300, HEIGHT+100))
background_photo = ImageTk.PhotoImage(background_image)
background_image2 = Image.open("back2.png")
background_image2 = background_image2.resize((200, HEIGHT))
background_photo2 = ImageTk.PhotoImage(background_image2)


Label(root, image=background_photo).place(x=0, y=0, relwidth=1, relheight=1)

menu = Menu(root)
root.config(menu=menu)
submenu = Menu(menu)
submenu.add_command(label='Easy', command=lambda: change_mode('Easy'))
submenu.add_command(label='Medium', command=lambda: change_mode('Medium'))
submenu.add_command(label='Hard', command=lambda: change_mode('Hard'))
menu.add_cascade(label='Difficulty Level', menu=submenu)


Sudoku = SudokuUi(root)
Sudoku.pack(side=LEFT, padx=20)


button_frame = Frame(root)
button_frame.pack(side=RIGHT, padx=50, pady=100)
Label(button_frame, image=background_photo2).place(x=0, y=0, relwidth=1, relheight=1)

Button(button_frame, text='Reset', command=reset_view, width=10, height=2).pack(side=TOP, pady=10, padx=10)
Button(button_frame, text='Solve', command=select_algo, width=10, height=2).pack(side=TOP, pady=10)

Label(button_frame, text='Choose Algorithm:', height=2).pack(side=TOP, anchor=W)
(Radiobutton(button_frame, text='Arc Consistency 3', variable=game_algorithm, value='Arc Consistency 3')
 .pack(side=TOP, anchor=W))
Radiobutton(button_frame, text='Backtracking', variable=game_algorithm, value='Backtracking').pack(side=TOP, anchor=W)

Label(button_frame, text='Choose Puzzle:', height=2).pack(side=TOP, anchor=W)
Radiobutton(button_frame, text='Puzzle 1', variable=game_puzzle, value='1').pack(side=TOP, anchor=W)
Radiobutton(button_frame, text='Puzzle 2', variable=game_puzzle, value='2').pack(side=TOP, anchor=W)
Radiobutton(button_frame, text='Puzzle 3', variable=game_puzzle, value='3').pack(side=TOP, anchor=W)
Radiobutton(button_frame, text='Puzzle 4', variable=game_puzzle, value='4').pack(side=TOP, anchor=W)

Label(button_frame, text=' ', height=1).pack(side=TOP, anchor=W)


root.mainloop()
