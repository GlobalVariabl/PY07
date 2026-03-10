from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


def main() -> None:
    try:
        print("=== DataDeck Deck Builder ===\n")
        print("Building deck with different card types...")

        deck = Deck()
        dragon = CreatureCard(
            name='Fire Dragon',
            cost=5,
            rarity='Legendary',
            attack=7,
            health=5,
        )
        lightning = SpellCard(
            name='Lightning Bolt',
            cost=3,
            rarity='Common',
            effect_type='damage',
        )
        crystal = ArtifactCard(
            name='Mana Crystal',
            cost=2,
            rarity='Rare',
            durability=5,
            effect='+1 mana per turn',
        )

        deck.add_card(dragon)
        deck.add_card(lightning)
        deck.add_card(crystal)

        print(f"Deck stats: {deck.get_deck_stats()}")

        print("Drawing and playing cards:")
        game_state: dict = {'turn': 1, 'available_mana': 10}

        while len(deck) > 0:
            card = deck.draw_card()
            if card is None:
                break
            card_type = card.__class__.__name__.replace('Card', '')
            print(f"\nDrew: {card.name} ({card_type})")
            result = card.play(game_state)
            print(f"Play result: {result}")

        print("\nPolymorphism in action: Same interface,",
              "different card behaviors!")
    except Exception as e:
        print(e)


if __name__ == '__main__':
    main()
