# Andrew Ortiz
# Final Project
# COMS-170-HYB02: Fall 2024
# Due: 12/9/24
# Final Project - A hotel room reservation program
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# str_usr_input         string      Stores the user's input
# daily_prices          list        Stores the prices of the rooms and the resort fee on a per day basis
# weekly_prices         list        Stores the prices of the rooms and the resort fee on a per week basis
# room_prices           list        Stores the lists daily_prices and weekly_prices
# usr_choices           list        Stores the user's choices when renting a room
# price                 float       Stores the amount of money owed by the user

# main function
def main():
    str_usr_input = "GO"

    while str_usr_input != "3":
        print("*******************************")
        print("* Welcome to the Bates Hotel! *")
        print("*******************************")
        print()
        print("1) Show Rental Information")
        print("2) Reserve A Room")
        print("3) Exit The Program")
        str_usr_input = input("Please select an option from the menu (Enter a number): ")

        if str_usr_input == "1":
            show_info()
        elif str_usr_input == "2":
            calculate_price()

# displays the rental information
def show_info():
    print("")
    print("----------------------------------------------------------------------------------------------")
    print("|Room Type   |Daily Charge|Resort Fee Charge Per Day|Weekly Charge|Resort Fee Charge Per Week|")
    print("|------------|------------|-------------------------|-------------|--------------------------|")
    print("|Double      |$119.99     |                         |$645.98      |                          |")
    print("|------------|------------|                         |-------------|                          |")
    print("|Queen Suite |$159.99     |                         |$765.98      |                          |")
    print("|------------|------------|         $19.79          |-------------|         $119.79          |")
    print("|King Suite  |$189.99     |                         |$895.98      |                          |")
    print("|------------|------------|                         |-------------|                          |")
    print("|Luxury Suite|$249.99     |                         |$1,145.98    |                          |")
    print("----------------------------------------------------------------------------------------------")
    print("")

# calculates the room rental price
def calculate_price():
    daily_prices = [119.99, 159.99, 189.99, 249.99, 19.79]
    weekly_prices = [645.98, 765.98, 895.98, 1145.98, 119.79]
    room_prices = [daily_prices, weekly_prices]

    str_usr_input = "GO"
    usr_choices = []

    show_info()
    print("1) Double")
    print("2) Queen Suite")
    print("3) King Suite")
    print("4) Luxury Suite")
 
    while str_usr_input != "step two":
        try:
            str_usr_input = int(input("Which room type would you like? (Enter a number): "))

            if str_usr_input >= 5 or str_usr_input == 0:
                print("The number you entered is invalid!")
            else:
                usr_choices.append(str_usr_input - 1)
                str_usr_input = "step two"
        except ValueError:
                print("Invalid input! Please enter a number!")

    show_info()
    print("1) Days")
    print("2) Weeks")

    while str_usr_input != "step three":
        try:
            str_usr_input = int(input("Will you be staying for days or weeks? (Enter a number): "))
        
            if str_usr_input >= 3 or str_usr_input == 0:
                print("The number you entered is invalid!")
            else:
                usr_choices.append(str_usr_input - 1)
                str_usr_input = "step three"
        except ValueError:
            print("Invalid input! Please enter a number!")

    show_info()
    while str_usr_input != "step four":
        try:
            str_usr_input = int(input("For how many days/weeks will you be staying? (Enter amount): "))
            usr_choices.append(str_usr_input)
            str_usr_input = "step four"
        except ValueError:
            print("Invalid input! Please enter a number!")

    price = room_prices[usr_choices[1]][usr_choices[0]] * usr_choices[2] + room_prices[usr_choices[1]][4] * usr_choices[2]
    print()
    print("The total cost of your stay will be:")
    print("$" + str(round(price, 2)))
    print()
    input("Press Enter to return to the main menu")
    print()
main()

# Add Output of final program as Comments
# kodeb8@NAVI:~/Documents/Mott/coms-170/final project$ python3 final\ project.py 
# *******************************
# * Welcome to the Bates Hotel! *
# *******************************

