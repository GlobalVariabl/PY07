from ex0.Card import Card


class SpellCard(Card):
    valid_effects = {'damage', 'heal', 'buff', 'debuff'}
    effect_descriptions = {
        'damage': 'Deal {cost} damage to target',
        'heal': 'Restore {cost} health',
        'buff': 'Grant +{cost} attack to ally',
        'debuff': 'Reduce enemy attack by {cost}',
    }

    def __init__(self, name: str, cost: int, rarity: str,
                 effect_type: str) -> None:
        super().__init__(name, cost, rarity)
        if effect_type not in SpellCard.valid_effects:
            raise ValueError(
                f"effect_type must be one of {SpellCard.valid_effects}."
            )
        self.effect_type = effect_type
        self.used = False

    def play(self, game_state: dict) -> dict:
        if self.is_playable(game_state["available_mana"]):
            self.used = True
            description = SpellCard.effect_descriptions[
                self.effect_type
                ].format(cost=self.cost)
            return {
                "card_played": self.name,
                "mana_used": self.cost,
                "effect": description,
            }
        else:
            return {
                    'card_played': self.name,
                    'error': 'Spell already consumed',
                }

    def resolve_effect(self, targets: list) -> dict:
        if self.effect_type in SpellCard.valid_effects:
            return {"name": self.name,
                    "effect": self.effect_type,
                    "targets": targets}
        else:
            raise ValueError(f"this effect type isn't in {self.name} capacity")
