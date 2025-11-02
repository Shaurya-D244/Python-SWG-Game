'''
1 for snake
-1 for water
0 for gun
'''
import random

computer = random.choice([-1, 0, 1]) 
youstr = (input("Enter your choice: "))
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"} 
you = youDict[youstr]
# By now we have two numbers (variables), you and computer
# We made reverseDict to convert the string to number

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")
# We used reverseDict to get output as words and detect the numbers


if (computer == you):
    print("It's a draw!")  # If computer and you choose same


else:
    if (computer== -1 and you== 1):
        print("You win!")  
    elif (computer== -1 and you== 0):
        print("You lose!")   


    elif (computer== 1 and you== -1):
        print("You lose!")
    elif (computer== 1 and you== 0):
        print("You win!")  


    elif (computer== 0 and you== -1):
        print("You win!")
    elif (computer== 0 and you== 1):
        print("You lose!")

    else: 
        print("Something went wrong!")  # If any error occurs



#   This is the snake, water, gun game which we played when we were small.
#   Here, the computer chooses one from water, gun and snake and you do
#     the same. These words are first converted in numbers for computer
#   to understand. Then these are again converted by computer in words
#     for output. This makes the game. It's interesting and we have learnt 
#                 to make a game in python successfully!