# Andrew Ortiz
# Program 5
# COMS-170-HYB02: Fall 2024
# Due: 11/4/24
# Program 5 - Calculates the price of a selected coffee drink
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# str_choice            string      stores the choice of the user on the main menu
# str_coffee            string      stores the choice of coffee by the user
# float_price           float       stores the original price of the coffee
# float_tax             float       stores the subtotal of the coffee
# float_total           float       stores the final price of the coffee

# Create functions

# Displays the main menu and handles user input
def main():
    str_choice = "GO"

    while str_choice != "x":
        DisplayBanner()
        print("C: Calculate price for coffee drink being ordered")
        print("D: Display coffee menu price information")
        print("X: Exit application")
        print()
        
        str_choice = str(input("Enter your menu selection: ")).lower()

        if str_choice == "c":
            print("Total Price: $" + str(CalcTotal()))
            print()
            input("Press Enter to return to menu")
        elif str_choice == "d":
            DisplayMenu()
            input("Press Enter to return to menu")

# Displays the banner
def DisplayBanner():
    print("=========================")
    print("* The Coffee Connection *")
    print("=========================")
    print()

# Displays the menu
def DisplayMenu():
    DisplayBanner()
    print("All prices before tax.")
    print()
    print("Black Coffee: $1.59")
    print("Cappucino: $3.79")
    print("Latte: $2.99")
    print("Mocha Latte: $3.59")
    print("Shot of Espresso: $1.99")
    print()

# Calculates and returns the final price of the coffee
def CalcTotal():
    str_coffee = input("Enter the drink you would like to order: (B)lack Coffee, (C)appuccino, (L)atte, (M)ocha, (S)hot of espresso: ").lower()
    if str_coffee == "b":
        float_price = 1.59
        float_tax = CalcTax(float_price)
        float_total = float_tax + float_price
        return round(float_total, 2)
    elif str_coffee == "c":
        float_price = 3.79
        float_tax = CalcTax(float_price)
        float_total = float_tax + float_price
        return round(float_total, 2)
    elif str_coffee == "l":
        float_price = 2.99
        float_tax = CalcTax(float_price)
        float_total = float_tax + float_price
        return round(float_total, 2)
    elif str_coffee == "m":
        float_price = 3.59
        float_tax = CalcTax(float_price)
        float_total = float_tax + float_price
        return round(float_total, 2)
    elif str_coffee == "s":
        float_price = 1.99
        float_tax = CalcTax(float_price)
        float_total = float_tax + float_price
        return round(float_total, 2)

# Calculates and returns the subtotal of the coffee
def CalcTax(subtotal):
    return subtotal * 0.06

main()

# Add Output of final program as Comments
##===== RESTART: /home/kodeb8/Documents/Mott/coms-170/program 5/program 5.py =====
##=========================
##* The Coffee Connection *
##=========================
##
##C: Calculate price for coffee drink being ordered
##D: Display coffee menu price information
##X: Exit application
##
##Enter your menu selection: d
##=========================
##* The Coffee Connection *
##=========================
##
##All prices before tax.
##
##Black Coffee: $1.59
##Cappucino: $3.79
##Latte: $2.99
##Mocha Latte: $3.59
##Shot of Espresso: $1.99
##
##Press Enter to return to menu
##=========================
##* The Coffee Connection *
##=========================
##
##C: Calculate price for coffee drink being ordered
##D: Display coffee menu price information
##X: Exit application
##
##Enter your menu selection: c
##Enter the drink you would like to order: (B)lack Coffee, (C)appuccino, (L)atte, (M)ocha, (S)hot of espresso: l
##Total Price: $3.17
##
##Press Enter to return to menu
##=========================
##* The Coffee Connection *
##=========================
##
##C: Calculate price for coffee drink being ordered
##D: Display coffee menu price information
##X: Exit application
##
##Enter your menu selection: x
