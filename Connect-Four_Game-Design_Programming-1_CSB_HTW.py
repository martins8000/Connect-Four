# =========================
#Cyber Security and Business - HTW Berlin
#B1 - Programming (Winter 2026/27)
#GAME DESIGN PROJECT
#Student: Martins Braganca, Andre (s0606952)
#Game: CONNECT FOUR

# =========================

# Global variables

table = [] #Empty main table, will be filled in the main_menu()
filler = '○' #What is in the empty cells
coin_1 = "\033[91m●\033[0m" #RED coin
coin_2 = "\033[94m●\033[0m" #BLUE coin 
coins = [coin_1, coin_2]
win_coin = "\033[5;92m●\033[0m" #"\033[92m●\033[0m" #GREEN blinking coin
player_names = ['Red', 'Blue'] #Pre-filled names, can be changed by players
divider = "========================="
divider2 = r"¸.·´¯`·.¸.·´¯`·.¸.·´¯`·.¸.·´¯`·.¸.·´¯`·.¸"
title_art = r"""
 _  _  _  _  _  _  _  _  _  _  _  _  _  _ 
(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)
(_)                                    (_)
(_)                                    (_)
(_)    _____                      __   (_)
(_)   / ______  ___  ___ ___ ____/ /_  (_)
(_)  / /__/ _ \/ _ \/ _ / -_/ __/ __/  (_)
(_)  \___/\___/_//_/_//_\__/\__/\__/   (_)
(_)    / _____ __ ______               (_)
(_)   / _// _ / // / __/               (_)
(_)  /_/  \___\_,_/_/                  (_)
(_)                                    (_)
(_) _  _  _  _  _  _  _  _  _  _  _  _ (_)
(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)(_)

Cyber Security and Business - HTW Berlin
B1 - Programming (Winter 2026/27)
GAME DESIGN PROJECT
Martins Braganca, Andre (s0606952)
Game: CONNECT FOUR
"""

# =========================

# Functions

def display_board(table):
    #Function to display the board
    #print (f"{' '.join(table[5])}\n{' '.join(table[4])}\n{' '.join(table[3])}\n{' '.join(table[2])}\n{' '.join(table[1])}\n{' '.join(table[0])}\n1 2 3 4 5 6 7")
    print("  1  2  3  4  5  6  7")
    print(f"│ {'  '.join(table[5])} │")
    print(f"│ {'  '.join(table[4])} │")
    print(f"│ {'  '.join(table[3])} │")
    print(f"│ {'  '.join(table[2])} │")
    print(f"│ {'  '.join(table[1])} │")
    print(f"│ {'  '.join(table[0])} │")
    print("╚═════════════════════╝")
 

def update_table(table, col_index, new_value):
    #Function to alter items in the list
    for i in range(6):
        if table[i][col_index] == filler:
            table[i][col_index] = new_value
            break
        else:
            continue

def get_input():
    #Get chosen column from the player
    col_choice = input("Choose a column (1-7) or 'M' for Menu: ")
    return col_choice


def validate_input(col_choice):
    #Validate input from the player

    if col_choice.lower() == 'm': #Return to main menu. Until here, a string is accepted.
        return True
    try:
        col_choice = int(col_choice) - 1 #Convert to int and 0-indexed, only locally. String not accepted anymore.
    except ValueError: #If player types a non-integer value, return False
        print("\n>>> ATTENTION: INVALID INPUT! Please choose a column between 1 and 7, or press 'M' to return to the Main Menu.\n")
        return False
    if col_choice not in [0, 1, 2, 3, 4, 5, 6]: #If player types a number outside the range of 1-7, return False
        print("\n>>> ATTENTION: INVALID INPUT! Please choose a column between 1 and 7, or press 'M' to return to the Main Menu.\n")
        return False
    elif table[5][col_choice] != filler: #If the column is full, return False
        print("\n>>> ATTENTION: COLUMN IS FULL! Please choose another column.\n")
        return False
    return True #If no problems, return True

