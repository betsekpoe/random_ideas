'''
    This code simulates picking a random card from a deck of cards.
    It picks a random 'suit' and 'rank' and prints them together.
'''

import random

suit_list = ["Hearts", "Diamonds", "Spade", "Clubs"]
rank_list = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]

suit, rank = random.choice(suit_list), random.choice(rank_list)
print(f"{rank} of {suit}")