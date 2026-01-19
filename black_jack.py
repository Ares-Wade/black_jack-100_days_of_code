import art
import random

global deck

def should_start():
    start = input("Do you want to play a game of Blackjack? Type \'y\' or \'n\'. ").lower()
    if start == "y":
        return True
    elif start == "n":
        return False
    return should_start()

def deal_card():
    card = random.choice(list(globals()["deck"].keys()))
    globals()["deck"][card] -= 1
    if globals()["deck"][card] == 0:
        del globals()["deck"][card]

    return card

def get_card():
    answer = input("Type \'y\' to get another card, type \'n\' to pass: ").lower()
    if answer == "y":
        return True
    elif answer == "n":
        return False
    return get_card()


while should_start():

    globals()["deck"] = {
        11: 4,
        2: 4,
        3: 4,
        4: 4,
        5: 4,
        6: 4,
        8: 4,
        9: 4,
        10: 16,
    }

    print(art.logo)
    user_cards = []
    computer_cards = []
    user_cards.append(deal_card())
    computer_cards.append(deal_card())
    user_cards.append(deal_card())
    print(f"Your cards: {user_cards}, your current score is: {sum(user_cards)}")
    print(f"Computer's first card: {computer_cards[0]}")

    while sum(user_cards) < 21 and get_card():
        user_cards.append(deal_card())
        print(f"Your cards: {user_cards}, your current score is: {sum(user_cards)}")
        print(f"Computer's first card: {computer_cards[0]}")
        if user_cards[-1] == 11 and sum(user_cards) > 21:
            user_cards[-1] = 1

    if not sum(user_cards) > 21:
        while sum(computer_cards) < 17:
            computer_cards.append(deal_card())

    print(f"Your final hand: {user_cards}, final score: {sum(user_cards)}")
    print(f"Computer's final hand: {computer_cards}, final score {sum(computer_cards)}")

    user_score = sum(user_cards)
    computer_score = sum(computer_cards)

    if user_score == 21 and computer_score != 21:
        print("You Win :D")
    elif user_score > 21:
        print("You Lose :(")
    elif computer_score > 21:
        print("You Win :D")
    elif user_score > computer_score:
        print("You Win :D")
    elif user_score < computer_score:
        print("You Lose :(")
    else:
        print("It's a draw :|")






