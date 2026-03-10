from ex0.CreatureCard import CreatureCard


def main() -> None:
    """Main entry point for Exercise 0"""
    print("=== DataDeck Card Foundation ===\n")
    print("Testing Abstract Base Class Design:\n")
    try:
        dragon = CreatureCard(
            name='Fire Dragon', cost=5, rarity='Legendary',
            attack=7, health=5
        )

        print("CreatureCard Info:")
        game_state = dragon.get_card_info()
        print(game_state)
        print()

        print("Playing Fire Dragon with 6 mana available:")
        print(f"Playable: {dragon.is_playable(6)}")
        game_state['available_mana'] = 6
        print(f"Play result: {dragon.play(game_state)}")
        print()

        goblin = CreatureCard(
            name='Goblin Warrior', cost=2, rarity='Common',
            attack=2, health=1
        )
        print("Fire Dragon attacks Goblin Warrior:")
        print(f"Attack result: {dragon.attack_target(goblin)}")
        print()

        print("Testing insufficient mana (3 available):")
        print(f"Playable: {dragon.is_playable(3)}")
        print()

        print("Abstract pattern successfully demonstrated!")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
