import math
import random
import sys
from unittest import case

suits = ["Club", "Diamond", "Heart", "Spade"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
deck = []

for suit in suits:
  for rank in ranks:
    deck.append(f"{rank} of {suit}")
deck.append("Joker!")
deck.append("Joker!")

def print_info():
    print("Roll die [dN]- Roll a N sided die. \nPick number [nN]- pick a number between 0 and N. \nGet number Ranged [n N M] - pick a number between N and M. \nGet percentage [p] - Get a random percent. \nPick a card [c] - Pick a card. \nOffset die [dN V]- Roll a die with a offset. \nTo see this info again, type h.\nTo quit, type q.")


def generateRNG(setting, max:int = 100, min:int=0):
     match setting:
        case "d":
            rand = random.randint(1, max)
            return rand
        case "n":
            return random.randint(min, max)
        case "p":
            return int(random.randint(1,100))
        case "c":
            return random.randint(0,53)

     return None

def getRandomCard(deck_size,deckX):
    random_int = random.randint(0,deck_size-1)
    return deckX[random_int]

if __name__ == '__main__':
    print_info()
    # print(deck)
    # sys.exit(0)
    setting = ""
    while True:
        choice = input("Choose settings (dN, nN, p, c, n N M, dN V):").lower()
        if len(choice.split()) == 1:
            setting = choice[0]
        elif len(choice.split()) == 2:
            if choice[0] == "d":
                info = choice.split()
                setting = info[0][0]
                die = int(info[0][1:])
                offset = int(info[1])
                multiple = input("More than one? (Y/N): ").lower()
                if multiple == "y" or multiple == "yes":
                    rounds = int(input("How many?: "))
                    for i in range(rounds):
                        result = generateRNG(setting,die)
                        if 0 + offset < 0:
                            print(f"{result+offset} ({offset})")
                            continue
                        if result + offset >= die:
                            print(f"{result+offset}!! (+{offset})")
                        else:
                            print(f"{result+offset} (+{offset})")
                    continue
                elif multiple == "n" or multiple == "no":
                    result = generateRNG(setting,die)
                    if result + offset >= die:
                        print(f"{result + offset}!! (+{offset})")
                        continue
                    else:
                        print(f"{result + offset} (+{offset})")
                        continue
                else:
                    print("Error, Please try again.")
                    continue


        elif len(choice.split()) == 3:
            if choice[0] == "n":
                setting = "n"
                min_num = int(choice.split()[1])
                max_num = int(choice.split()[2])
                print(f"chosen: {generateRNG(setting,max_num,min_num)}")
                continue
            else:
                print("Error, please try again.\n")
                continue
        else:
            print("Error, please try again.\n")
            continue
        match setting:
            case "d":
                die = int(choice[1:])
                multiple = input("More than one? (Y/N): ").lower()
                if multiple == 'yes' or multiple == 'y':
                    rounds = input("How many?")
                    print("Rolled: ")
                    for i in range(int(rounds)):
                        print(generateRNG(setting,die))
                elif multiple == 'no' or multiple == 'n':
                    rng = generateRNG(setting,die)
                    print("Rolled: " + str(rng))
                else:
                    print("Error, please try again.\n")
                    continue
            case "n":
                num = int(choice[1:])
                print("Number: " + str(generateRNG(setting,100)))
            case "p":
                print(f"{generateRNG(setting)}%")
            case "c":
                multi = input("Multiple cards? (Y/N): ").lower()
                if multi == 'yes' or multi == 'y':
                    temp_deck = deck
                    rounds = input("How many?")
                    print("Rolled: ")
                    for i in range(int(rounds)):
                        chosen_card = getRandomCard(len(temp_deck),temp_deck)
                        print(chosen_card)
                        temp_deck.remove(chosen_card)
                elif multi == 'no' or multi == 'n':
                    chosen_card = generateRNG(setting)
                    print("Chosen card: " + deck[chosen_card])
                else:
                    print("Error, please try again.\n")
                    continue

            case "h":
                print_info()
            case "q":
                print("Exiting...")
                sys.exit(0)
            case _:
                print("Error, please try again.")