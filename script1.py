import random

def get_choices():
    player_choice =input("Enter your choice: ")
    options = [" rock, paper or scissors "]
    computer_choice = random.choice(options)
    choices = {"player": player_choice, "computer": computer_choice}
    return choices




