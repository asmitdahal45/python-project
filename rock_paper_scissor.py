import random
computer=random.choice(["rock","paper","scissors"])

user=input("enter your choice (rock,paper,scissors):")
if user==computer:
        print("its a draw")

elif(user=="rock" and computer=="scissors") or (user=="scissors" and computer=="paper") or (user=="paper" and computer=="rock"):
        print("you win")

elif user not in ["rock","paper","scissors"]:
        print("wrong input")

else:
        print("computer wins")


if computer=="rock":
    print("Computer chose rock")

elif computer=="paper":
    print("Computer chose paper")

else:
    print("Computer chose scissors")
