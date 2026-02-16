# This code doesnt work...whats wrong with it?

import os
import time
import random

# Set the min age to an integer, not a string
ADULTAGE = 18

# added favourite number since one of the questions
# asked for a favourite number
player_data = {
    "name": input("What is your name? "),
    "score": 0,
    "favourite_colour": None,  # Changed it to favourite colour to keep consistency
    "favourite_number": None,
    "is_ready": False,
}

questions = {
    1: "1. What is your favourite colour? ",
    2: "2. Who do you think is better? Batman or Spiderman? ",
    3: "3. For a million dollars would you eat a rotten tomato? ",
    4: "4. Which food company is better? KFC or McDonalds ",
    5: "5. Do you like jazz music? ",
    6: "6. Do you think the moon is made out of cheese? ",
    7: "7. For a singular chicken nugget would you punch a friend? ",
    8: "8. What is your favourite number? ",
    9: "9. Do you like banana milkshakes? ",
    10: "10. Do you think the person that made this is skuxx? ",
}

reactions = [
    "interesting... ",
    "weird...",
    "that's... an answer... ",
    "noted. ",
    "hmm...",
    "curious response. ",
    "I see... ",
]


# Function to clear the text
def clear_text():
    os.system("cls" if os.name == "nt" else "clear")


print("Hello! Welcome to this program where you answer questions and I judge you...")

# age expected an integer input, the adult age was initialy set to a string, causing an error
age = int(input("Before we begin please enter your age!: "))

if age >= ADULTAGE:
    print("You are way too old to be at High School... go home")
    quit()  # Fixed: must call quit() as a function, initially as quit

clear_text()  # Fixed: this needs to be clear_text() to call the correct function, it was initially clear_Text()


ready = input(
    "Are you ready to play? (yes/no): "
).lower()  # Fixed: python only has .lower() method to lowercase strings  instead of lower.strip()

if ready == "yes":
    player_data["is_ready"] = True
else:
    print("Come back when you are ready...")
    quit()

clear_text()

print(f"Welcome {player_data['name']}!")

print("Perfect, let's begin...")

time.sleep(1.5)

clear_text()


# Originally, it was questions in questions, renamed to question in questions to
# Ensure clarity.
# fixed from k, q to  key and question to add clarity
for (
    key,
    question,
) in questions.items():  # fixed: items allows python to recognise the dictionary
    # without it, python recognises the loop as a list, resulting in an error.
    answer = input(question).lower()

    # added mcdonalds and batman to add to score
    # since they don't affect anything (my personal preference)
    if answer in ["yes", "mcdonalds", "batman"]:
        player_data["score"] += 1

    # instead of hard coding it to orange, change it to
    # the input set by the user will be given to their data
    if "colour" in question.lower():
        player_data["favourite_colour"] = (
            answer  # fixed: changed to favourite colour for consistency
        )

    if "number" in question.lower():
        player_data["favourite_number"] = answer

    # removed the key part since it doesn't do anything(adds unnecessary code.)

    print(
        random.choice(reactions)
    )  # fixed: random choices will print the whole list. Random choice will only print
    # the individual message
    time.sleep(1.5)
    clear_text()


print("Loading my judgement...")
time.sleep(1)
clear_text()

print("===== Conclusion... =====")

print("Name:", player_data["name"])
print(
    "Score:", player_data["score"]
)  # removed the + 5 since it always will be greater than 5 instead of the true score.
# Added to display their favourite color and their favourite number at the end
# removed the hard coded you like orange since it sounds biased
if player_data["favourite_colour"]:
    print(f"You like the colour {player_data['favourite_colour']}")
if player_data["favourite_number"]:
    print(f"You like the number {player_data['favourite_number']}")


if player_data["score"] >= 5:  # fixed: add a semi-colon to the end of the if statement
    print("You passed the vibe-check I guess you're ok...")
else:
    print("You are... questionable...")

# Deleted the while false since it didn't contribute to the cod
