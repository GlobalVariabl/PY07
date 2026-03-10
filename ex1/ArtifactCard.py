from ex0.Card import Card
from typing import Dict


class ArtifactCard (Card):
    def __init__(self, name: str, cost: int, rarity: str, durability: int,
                 effect: str):
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect

    def play(self, game_state: Dict) -> Dict:
        if self.is_playable(game_state["available_mana"]):
            return {
                'card_played': self.name,
                'mana_used': self.cost,
                'effect': f'Permanent: {self.effect}',
            }
        else:
            return {
                'card_played': self.name,
                'error': 'Not enough mana',
            }

    def activate_ability(self) -> Dict:
        if self.durability > 0:
            self.durability -= 1
            return {"effect": f"{self.effect} is applied !!"}
        else:
            return {"effect": f"{self.effect} is destroyed !!"}
