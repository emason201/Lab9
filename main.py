"""
Coin Game
Ethan Mason
10/22/25
This code will create a coin game in which two players flip a coin,
if both coins are the same face then Player 1 will recieve both coins,
if they land on different faces then Player 2 will recieve both coins.
"""
from coin import Coin

def main():
    player1 = Coin()
    player2 = Coin()

    play = input("Do you want to play? (y/n): ").lower()

    while play == "y":
        player1.toss()
        player2.toss()

        print("\nPlayer 1:", player1.get_sideup())
        print("Player 2:", player2.get_sideup())

        if player1.get_sideup() == player2.get_sideup():
            print("Coins match! Player 1 gets 1 coin from Player 2.")
            player1.set_amount(+1)
            player2.set_amount(-1)
        else:
            print("Coins don't match! Player 2 gets 1 coin from Player 1.")
            player1.set_amount(-1)
            player2.set_amount(+1)

        print("Player 1 coins:", player1.get_amount())
        print("Player 2 coins:", player2.get_amount())

        if player1.get_amount() == 0 or player2.get_amount() == 0:
            print("\nA player has run out of coins — game over.")
            break

        play = input("\nPlay again? (y/n): ")

    print("\nFinal Results:")
    print("Player 1 coins:", player1.get_amount())
    print("Player 2 coins:", player2.get_amount())

    if player1.get_amount() > player2.get_amount():
        print("Player 1 wins!")
    else:
        print("Player 2 wins!")
main()
