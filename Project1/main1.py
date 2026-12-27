'''
Stone = 1
Paper = 0
Scissors = -1
'''

import random
computer = random.choice([-1,0,1])
yours = input("Enter Your Choice: ")
youDict = {"st": 1, "p": 0, "s": -1}
reverseDict = {1: "Stone", 0: "Paper", -1: "Scissors"}

you = youDict[yours]

print(f"you choose {reverseDict[you]}\ncomputer choose {reverseDict[computer]}")

if(computer == you):
    print("It is a Draw!")
else:
    if(computer == -1) and (you == 1):                       
        print("You Win!")
    elif(computer == -1) and (you == 0):                       
        print("You Loose!")
    elif(computer == 1) and (you == 0):                       
        print("You Win!")
    elif(computer == 1) and (you == -1):                       
        print("You Loose!")
    elif(computer == 0) and (you == 1):                       
        print("You Loose!")
    elif(computer == 0) and (you == -1):                       
        print("You Win!")

