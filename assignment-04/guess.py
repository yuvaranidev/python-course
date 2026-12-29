# Yuvarani 29.12.26 Assignment-04

import random
print("WELCOME TO THE GUESS THE NUMBER GAME")
print("Before you start the game remember that You have only 8 tries.")
secret_num=random.randint(1,100)
max_try=8
tries=0
win=False

while tries < max_try:
    text=input(f'your {tries+1} guess of {max_try}: ').strip()
    if not text.isdigit():
        print("Please enter the whole number.")
        continue
    guess=int(text)
    tries +=1
    if guess < secret_num:
        print("Too low..!")
    elif guess > secret_num:
        print("Too high..!")
    else:
        win = True
        break

if win:
    print(f'Congrats..! You found {secret_num} in {tries} tries.')
else:
    print(f"You're out of tries.! The secret number was {secret_num}.")

print("Thankyou, Have a Great day..!")
    