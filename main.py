import random
from art import logo
from art import vs
from game_data import  data

def details(profile):
    name = profile["name"]
    description = profile["description"]
    country = profile["country"]
    return f"{name}, a {description} from {country}"

def comparison(guess, a_followers, b_followers):
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"

print(logo)
score = 0
keep_playing = True
account_b = random.choice(data)

while keep_playing:
    account_a = account_b
    account_b = random.choice(data)

    if account_a == account_b:
        account_b = random.choice(data)
    print(f"Person A is {details(account_a)} ")
    print(vs)
    print(f"Person b is {details(account_b)} ")

    user_guess = input("Which of them do you think has more instagram followers? Person A or B? Type your answer: ").lower()

    print("\n"*20)
    print(logo)

    a_followers_amount = account_a["follower_count"]
    b_follower_amount = account_b["follower_count"]

    correct = comparison(user_guess, a_followers_amount, b_follower_amount)

    if correct:
        score += 1
        print(f"Your correct. Your score is {score} ")
    else:
        print(f"That's incorrect. Your final score in {score}")
        keep_playing = False
