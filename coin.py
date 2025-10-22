
#Section of code for the coin and how it reacts upon the flip each round


import random

class Coin:
    def __init__(self):
        self.__amount = 20
        self.__sideup = random.choice(["Heads", "Tails"])

    def toss(self):
        if random.randint(0, 1) == 0:
            self.__sideup = "Heads"
        else:
            self.__sideup = "Tails"

    def get_sideup(self):
        return self.__sideup

    def set_amount(self, change):
    
        if change not in (-1, 1):
            raise ValueError("set_amount() must be +1 or -1")
        self.__amount += change
        if self.__amount < 0:
            self.__amount = 0

    def get_amount(self):
        return self.__amount
    
