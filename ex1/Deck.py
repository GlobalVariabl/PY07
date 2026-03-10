from ex0.Card import Card
from typing import List
import random


class Deck:
    def __init__(self) -> None:
        self.cards: List[Card] = []

    def add_card(self, card: Card) -> None:
        if card.__class__.__name__ not in ["SpellCard", "CreatureCard",
                                           "ArtifactCard"]:
            raise TypeError("Only Card instances can be added.")
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        try:
            for card in self.cards[:]:
                if card.name == card_name:
                    self.cards.remove(card)
                    return True
            return False
        except Exception:
            return False

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        if not self.cards:
            return None
        return self.cards.pop(0)

    def get_deck_stats(self) -> dict:
        total = len(self.cards)
        creatures = sum(
            1 for c_name in self.cards
            if c_name.__class__.__name__ == "CreatureCard"
        )
        spells = sum(
            1 for c_name in self.cards
            if c_name.__class__.__name__ == "SpellCard"
        )
        artifacts = sum(
            1 for c_name in self.cards
            if c_name.__class__.__name__ == "ArtifactCard"
        )
        avg_cost = (
            round(sum(c.cost for c in self.cards) / total, 1)
            if total > 0 else 0.0
        )

        return {
            'total_cards': total,
            'creatures': creatures,
            'spells': spells,
            'artifacts': artifacts,
            'avg_cost': avg_cost,
        }

    def __len__(self) -> int:
        return len(self.cards)
