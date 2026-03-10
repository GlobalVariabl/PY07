from ex0.Card import Card
from typing import Dict


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, attack: int,
                 health: int) -> None:
        super().__init__(name, cost, rarity)
        if not isinstance(attack, int) or attack <= 0:
            raise ValueError("Attack must be a positive integer")
        if not isinstance(health, int) or health <= 0:
            raise ValueError("Health must be a positive integer")
        if cost <= 0:
            raise ValueError("Cost must be a positive ")
        self.attack = attack
        self.health = health
        self.type = "Creature"

    def play(self, game_state: dict) -> Dict:
        if not self.is_playable(game_state.get("available_mana", 0)):
            return {"error": "Not enough mana"}
        return {
            "card_played": self.name,
            "mana_used": self.cost,
            "effect": "Creature summoned to battlefield"
        }

    def attack_target(self, target: dict) -> Dict:
        if not isinstance(target, CreatureCard):
            raise TypeError("Target must be a CreatureCard")
        damage = self.attack
        target.health -= damage
        return {
            "attacker": self.name,
            "target": target.name,
            "damage_dealt": damage,
            "combat_resolved": True
        }

    def get_card_info(self) -> Dict:
        info = super().get_card_info()
        info.update({"type": self.type, "attack": self.attack,
                     "health": self.health})
        return info
