# Import libraries for clearing the screen
import os
import sys

# Create Connect Four welcome screen and clear it after user input
def welcome_screen():
    print('**********************************')
    print('**                              **')
    print('**                              **')
    print('**      Welcome to the game     **')
    print('**        of Connect Four!      **')
    print('**                              **')
    print('**                              **')
    print('**                              **')
    print('**********************************')
    print('Instructions: Drop your discs into the columns to connect four in a row. Good luck!')
welcome_screen()
# Wait for the player to be ready, then clear the welcome text

def clear_screen():
    try:
        if os.name == 'nt':
            os.system('cls')
        else:  
            os.system('clear')
    except Exception:
        try:
            sys.stdout.write('\033[2J\033[H')
            sys.stdout.flush()
        except Exception:
            print('\n' * 120)
input("Press Enter to continue...")   # wait for Enter
clear_screen()                         # clear after Enter

#Define the board dimensions and board
grid = {
    1: " ", 2: " ", 3: " ", 4: " ", 5: " ", 6: " ", 7: " ",
    8: " ", 9: " ", 10: " ", 11: " ", 12: " ", 13: " ", 14: " ",
    15: " ", 16: " ", 17: " ", 18: " ", 19: " ", 20: " ", 21: " ",
    22: " ", 23: " ", 24: " ", 25: " ", 26: " ", 27: " ", 28: " ",
    29: " ", 30: " ", 31: " ", 32: " ", 33: " ", 34: " ", 35: " ",
    36: " ", 37: " ", 38: " ", 39: " ", 40: " ", 41: " ", 42: " "
}
grid_legend = {
    1: " 1 ", 2: " 2 ", 3: " 3 ", 4: " 4 ", 5: " 5 ", 6: " 6 ", 7: " 7 ",
    8: " 8 ", 9: " 9 ", 10: "10", 11: "11", 12: "12", 13: "13", 14: "14",
    15: "15", 16: "16", 17: "17", 18: "18", 19: "19", 20: "20", 21: "21",
    22: "22", 23: "23", 24: "24", 25: "25", 26: "26", 27: "27", 28: "28",
    29: "29", 30: "30", 31: "31", 32: "32", 33: "33", 34: "34", 35: "35", 36: "36",
    37: "37", 38: "38", 39: "39", 40: "40", 41: "41", 42: "42"
}

# Create the game board/grid
def create_board():
    print('    1   2   3   4   5   6   7 ')
    print('  -------------------------------')
    print(f'    {grid[1]} | {grid[2]} | {grid[3]} | {grid[4]} | {grid[5]} | {grid[6]} | {grid[7]} ')
    print('  -------------------------------')
    print(f'    {grid[8]} | {grid[9]} | {grid[10]} | {grid[11]} | {grid[12]} | {grid[13]} | {grid[14]} ')
    print('  -------------------------------')
    print(f'    {grid[15]} | {grid[16]} | {grid[17]} | {grid[18]} | {grid[19]} | {grid[20]} | {grid[21]} ')
    print('  -------------------------------')
    print(f'    {grid[22]} | {grid[23]} | {grid[24]} | {grid[25]} | {grid[26]} | {grid[27]} | {grid[28]} ')
    print('  -------------------------------')
    print(f'    {grid[29]} | {grid[30]} | {grid [31]} | {grid[32]} | {grid[33]} | {grid[34]} | {grid[35]} ')
    print('  -------------------------------')
    print(f'    {grid[36]} | {grid[37]} | {grid[38]} | {grid[39]} | {grid[40]} | {grid[41]} | {grid[42]} ')
create_board()

# Check for winner function:
def player_o_if():
    player_two_move = input("Player 2 (O), where would you like to drop your disc? (Choose column 1-7): ")
    if grid[int(player_two_move) + 35] == " ":
        grid[int(player_two_move) + 35] = "O"
    else:
        if grid[int(player_two_move) + 28] == " ":
            grid[int(player_two_move) + 28] = "O"
        else:   
            if grid[int(player_two_move) + 21] == " ":
                grid[int(player_two_move) + 21] = "O"
            else:
                if grid[int(player_two_move) + 14] == " ":
                    grid[int(player_two_move) + 14] = "O"
                else:
                    if grid[int(player_two_move) + 7] == " ":
                        grid[int(player_two_move) + 7] = "O"
                    else:
                            if grid[int(player_two_move)] == " ":
                                grid[int(player_two_move)] = "O"
def player_x_if():
    player_one_move = input("Player 1 (X), where would you like to drop your disc? (Choose column 1-7): ")
    if grid[int(player_one_move) + 35] == " ":
        grid[int(player_one_move) + 35] = "X"
    else:
        if grid[int(player_one_move) + 28] == " ":
            grid[int(player_one_move) + 28] = "X"
        else:   
            if grid[int(player_one_move) + 21] == " ":
                grid[int(player_one_move) + 21] = "X"
            else: 
                if grid[int(player_one_move) + 14] == " ":
                    grid[int(player_one_move) + 14] = "X"
                else:
                    if grid[int(player_one_move) + 7] == " ":
                        grid[int(player_one_move) + 7] = "X"
                    else:
                        if grid[int(player_one_move)] == " ":
                            grid[int(player_one_move)] = "X"
