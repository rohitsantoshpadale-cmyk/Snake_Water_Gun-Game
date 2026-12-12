import random

def game_win(user, computer):
    if user == computer:
        return None
    # Snake vs water
    if user  == "s" and computer == "W":
        return True
    if user == "w" and computer == "s":
        return False
     
    # Water vs gun
    if user  == "w" and computer == "g":
        return True
    if user == "g" and computer == "w":
        return False

    # gun vs snake
    if user  == "g" and computer == "s":
        return True
    if user == "s" and computer == "g":
        return False
    
rand_no = random.randint(1, 3)

print("computer's turn: Snake(s), Water(w), Gun(g)?")
if  rand_no == 1:
    computer = "s"
elif rand_no == 2:
    computer = "w"
else:
    computer = "g"

user = input("user's turn: Snake(s), Water(w), Gun(g)?\n Chose yours(s/w/g) : ").lower()

result = game_win(user,computer) # returns true if you win , false for lose none for draw
print(f"\n You chose: {user}")
print(f"\nComputer chose: {computer}")

if result == None:
    print("Its a draw!")
elif (result):
    print("You Win!")
else:
    print("You lose!")