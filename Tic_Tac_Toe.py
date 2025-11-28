# Import libraries for clearing the screen
import os
import sys

#Define the board
grid = {
    1: " ", 2: " ", 3: " ", 4: " ",
    5: " ", 6: " ", 7: " ", 8: " ", 9: " "
}

# Optional: enable ANSI support on older Windows via colorama if available
try:
    import importlib
    _colorama = importlib.import_module('colorama')
    _colorama_init = getattr(_colorama, 'init', None)
    if _colorama_init:
        _colorama_init()
except Exception:
    _colorama_init = None

grid_legend = {
    1: "1", 2: "2", 3: "3", 4: "4",
    5: "5", 6: "6", 7: "7", 8: "8", 9: "9"
}

def clear_screen():
    """Clear the terminal screen in a cross-platform way.

    Uses the native shell command (`cls` on Windows, `clear` on POSIX).
    Falls back to ANSI escape sequences if the system call is unavailable.
    """
    try:
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')
    except Exception:
        # Fallback: ANSI sequence to clear screen and move cursor home
        try:
            sys.stdout.write('\033[2J\033[H')
            sys.stdout.flush()
        except Exception:
            pass

def print_grid():
    clear_screen()
    print(f'    {grid[1]}    |    {grid[2]}    |    {grid[3]}                |    {grid_legend[1]}    |    {grid_legend[2]}    |    {grid_legend[3]}    |')
    print('-----------------------------            -------------------------------')
    print(f'    {grid[4]}    |    {grid[5]}    |    {grid[6]}                |    {grid_legend[4]}    |    {grid_legend[5]}    |    {grid_legend[6]}    |')
    print('-----------------------------            -------------------------------')
    print(f'    {grid[7]}    |    {grid[8]}    |    {grid[9]}                |    {grid_legend[7]}    |    {grid_legend[8]}    |    {grid_legend[9]}    |')
print_grid()

#First move by X
x_location = input('Welcome to Tic Tac Toe! X goes first, whether you like it or not. Where do you want to place X?')
grid[int(x_location)] = "X"
print_grid()

#Second move by O
o_location = input('Where do you want to place O?')
grid[int(o_location)] = "O"
print_grid()

#Third move by X
x_location = input('Where do you want to place X?')
grid[int(x_location)] = "X"
print_grid()

#Fourth move by O
o_location = input('Where do you want to place O?')
grid[int(o_location)] = "O"
print_grid()

#Fifth move by X
x_location = input('Where do you want to place X?')
grid[int(x_location)] = "X"
print_grid()

if (grid[1] == grid[2] == grid[3] and grid[1] in ("X", "O")) or (grid[4] == grid[5] == grid[6] and grid[4] in ("X", "O")) or (grid[7] == grid[8] == grid[9] and grid[7] in ("X", "O")) or (grid[1] == grid[4] == grid[7] and grid[1] in ("X", "O")) or (grid[2] == grid[5] == grid[8] and grid[2] in ("X", "O")) or (grid[3] == grid[6] == grid[9] and grid[3] in ("X", "O")) or (grid[1] == grid[5] == grid[9] and grid[1] in ("X", "O")) or (grid[3] == grid[5] == grid[7] and grid[3] in ("X", "O")):
    print('We have a winner!')
else:
    #Sixth move by O
    o_location = input('Where do you want to place O?')
    grid[int(o_location)] = "O"
    print_grid()

if (grid[1] == grid[2] == grid[3] and grid[1] in ("X", "O")) or (grid[4] == grid[5] == grid[6] and grid[4] in ("X", "O")) or (grid[7] == grid[8] == grid[9] and grid[7] in ("X", "O")) or (grid[1] == grid[4] == grid[7] and grid[1] in ("X", "O")) or (grid[2] == grid[5] == grid[8] and grid[2] in ("X", "O")) or (grid[3] == grid[6] == grid[9] and grid[3] in ("X", "O")) or (grid[1] == grid[5] == grid[9] and grid[1] in ("X", "O")) or (grid[3] == grid[5] == grid[7] and grid[3] in ("X", "O")):
    print('We have a winner!')
else:
    #Seventh move by X
    x_location = input('Where do you want to place X?')
    grid[int(x_location)] = "X"
    print_grid()
    if (grid[1] == grid[2] == grid[3] and grid[1] in ("X", "O")) or (grid[4] == grid[5] == grid[6] and grid[4] in ("X", "O")) or (grid[7] == grid[8] == grid[9] and grid[7] in ("X", "O")) or (grid[1] == grid[4] == grid[7] and grid[1] in ("X", "O")) or (grid[2] == grid[5] == grid[8] and grid[2] in ("X", "O")) or (grid[3] == grid[6] == grid[9] and grid[3] in ("X", "O")) or (grid[1] == grid[5] == grid[9] and grid[1] in ("X", "O")) or (grid[3] == grid[5] == grid[7] and grid[3] in ("X", "O")):
        print('We have a winner!')
    else:
        #Eighth move by O
        o_location = input('Where do you want to place O?')
        grid[int(o_location)] = "O"
        print_grid()
        if (grid[1] == grid[2] == grid[3] and grid[1] in ("X", "O")) or (grid[4] == grid[5] == grid[6] and grid[4] in ("X", "O")) or (grid[7] == grid[8] == grid[9] and grid[7] in ("X", "O")) or (grid[1] == grid[4] == grid[7] and grid[1] in ("X", "O")) or (grid[2] == grid[5] == grid[8] and grid[2] in ("X", "O")) or (grid[3] == grid[6] == grid[9] and grid[3] in ("X", "O")) or (grid[1] == grid[5] == grid[9] and grid[1] in ("X", "O")) or (grid[3] == grid[5] == grid[7] and grid[3] in ("X", "O")):
            print('We have a winner!')
        else:
            #Ninth move by X
            x_location = input('Where do you want to place X?')
            grid[int(x_location)] = "X"
            print_grid()
            if (grid[1] == grid[2] == grid[3] and grid[1] in ("X", "O")) or (grid[4] == grid[5] == grid[6] and grid[4] in ("X", "O")) or (grid[7] == grid[8] == grid[9] and grid[7] in ("X", "O")) or (grid[1] == grid[4] == grid[7] and grid[1] in ("X", "O")) or (grid[2] == grid[5] == grid[8] and grid[2] in ("X", "O")) or (grid[3] == grid[6] == grid[9] and grid[3] in ("X", "O")) or (grid[1] == grid[5] == grid[9] and grid[1] in ("X", "O")) or (grid[3] == grid[5] == grid[7] and grid[3] in ("X", "O")):
                print('We have a winner!')
            else:
                print("It's a tie! No one won because both of you suck! Like how do you not win at tic tac toe? Jeez. How are you this bad? Its not that hard. Ugh.")