def check_winner():
    if (grid[1] == grid[8] == grid[15] == grid[22] != " ") or \
    (grid[8] == grid[15] == grid[22] == grid[29] != " ") or \
    (grid[15] == grid[22] == grid[29] == grid[36] != " ") or \
    (grid[2] == grid[9] == grid[16] == grid[23] != " ") or \
    (grid[9] == grid[16] == grid[23] == grid[30] != " ") or \
    (grid[16] == grid[23] == grid[30] == grid[37] != " ") or \
    (grid[3] == grid[10] == grid[17] == grid[24] != " ") or \
    (grid[10] == grid[17] == grid[24] == grid[31] != " ") or \
    (grid[17] == grid[24] == grid[31] == grid[38] != " ") or \
    (grid[4] == grid[11] == grid[18] == grid[25] != " ") or \
    (grid[11] == grid[18] == grid[25] == grid[32] != " ") or \
    (grid[18] == grid[25] == grid[32] == grid[39] != " ") or \
    (grid[5] == grid[12] == grid[19] == grid[26] != " ") or \
    (grid[12] == grid[19] == grid[26] == grid[33] != " ") or \
    (grid[19] == grid[26] == grid[33] == grid[40] != " ") or \
    (grid[6] == grid[13] == grid[20] == grid[27] != " ") or \
    (grid[13] == grid[20] == grid[27] == grid[34] != " ") or \
    (grid[20] == grid[27] == grid[34] == grid[41] != " ") or \
    (grid[7] == grid[14] == grid[21] == grid[28] != " ") or \
    (grid[14] == grid[21] == grid[28] == grid[35] != " ") or \
    (grid[21] == grid[28] == grid[35] == grid[42] != " ") or \
    (grid[1] == grid[2] == grid[3] == grid[4] != " ") or \
    (grid[2] == grid[3] == grid[4] == grid[5] != " ") or \
    (grid[3] == grid[4] == grid[5] == grid[6] != " ") or \
    (grid[4] == grid[5] == grid[6] == grid[7] != " ") or \
    (grid[8] == grid[9] == grid[10] == grid[11] != " ") or \
    (grid[9] == grid[10] == grid[11] == grid[12] != " ") or \
    (grid[10] == grid[11] == grid[12] == grid[13] != " ") or \
    (grid[11] == grid[12] == grid[13] == grid[14] != " ") or \
    (grid[15] == grid[16] == grid[17] == grid[18] != " ") or \
    (grid[16] == grid[17] == grid[18] == grid[19] != " ") or \
    (grid[17] == grid[18] == grid[19] == grid[20] != " ") or \
    (grid[18] == grid[19] == grid[20] == grid[21] != " ") or \
    (grid[22] == grid[23] == grid[24] == grid[25] != " ") or \
    (grid[23] == grid[24] == grid[25] == grid[26] != " ") or \
    (grid[24] == grid[25] == grid[26] == grid[27] != " ") or \
    (grid[25] == grid[26] == grid[27] == grid[28] != " ") or \
    (grid[29] == grid[30] == grid[31] == grid[32] != " ") or \
    (grid[30] == grid[31] == grid[32] == grid[33] != " ") or \
    (grid[31] == grid[32] == grid[33] == grid[34] != " ") or \
    (grid[32] == grid[33] == grid[34] == grid[35] != " ") or \
    (grid[36] == grid[37] == grid[38] == grid[39] != " ") or \
    (grid[37] == grid[38] == grid[39] == grid[40] != " ") or \
    (grid[38] == grid[39] == grid[40] == grid[41] != " ") or \
    (grid[39] == grid[40] == grid[41] == grid[42] != " ") or \
    (grid[1] == grid[9] == grid[17] == grid[25] != " ") or \
    (grid[2] == grid[10] == grid[18] == grid[26] != " ") or \
    (grid[3] == grid[11] == grid[19] == grid[27] != " ") or \
    (grid[4] == grid[12] == grid[20] == grid[28] != " ") or \
    (grid[8] == grid[16] == grid[24] == grid[32] != " ") or \
    (grid[9] == grid[17] == grid[25] == grid[33] != " ") or \
    (grid[10] == grid[18] == grid[26] == grid[34] != " ") or \
    (grid[11] == grid[19] == grid[27] == grid[35] != " ") or \
    (grid[15] == grid[23] == grid[31] == grid[39] != " ") or \
    (grid[16] == grid[24] == grid[32] == grid[40] != " ") or \
    (grid[17] == grid[25] == grid[33] == grid[41] != " ") or \
    (grid[18] == grid[26] == grid[34] == grid[42] != " ") or \
    (grid[4] == grid[10] == grid[16] == grid[22] != " ") or \
    (grid[5] == grid[11] == grid[17] == grid[23] != " ") or \
    (grid[6] == grid[12] == grid[18] == grid[24] != " ") or \
    (grid[7] == grid[13] == grid[19] == grid[25] != " ") or \
    (grid[11] == grid[17] == grid[23] == grid[29] != " ") or \
    (grid[12] == grid[18] == grid[24] == grid[30] != " ") or \
    (grid[13] == grid[19] == grid[25] == grid[31] != " ") or \
    (grid[14] == grid[20] == grid[26] == grid[32] != " ") or \
    (grid[18] == grid[24] == grid[30] == grid[36] != " ") or \
    (grid[19] == grid[25] == grid[31] == grid[37] != " ") or \
    (grid[20] == grid[26] == grid[32] == grid[38] != " ") or \
    (grid[21] == grid[27] == grid[33] == grid[39] != " "):
        print('Congratulations! We have a winner!')
        return True
