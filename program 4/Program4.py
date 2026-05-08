# Andrew Ortiz
# Program 4
# COMS-170-HYB02: Fall 2024
# Due: 10/9/24
# Program 4 - Provides the user with multiplication problems
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# str_continue_quiz     String      Determines if the quiz will continue
# int_first_number      Integer     Stores a random number between 1 and 12
# int_second_number     Integer     Stores a random number between 1 and 12
# int_user_answer       Integer     Stores the answer given by the user
# int_correct_answer    Integer     Stores the correct answer of the multiplication problem

# Import functions
import random

# Display startup banner
print("***********************************")
print("*     Multiplication Practice     *")
print("***********************************")
print()

# Create variables and assign values
str_continue_quiz = "yes"

# Perform calculations and operations
while str_continue_quiz == "yes":
    int_first_number = random.randint(1, 12)
    int_second_number = random.randint(1, 12)
    int_user_answer = int(input("What is the result of " + str(int_first_number) + " X " + str(int_second_number) + " ? "))
    int_correct_answer = int_first_number * int_second_number

    if int_user_answer == int_correct_answer:
        str_continue_quiz = input("Correct! Would you like another problem? (yes/no) ")
    else:
        str_continue_quiz = input("Incorrect... The answer was " + str(int_correct_answer) + ". Would you like another problem? (yes/no) ")

# Display output to user
print("Thank you for using the Multiplication Practice program!")

# Add Output of final program as Comments
##====== RESTART: /home/kodeb8/Documents/Mott/coms-170/program 4/Program4.py =====
##***********************************
##*     Multiplication Practice     *
##***********************************
##
##What is the result of 1 X 9 ? 9
##Correct! Would you like another problem? (yes/no) yes
##What is the result of 11 X 8 ? 88
##Correct! Would you like another problem? (yes/no) yes
##What is the result of 11 X 4 ? 4808401840808
##Incorrect... The answer was 44. Would you like another problem? (yes/no) no
##Thank you for using the Multiplication Practice program!
