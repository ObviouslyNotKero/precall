#classes.py

from dataclasses import dataclass, field
import time

@dataclass
class Card:
    rank: str
    suit: str
    face_up: bool = False

@dataclass
class Player:
    player_id: int
    hand: list[Card] = field(default_factory = list)
    stackValue: float = 0.00

class LCG: #random number generator
    def __init__(self, seed: int | None = None):
        if seed is None:
            seed = int(time.time() * 1000)
        self.state = seed
        self.a = 1664525
        self.c = 1013904223
        self.m = 2**32

    def next_int(self, bound: int | None = None) -> int:
        self.state = (self.a * self.state + self.c) % self.m
        return self.state if bound is None else self.state % bound

@dataclass
class Deck:
    drawPile: list[Card] = field(default_factory = list)
    discardPile: list[Card] = field(default_factory = list)
    rng: LCG = field(default_factory = LCG)

    def shuffle(self) -> None:
        for i in range(len(self.cards) - 1, 0 , -1):
            j = self.rng.next_int(1 + i)
            self.cards[i], self.cards[j] = self.cards[j], self.cards[i]

class CardBuilder:
    def __init__(self):
        self._rank = None
        self._suit = None
        self._face_up = False

    def rank(self, rank: str) -> "CardBuilder":
        self._rank = rank
        return self

    def suit(self, suit: str) -> "CardBuilder":
        self._suit = suit
        return self
    
    def face_up(self, face_up: bool = True) -> "CardBuilder":
        self._face_up = face_up
        return self

    def build(self) -> Card:
        if self._rank is None or self._suit is None:
            raise ValueError("rank and suit must be set")

        return Card(
            rank = self._rank,
            suit = self._suit,
            face_up = self._face_up,
        )


