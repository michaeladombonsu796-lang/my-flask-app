import random
def get_choices():
    player_choices = input("Enter a choice: ")
    options = [ "rock", "paper", "scissors"]
    computer_choice = random.choice(options)
    choices = {"player": player_choices, "computer": computer_choice}
    return player_choices, computer_choice

get_choices()

def check_win(player , computer):
    if player==computer:
        print(f"you chose{player} and the computer chose{computer}, so It's a tie!")
    else:
        print("YOU ARE THE WINNER IF YOU BEAT THE COMPUTER")
check_win( player ,computer )
