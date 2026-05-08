# Andrew Ortiz
# Program 6
# COMS-170-HYB02: Fall 2024
# Due: 11/18/24
# Program 6 - Calculates average bowling score and displays all the bowling scores
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# str_input             string      stores the user's input on the menu
# int_score_average     string      stores the average score returned from the CalcAvg() function
# str_game_scores       string      stores the 'games.txt' file
# int_scores_line       string      used to display which line the score is on
# int_scores_sum        string      used to add up all the scores
# int_scores_amount     string      used to count how many scores there are

# Create functions

# Displays the main menu and handles user input
def main():
    str_input = "GO"
    while str_input != "x":
        print("*-------------------------------*")
        print("SUPER BOWLING AVERAGE CALCULATOR")
        print("*-------------------------------*")
        print("")
        print("C: Calculate Bowler's Average")
        print("D: Display Scores")
        print("X: Exit")
        print("")
        str_input = input("Enter menu selection: ").lower()

        if str_input == "c":
            try:
                int_score_average = CalcAvg()
                print("The bowler's average is: " + str(int_score_average))
            except ValueError:
                print("Error: the file 'games.txt' has a non-numeric value!")
            except FileNotFoundError:
                print("Error: the file 'games.txt' is missing or does not exist!")

            print()
            input("Press Enter to return to the menu")

        elif str_input == "d":
            ShowScores()
            print()
            input("Press Enter to return to the menu")

# Displays all the scores in the 'games.txt' file
def ShowScores():
    try:
        str_game_scores = open("games.txt", "r")
        int_scores_line = 1

        for line in str_game_scores:
            print(str(int_scores_line) + ": " + line.rstrip("\n"))
            int_scores_line = int_scores_line + 1

        str_game_scores.close()
    except:
        print("Error: the file 'games.txt' is missing or does not exist!")

# Calculates and returns the average bowler's score
def CalcAvg():
    str_game_scores = open("games.txt", "r")
    int_scores_sum = 0
    int_scores_amount = 0

    for line in str_game_scores:
        int_score = int(line.rstrip("\n"))
        int_scores_sum = int_scores_sum + int_score
        int_scores_amount = int_scores_amount + 1

    str_game_scores.close()
    int_bowler_avg = round(int_scores_sum / int_scores_amount, 2)
    return int_bowler_avg



main()

# Add Output of final program as Comments
# kodeb8@NAVI:~/Documents/Mott/coms-170/program 6$ python3 Program6.py
# *-------------------------------*
# SUPER BOWLING AVERAGE CALCULATOR
# *-------------------------------*
#
# C: Calculate Bowler's Average
# D: Display Scores
# X: Exit
#
# Enter menu selection: d
# 1: 190
# 2: 247
# 3: 216
# 4: 189
# 5: 192
# 6: 152
# 7: 263
# 8: 176
# 9: 156
# 10: 182
# 11: 226
# 12: 193
# 13: 188
# 14: 200
# 15: 193
# 16: 238
# 17: 183
# 18: 185
# 19: 208
# 20: 185
# 21: 203
# 22: 191
# 23: 255
# 24: 205
# 25: 237
# 26: 197
# 27: 237
# 28: 219
# 29: 192
# 30: 192
# 31: 187
# 32: 183
# 33: 155
# 34: 257
# 35: 237
# 36: 202
# 37: 193
# 38: 213
# 39: 194
# 40: 288
# 41: 214
# 42: 172
# 43: 223
# 44: 199
# 45: 192
# 46: 210
# 47: 211
# 48: 181
# 49: 192
# 50: 205
# 51: 204
#
# Press Enter to return to the menu
# *-------------------------------*
# SUPER BOWLING AVERAGE CALCULATOR
# *-------------------------------*
#
# C: Calculate Bowler's Average
# D: Display Scores
# X: Exit
#
# Enter menu selection: c
# The bowler's average is: 203.96
#
# Press Enter to return to the menu
# *-------------------------------*
# SUPER BOWLING AVERAGE CALCULATOR
# *-------------------------------*
#
# C: Calculate Bowler's Average
# D: Display Scores
# X: Exit
#
# Enter menu selection: x
