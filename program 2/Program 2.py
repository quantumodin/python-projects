# Andrew Ortiz
# Program 2
# COMS-170-HYB02: Fall 2024
# Due: 1/23/24
# Program 2 - Employee discount
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# flt_computer_price    float       Stores the original price of the computer
# flt_employee_discount float       Calculates the employee discount to the price of the computer
# flt_tax               float       Calculates the sales tax
# flt_final_price       float       Calculates the final price of the computer

# Display opening message
print("-------------------------------------------------")
print("Employee Discount Calculator")
print("-------------------------------------------------")
print()

# Create variables, assign values, perform operations
flt_computer_price = float(input("Please enter the price of the computer: "))
flt_employee_discount = flt_computer_price - (0.17 * flt_computer_price)
flt_tax = flt_employee_discount * 0.06
flt_final_price = flt_tax + flt_employee_discount

# Display output to user
print("Original price: $" + str(format(flt_computer_price, ".2f")))
print("Employee discount: $" + str(format(flt_employee_discount, ".2f")))
print("Tax: $" + str(format(flt_tax, ".2f")))
print("Final price: $" + str(format(flt_final_price, ".2f")))

# Add Output of final program as Comments
##===== RESTART: /home/kodeb8/Documents/Mott/coms-170/program 2/Program 2.py =====
##-------------------------------------------------
##Employee Discount Calculator
##-------------------------------------------------
##
##Please enter the price of the computer: 100
##Original price: $100.00
##Employee discount: $83.00
##Tax: $4.98
##Final price: $87.98
