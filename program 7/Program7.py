# Andrew Ortiz
# Program 7
# COMS-170-HYB02: Fall 2024
# Due: 11/25/24
# Program 7 - Records and lists the completion time of players in a competition
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# list_comptimes        List        Stores the completion times
# float_user_input      Float       Stores the user input
# float_compavg         Float       Stores the average completion time

# Main function
def main():
    print("<><><><><><><><><><><><><><><><><><>")
    print("<>           MUCSOCS              <>")
    print("<><><><><><><><><><><><><><><><><><>")
    print("")
    print("Completion Time Information")
    print("")

    list_comptimes = []
    float_user_input = 0

    while float_user_input != float("-1"):
        try:
            float_user_input = float(input("Enter completion time (in seconds) or -1 to calculate results: "))
            if float_user_input != float("-1"):
                list_comptimes.append(float_user_input)
        except:
            print("Please enter a number.")

    float_compavg = sum(list_comptimes) / len(list_comptimes)

    print("")
    print("Fastest Completion: " + str(round(min(list_comptimes), 2)))
    print("Slowest Completion: " + str(round(max(list_comptimes), 2)))
    print("Average Completion: " + str(round(float_compavg, 2)))
    print("")
    print("All Competitor Times")

    for index, item in enumerate(list_comptimes):
        print(str(index + 1) + ": " + str(round(item, 2)) + " seconds")

main()

# Add Output of final program as Comments
# <><><><><><><><><><><><><><><><><><>
# <>           MUCSOCS              <>
# <><><><><><><><><><><><><><><><><><>

# Completion Time Information

# Enter completion time (in seconds) or -1 to calculate results: 465.62
# Enter completion time (in seconds) or -1 to calculate results: 485.915
# Enter completion time (in seconds) or -1 to calculate results: 499.99
# Enter completion time (in seconds) or -1 to calculate results: 2064.847
# Enter completion time (in seconds) or -1 to calculate results: 503.76
# Enter completion time (in seconds) or -1 to calculate results: 479.341
# Enter completion time (in seconds) or -1 to calculate results: -1

# Fastest Completion: 465.62
# Slowest Completion: 2064.85
# Average Completion: 749.91

# All Competitor Times
# 1: 465.62 seconds
# 2: 485.92 seconds
# 3: 499.99 seconds
# 4: 2064.85 seconds
# 5: 503.76 seconds
# 6: 479.34 seconds