# 1) Show Rental Information
# 2) Reserve A Room
# 3) Exit The Program
# Please select an option from the menu (Enter a number): 1

# ----------------------------------------------------------------------------------------------
# |Room Type   |Daily Charge|Resort Fee Charge Per Day|Weekly Charge|Resort Fee Charge Per Week|
# |------------|------------|-------------------------|-------------|--------------------------|
# |Double      |$119.99     |                         |$645.98      |                          |
# |------------|------------|                         |-------------|                          |
# |Queen Suite |$159.99     |                         |$765.98      |                          |
# |------------|------------|         $19.79          |-------------|         $119.79          |
# |King Suite  |$189.99     |                         |$895.98      |                          |
# |------------|------------|                         |-------------|                          |
# |Luxury Suite|$249.99     |                         |$1,145.98    |                          |
# ----------------------------------------------------------------------------------------------

# *******************************
# * Welcome to the Bates Hotel! *
# *******************************

# 1) Show Rental Information
# 2) Reserve A Room
# 3) Exit The Program
# Please select an option from the menu (Enter a number): 2

# ----------------------------------------------------------------------------------------------
# |Room Type   |Daily Charge|Resort Fee Charge Per Day|Weekly Charge|Resort Fee Charge Per Week|
# |------------|------------|-------------------------|-------------|--------------------------|
# |Double      |$119.99     |                         |$645.98      |                          |
# |------------|------------|                         |-------------|                          |
# |Queen Suite |$159.99     |                         |$765.98      |                          |
# |------------|------------|         $19.79          |-------------|         $119.79          |
# |King Suite  |$189.99     |                         |$895.98      |                          |
# |------------|------------|                         |-------------|                          |
# |Luxury Suite|$249.99     |                         |$1,145.98    |                          |
# ----------------------------------------------------------------------------------------------

# 1) Double
# 2) Queen Suite
# 3) King Suite
# 4) Luxury Suite
# Which room type would you like? (Enter a number): 3

# ----------------------------------------------------------------------------------------------
# |Room Type   |Daily Charge|Resort Fee Charge Per Day|Weekly Charge|Resort Fee Charge Per Week|
# |------------|------------|-------------------------|-------------|--------------------------|
# |Double      |$119.99     |                         |$645.98      |                          |
# |------------|------------|                         |-------------|                          |
# |Queen Suite |$159.99     |                         |$765.98      |                          |
# |------------|------------|         $19.79          |-------------|         $119.79          |
# |King Suite  |$189.99     |                         |$895.98      |                          |
# |------------|------------|                         |-------------|                          |
# |Luxury Suite|$249.99     |                         |$1,145.98    |                          |
# ----------------------------------------------------------------------------------------------

# 1) Days
# 2) Weeks
# Will you be staying for days or weeks? (Enter a number): 1

# ----------------------------------------------------------------------------------------------
# |Room Type   |Daily Charge|Resort Fee Charge Per Day|Weekly Charge|Resort Fee Charge Per Week|
# |------------|------------|-------------------------|-------------|--------------------------|
# |Double      |$119.99     |                         |$645.98      |                          |
# |------------|------------|                         |-------------|                          |
# |Queen Suite |$159.99     |                         |$765.98      |                          |
# |------------|------------|         $19.79          |-------------|         $119.79          |
# |King Suite  |$189.99     |                         |$895.98      |                          |
# |------------|------------|                         |-------------|                          |
# |Luxury Suite|$249.99     |                         |$1,145.98    |                          |
# ----------------------------------------------------------------------------------------------

# For how many days/weeks will you be staying? (Enter amount): 5

# The total cost of your stay will be:
# $1048.9

# Press Enter to return to the main menu

# *******************************
# * Welcome to the Bates Hotel! *
# *******************************

# 1) Show Rental Information
# 2) Reserve A Room
# 3) Exit The Program
# Please select an option from the menu (Enter a number): 3