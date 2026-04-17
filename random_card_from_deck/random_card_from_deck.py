'''
    This code simulates picking a random card from a deck of cards.
    It picks a random 'suit' and 'rank' and prints them together.
'''

import random

suit_list = ["Hearts", "Diamonds", "Spade", "Clubs"]
rank_list = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]

suit, rank = suit_list[random.randint(0, len(suit_list) - 1)], rank_list[random.randint(0, len(rank_list) - 1)]

print(f"{rank} of {suit}")