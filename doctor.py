"""
Program: doctor.py
Author: Nanette
Chapter 5 Case study (pages 138-139)
03/05/26

App that simulates a conversation with a doctor by modifying user input.
"""

import random
# Global variables of list objects that all functions can share
hedges = ("Please tell me more...", "Many of my patients tell me the same thing...", "Please continue...", "You don't say...", "Go on, go on ...", "That's interesting...")
qualifiers = ("Why do you say that ", "You seem to think that ", "Can you explain why ")
replacements = {"I":"you", "me":"you", "my":"your", "we":"you", "us":"you", "mine":"yours", "am":"are", "you":"I", "are":"am"}

# Function definitions of reply
def reply(sentence):
    """Builds and returns a reply to the sentence passed to this function."""
    probability = random.randint(1, 4)
    if probability == 1:
        return random.choice(hedges)
    else:
        return random.choice(qualifiers) + changePerson(sentence)
    
# Definition of changePerson()function
def changePerson(sentence):
    """Replaces first person pronouns with second person pronouns and vice versa."""
    words = sentence.split()
    replyWords = []

    #FOR loop that looks at the "words" list
    for word in words:
        replyWords.append(replacements.get(word, word))
    return " ".join(replyWords) 

# Main function definition
def main(): 
    """Handles the interaction between the patient and the dotor."""
    print("Good day. I hope you are well today.")
    print("What can I do for you?\nEnter your response or type QUIT to exit.")
    while True:
        sentence = input("\n>>")
        # If statement that checks if the user wants to quit the program and will quit when user hits enter without typing anything or types "QUIT"
        if sentence.upper().strip() == "QUIT" or sentence == "":
            input("Have a great day! Press ENTER to exit.")
            break
        
        else:
            print(reply(sentence))

# Global call to main() for the program entry function so that the program starts
if __name__ == "__main__":
    main()