from classes import CardBuilder, Card, LCG
from typing import List

def deckCreation() -> list[Card]:
    deck: list[Card] = []
    ranks = {'A', 2, 3 , 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K'}
    suits = {'c', 'd', 'h', 's'}

    for rank in ranks:
        for suit in suits:
            card = CardBuilder().rank(rank).suit(suit).build()
            deck.append(card)
    return deck

def shuffleDeck(deck: list[Card]) -> None:
    rng = LCG()
    for i in range(len(deck) - 1, 0 ,-1):
        j = rng.next_int() % (i + 1)
        deck[i], deck[j] = deck[j], deck[i]



def main() -> None:
    deck = deckCreation()
    shuffleDeck(deck)

    print(deck)




if __name__ == "__main__":
    main()