def check_win(table, current_player):
    #Function to check if someone won
    #Check rows
    for row in table:
        for i in range(4):
            if row[i] == row[i+1] == row[i+2] == row[i+3] == coins[current_player] != filler:
                row[i] = row[i+1] = row[i+2] = row[i+3] = win_coin
                return True
    #Check columns
    for col in range(7):
        for i in range(3):
            if table[i][col] == table[i+1][col] == table[i+2][col] == table[i+3][col] == coins[current_player] != filler:
                table[i][col] = table[i+1][col] = table[i+2][col] = table[i+3][col] = win_coin
                return True
    #Check diagonals
    for i in range(3):
        for j in range(4):
            if table[i][j] == table[i+1][j+1] == table[i+2][j+2] == table[i+3][j+3] == coins[current_player] != filler:
                table[i][j] = table[i+1][j+1] = table[i+2][j+2] = table[i+3][j+3] = win_coin
                return True
            if table[i][j+3] == table[i+1][j+2] == table[i+2][j+1] == table[i+3][j] == coins[current_player] != filler:
                table[i][j+3] = table[i+1][j+2] = table[i+2][j+1] = table[i+3][j] = win_coin
                return True
    return False

def check_draw(table):
    #Check if top row is full (then it's a draw)
    j = 0
    for i in range(7):
        if table[5][i] != filler:
            j = j + 1
    if j == 7:
            return True
    return False

def play_game():
    #Function to play the game
    current_player = 0
    while True:
        print(f"\n{divider}\n")
        display_board(table)
        print(f"\n{coins[current_player]} {player_names[current_player]}'s turn.\n")
        while True:
            col_choice = get_input()
            if validate_input(col_choice):
                break
            else:
                #print("Invalid choice. Please choose a column between 1 and 7.")
                continue
        if col_choice.lower() == 'm':
            print("\nReturning to Main Menu...\n")
            break
        col_choice = int(col_choice) - 1 #Convert to 0-indexed
        update_table(table, col_choice, coins[current_player])
        #verify if someone won
        if check_win(table, current_player):
            print(f"\n{divider}\n")
            display_board(table)
            print(f"\n{divider2}\n")
            print(f"{(coins[current_player]+' ')*3}{player_names[current_player]} WINS! CONGRATS! :){(' '+coins[current_player])*3}\n")
            print(f"{divider2}\n")
            print(f"{divider}\n")
            break
        if check_draw(table):
            print(f"\n{divider}\n")
            display_board(table)
            print(f"\n{divider2}\n")
            print(f"* * * It's a draw! Nobody wins :| * * *\n")
            print(f"{divider2}\n")
            print(f"{divider}\n")
            break
        current_player = (current_player + 1) % 2 #Switch players
        

def main_menu():
    #Main Menu, play_game() is called from here
    print(title_art)
    while True:
        print("======= MAIN MENU =======\n")
        print("1. Play New Game")
        print("2. View Rules")
        print("3. Quit Game")

        choice = input("\nEnter option (1, 2 or 3): ").strip()

        player_names[0] = 'Red'
        player_names[1] = 'Blue'

        if choice == '1':
            table.clear() #Clear the table for a new game
            row = []
            for i in range(42): #Fill the empty table with 6 rows and filler symbols
                row.append(filler)
                if (i + 1) % 7 == 0:
                    table.append(row)
                    row = []

            Player_1 = input(f"\nEnter name for Player 1 ({coins[0]}): ").strip()
            if Player_1:
                player_names[0] = Player_1
            Player_2 = input(f"\nEnter name for Player 2 ({coins[1]}): ").strip()
            if Player_2:
                player_names[1] = Player_2
            print("\nStarting Match!\n")
            play_game()
        elif choice == '2':
            print("\n====== GAME RULES ======\n")
            print(f"1. The game is played on a vertical grid with 7 columns and 6 rows.")
            print(f"2. Two players take turns choosing a column (1 to 7) to drop their coins ({coins[0]} and {coins[1]}).")
            print(f"3. The coin falls to the lowest available space in the chosen column.")
            print(f"4. If a column is already full, you must choose a different one.")
            print(f"5. The first player to connect 4 of their coins in a row (horizontally, vertically, or diagonally) wins.")
            print(f"6. If all spaces are filled with no winner, the game ends in a draw.")
            print(f"7. On any turn, press 'M' to return to the Main Menu.\n")
            print(f"{divider}\n")
        elif choice == '3':
            print(f"\n{divider2}\n")
            print("\nThank you for playing! Byeeeeeee!\n")
            print(f"\n{divider2}\n")
            break
        else:
            print("\nInvalid choice. Please select 1, 2 or 3.\n")

#Call Main function =====================================

main_menu()

# End of program =====================================