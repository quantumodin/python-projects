# Andrew Ortiz
# Program 8
# COMS-170-HYB02: Fall 2024
# Due: 12/2/24
# Program 8 - Capitalizes the first letter of a sentence
# ------------------------------------------------------------------
# Variable              Type        Purpose
# ------------------------------------------------------------------
# str_sentences         string      Stores the sentences inputted by the user
# split_sentences       list        Stores a list of the sentences after they've been split at the period
# capitalized_sentences list        Stores the sentences after they've been modified

# Main function
def main():
    str_sentences = "GO"

    while str_sentences != "q":
        str_sentences = str(input("Enter your sentence(s) to capitalize the first letter, or enter 'q' to quit the program: "))
        
        if str_sentences != "q":
            capitalize_sentences(str_sentences)

# Modifies the sentences
def capitalize_sentences(sentences):
    split_sentences = sentences.split(". ")
    capitalized_sentences = []

    for sentence in split_sentences:
        sentence = sentence.strip()
        sentence = sentence.strip(".")
        sentence = sentence[:1].upper() + sentence[1:] + "."
        capitalized_sentences.append(sentence)

    print(" ".join(capitalized_sentences))
    print()

main()

# Add Output of final program as Comments
# kodeb8@NAVI:~/Documents/Mott/coms-170/program 8$ python3 Program8.py
# Enter your sentence(s) to capitalize the first letter, or enter 'q' to quit the program: my name is Samantha. i go to Mott Community College.
# My name is Samantha. I go to Mott Community College.
#
# Enter your sentence(s) to capitalize the first letter, or enter 'q' to quit the program: my favorite character is Charlie Brown. he is a great sport.
# My favorite character is Charlie Brown. He is a great sport.
#
# Enter your sentence(s) to capitalize the first letter, or enter 'q' to quit the program: programming in Python is super FUN. i can't wait to learn more.
# Programming in Python is super FUN. I can't wait to learn more.
#
# Enter your sentence(s) to capitalize the first letter, or enter 'q' to quit the program: q