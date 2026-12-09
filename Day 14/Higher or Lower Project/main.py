#Import the random, game_data and art modules
#Print the logo
#Generate a random item from the data list
#Get the keys and values from the selected dictionary (test it multiple times if you have to)
#Generate the second option similarly and take its keys and values as well.
#Compare the followers of the two selected people
#Ask the user to select which one's more popular
#If the user's answer was right, make the while loop and keep shifting the second person to option a
#If the answer gets wrong in between, break the while loop by "game_over = True"

import random
from game_data import data
from art import logo, vs

print(logo)
option_a = random.choice(data)
a_name = option_a["name"]
a_followers = option_a["follower_count"]
a_description = option_a["description"]
a_country = option_a["country"]

winner = ""

game_over = False

while not game_over:

    option_b = random.choice(data)
    b_name = option_b["name"]
    b_followers = option_b["follower_count"]
    b_description = option_b["description"]
    b_country = option_b["country"]

    print(f"Compare A: {a_name}, {a_description} from {a_country}")

    print(vs)

    print(f"Against B: {b_name}, {b_description} from {b_country}")


    if a_followers > b_followers:
        winner = "A"
    elif b_followers > a_followers:
        winner = "B"

    choice = input("Whom do you think has more followers? Type A or B: ").upper()
    if choice == winner:
        if winner == "A":
            a_name = a_name
            a_followers = a_followers
            a_description = a_description
            a_country = a_country
        elif winner == "B":
            a_name = b_name
            a_followers = b_followers
            a_description = b_description
            a_country = b_country
    else:
        print("That's wrong! oops. Game over. (Hit the refresh button to start again)")
        game_over = True