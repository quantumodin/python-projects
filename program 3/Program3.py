# Andrew Ortiz
# Program 3
# COMS-170-HYB02: Fall 2024
# Due: 9/25/24
# Program 3 - Evaluates your discount based on the number of beans you buy
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# int_beans             Integer     Stores the number of beant to be bought

# Startup banner
print("***********************************")
print("Fly By Night Magic Bean Company")
print("***********************************")

# Create variables and assign values
int_beans = int(input("Please enter the number of Magic Beans to be purchased: "))

# Perform calculations and operations
if int_beans < 1:
    print("Fly By Night sells only quality Magic Beans.")
elif int_beans <= 20:
    print("You will receive a 5% discount.")
elif int_beans <= 50:
    print("Thanks. Enjoy your 10% discount.")
elif int_beans <= 100:
    print("You’ve earned a 20% discount and a free bean pot.")
elif int_beans <= 1000:
    print("We’ll provide a 25% discount and a free bean trowel just for you.")
elif int_beans > 1000:
    print("Customer of the year! You’ll receive a 50% discount and a free vial of our Super Grow Magic Bean food.")

# Add Output of final program as Comments
##====== RESTART: /home/kodeb8/Documents/Mott/coms-170/program 3/Program3.py =====
##***********************************
##Fly By Night Magic Bean Company
##***********************************
##Please enter the number of Magic Beans to be purchased: 9000
##Customer of the year! You’ll receive a 50% discount and a free vial of our Super Grow Magic Bean food.