def if_check_winner():
    if check_winner():
        clear_screen()
        create_board()
        print("We have a winner!")
        exit()
    else :
        clear_screen()
        create_board()

# First move by Player 1 (X)
player_x_if()
clear_screen()
create_board()

# Second move by Player 2 (O)
player_o_if()               
clear_screen()
create_board()

# Third move by Player 1 (X)
player_x_if()
clear_screen()
create_board()

# Fourth move by Player 2 (O)
player_o_if()
clear_screen()
create_board()

# Fifth move by Player 1 (X)
player_x_if()
clear_screen()
create_board()

# Sixth move by Player 2 (O)
player_o_if()
clear_screen()
create_board()

# Seventh move by Player 1 (X)
player_x_if()
if_check_winner()

# Eighth move by Player 2 (O)
player_o_if()
if_check_winner()

# Ninth move by Player 1 (X)
player_x_if()
if_check_winner()

# Tenth move by Player 2 (O)
player_o_if()
if_check_winner()

# Eleventh move by Player 1 (X)
player_x_if()
if_check_winner()

# Twelfth move by Player 2 (O)
player_o_if()
if_check_winner()

# Thirteenth move by Player 1 (X)
player_x_if()
if_check_winner()

# Fourteenth move by Player 2 (O)
player_o_if()
if_check_winner()

# Fifteenth move by Player 1 (X)
player_x_if()
if_check_winner()

# Sixteenth move by Player 2 (O)
player_o_if()
if_check_winner()

# Seventeenth move by Player 1 (X)
player_x_if()
if_check_winner()

# Eighteenth move by Player 2 (O)
player_o_if()
if_check_winner()

# Nineteenth move by Player 1 (X)
player_x_if()
if_check_winner()

# Twentieth move by Player 2 (O)
player_o_if()
if_check_winner()

# Twenty-first move by Player 1 (X)
player_x_if()
if_check_winner()

# Twenty-second move by Player 2 (O)
player_o_if()
if_check_winner()

# Twenty-third move by Player 1 (X)
player_x_if()
if_check_winner()

# Twenty-fourth move by Player 2 (O)
player_o_if()
if_check_winner()

# Twenty-fifth move by Player 1 (X)
player_x_if()
if_check_winner()

# Twenty-sixth move by Player 2 (O)
player_o_if()
if_check_winner()

# Twenty-seventh move by Player 1 (X)
player_x_if()
if_check_winner()

# Twenty-eighth move by Player 2 (O)
player_o_if()
if_check_winner()

# Twenty-ninth move by Player 1 (X)
player_x_if()
if_check_winner()

# Thirtieth move by Player 2 (O)
player_o_if()
if_check_winner()

# Thirty-first move by Player 1 (X)
player_x_if()
if_check_winner()

# Thirty-second move by Player 2 (O)
player_o_if()
if_check_winner()

# Thirty-third move by Player 1 (X)
player_x_if()
if_check_winner()

# Thirty-fourth move by Player 2 (O)
player_o_if()
if_check_winner()

# Thirty-fifth move by Player 1 (X)
player_x_if()
if_check_winner()

# Thirty-sixth move by Player 2 (O)
player_o_if()
if_check_winner()

# Thirty-seventh move by Player 1 (X)
player_x_if()
if_check_winner()

# Thirty-eighth move by Player 2 (O)
player_o_if()
if_check_winner()

# Thirty-ninth move by Player 1 (X)
player_x_if()
if_check_winner()

# Fortieth move by Player 2 (O)
player_o_if()
if_check_winner()

# Forty-first move by Player 1 (X)
player_x_if()
if_check_winner()

# Forty-second move by Player 2 (O)
player_o_if()
if check_winner():
    clear_screen()
    create_board()
    print("We have a winner!")
    exit()
else :
    clear_screen()
    create_board()
    print("It's a tie! No one won because both of you suck! Like how do you not win at tic tac toe? Jeez. How are you this bad? Its not that hard. Ugh.")
    exit()