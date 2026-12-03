import sys
from bootless.enemy import enemy
from bootless.player import player
import random

def main() -> None:
    args = sys.argv

    print(args)

    if not validate_args(args):
        print("Usage: uv run bootless start")

    levels = [
        "You wake up in a cave!\nYou walk out to see monsters swarming the place.\nOne of them sees you!",
        "You escape before more appear.\nAfter walking for hours, you make your way to an abandoned park!\nThere a vile ogre sees you.",
        "You kill the ogre, and hear the battle cries of its minions.\nYou quickly make your way out of the area",
        "Before you could escape the park, hordes of goblins spawn out from within the forest\nCoveting your escape, you may only fight!",
    ]

    current_level = 0
    is_boss = False

    player_object = player.Player(100, "Survivor")

    while True:
        print(levels[current_level])

        if current_level == 3:
            is_boss = True

        enemy_object = enemy.Enemy(100, is_boss)

        while enemy_object.health > 0:

            if player_object.health <= 0:
                break

            print("Enemy attacks!")
            if random.randint(0,1) == 1:
                player_object.take_damage()
                print("You lost health!")
            else:
                print("Enemy missed!")

            print(f"Enemy health is at {enemy_object.health}")

            input("Survivor attacks! (Press enter to attack)")
            if random.randint(0,1) == 1:
                enemy_object.take_damage()
                print("Enemy lost health!")
            else:
                print("You missed!")

            print(f"Your health is at {player_object.health}")

        if player_object.health == 0:
            print("You died!")
            break

        current_level += 1




def validate_args(argument: list[str]):
    return len(argument) == 2 and argument[1].strip().lower() == "start"

if __name__ == "__main__":
    main()