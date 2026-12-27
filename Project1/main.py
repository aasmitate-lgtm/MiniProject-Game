'''
snake = 1
water = -1
gun = 0
'''

import random
computer = random.choice([-1,0,1])
you = input("Enter Your Choice: ")
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

yours = youDict[you]
 
print(f"You choose {reverseDict[yours]}\ncomputer choose {reverseDict[computer]}")

if(computer == yours):
    print("It is Draw")

else: 
    if(computer == -1 and yours == 1):
        print("You Win!")
    elif(computer == -1 and yours == 0):
        print("You Loose!")
    elif(computer == 1 and yours == -1):
        print("You Loose!")
    elif(computer == 1 and yours == 0):
        print("You Win!")
    elif(computer == 0 and yours == -1):
        print("You Loose!")
    elif(computer == 0 and yours == 1):
        print("You Win!")
    else:
        print("Something went Wrong!")


