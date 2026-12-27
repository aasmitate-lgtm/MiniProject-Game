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


# Made This code using some logic seen in winning and loosing
if(computer == yours):
    print("It is Draw")

if (computer - yours == -1) or (computer - yours == 2):
    print("You Loose!")
else:
    print("You Win!")
