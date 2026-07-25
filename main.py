import random
playerChoice = int(input("Choose one; 0 for Rock 1 for Paper 2 for Scissors"))
Rock = ''' 
    -------
---'  (----)
      (-----)
      (-----)
      (----)
      (---)
---.__(__)
'''
Paper = ''' 
    -------
---' ______)____
     __________)
     __________)
     ________)
---.______)
'''

Scissors = ''' 
    -------
---' ______)___
     _________)
     _________)
     (____)
---.__(___)   
'''
computerChoice = [Rock, Paper, Scissors]
Random = random.choice(computerChoice)

if playerChoice == 0:
    print(f" {Rock}")
    print (f"{Random}")
elif playerChoice == 1:
    print(f" {Paper}")
    print (f"{Random}")
elif playerChoice == 2:
    print(f" {Scissors}")
    print (f"{Random}")
else:
    print("invalid choice")

if playerChoice == 0 and Random == Scissors:
    print("You Win!")
elif playerChoice == 0 and Random == Paper:
    print("You Loose!")
elif playerChoice == 1 and Random == Paper:
    print("This is a tie, go again!")
elif playerChoice == 1 and Random == Scissors:
    print("You Loose!")
elif playerChoice == 2 and Random == Paper:
    print("You Win!")
elif playerChoice == 2 and Random == Scissors:
    print("This is a tie, go again!")
elif playerChoice == 0 and Random == Rock:
    print("This is a tie, go again!")
elif playerChoice == 2 and Random == Rock:
    print("You Loose!")
elif playerChoice == 1 and Random == Rock:
    print("You Win!")
else:
    print("invalid choice")

