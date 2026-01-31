import random

# cow and bull game

def check_user_input(i):
    if len(i) == 4 and i.isdigit():
        return True
    else:
        return False
    
def ask_user_input():
    user_input = input("Enter a 4 digit number!")
    return user_input

target =  random.sample([0,1,2,3,4,5,6,7,8,9], 4)

while not check_user_input(ask_user_input()):
    print("Wrong format! please enter a 4 digit number again")

user_guess = []

for i in range(len(ask_user_input())-1):
    user_guess.append(i)
