from art import logo, vs
from data import data
import random

def get_random_user():
    person = data[random.randint(0, len(data))]
    return person


def compare(person_a, person_b):
    print("Compare A: " + profile_string(person_a))
    print(vs)
    print("Against: " + profile_string(person_b))


def profile_string(person):
    string = person["name"] + ", a " + person["description"] + ", from " + person["country"] + "."
    return string


def validate_guess(person_a, person_b, guess):
    if person_a["follower_count"] > person_b["follower_count"] and guess == "A":
        return True
    elif person_a["follower_count"] < person_b["follower_count"] and guess == "B":
        return True
    else:
        return False


def play_game():
    print(logo)
    person_a = get_random_user()

    score = 0

    still_alive = True
    while still_alive:
        person_b = get_random_user()
        compare(person_a, person_b)

        guess = input("Who has more followers? Type 'A' or 'B': ")
        if validate_guess(person_a, person_b, guess):
            score += 1
            print(f"\n\nYou're right! Current score: {score}")
        else:
            still_alive = False

        person_a = person_b

    print(f"\n\nSorry, that's wrong. Final score: {score}")


play_game()
