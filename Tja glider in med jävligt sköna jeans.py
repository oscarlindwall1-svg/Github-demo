
import random


class Item:
    def __init__(self, name, strength_bonus):
        self.name = name
        self.strength_bonus = strength_bonus


class Player:
    def __init__(self):
        self.strength = 5
        self.hp = 10
        self.inventory = []
        self.level = 1

    def total_strength(self):
        total = self.strength
        for item in self.inventory:
            total += item.strength_bonus
        return total

    def show_stats(self):
        print("\n--- DINA EGENSKAPER ---")
        print("HP:", self.hp)
        print("STR:", self.strength)
        print("Total STR med föremål:", self.total_strength())
        print("LVL:", self.level)

    def show_inventory(self):
        print("\n--- INVENTORY ---")
        if len(self.inventory) == 0:
            print("Din ryggsäck är tom.")
        else:
            for i, item in enumerate(self.inventory):
                print(f"{i + 1}. {item.name} (+{item.strength_bonus} STR)")

    def add_item(self, item):
        if len(self.inventory) < 5:
            self.inventory.append(item)
            print(item.name, "lades till i din ryggsäck!")
        else:
            print("\nDin ryggsäck är full!")
            self.show_inventory()

            while True:
                choice = input("Välj 1-5 för att byta föremål eller 0 för att behålla dina saker: ")

                if choice in ["0", "1", "2", "3", "4", "5"]:
                    choice = int(choice)

                    if choice == 0:
                        print("Du lämnade föremålet.")
                    else:
                        old_item = self.inventory[choice - 1]
                        self.inventory[choice - 1] = item
                        print("Du bytte", old_item.name, "mot", item.name)
                    break
                else:
                    print("Ogiltigt val. Försök igen.")


def monster_room(player):
    monster_strength = random.randint(1, 15)
    player_strength = player.total_strength()

    print("\nEtt monster dyker upp!")
    print("Monstrets STR:", monster_strength)
    print("Din totala STR:", player_strength)

    if monster_strength > player_strength:
        player.hp -= 1
        print("Monstret vann! Du förlorade 1 HP.")

    elif player_strength > monster_strength:
        player.level += 1
        print("Du vann! Monstret flydde.")
        print("Du gick upp till level", player.level)

    else:
        print("Ni är lika starka! Ingenting händer.")


def chest_room(player):
    names = ["Svärd", "Yxa", "Sköld", "Magisk ring", "Hjälm", "Pilbåge"]
    name = random.choice(names)
    bonus = random.randint(1, 5)

    item = Item(name, bonus)

    print("\nDu hittade en kista!")
    print("Kistan innehåller:", item.name)
    print("STR-bonus:", item.strength_bonus)

    player.add_item(item)


def trap_room(player):
    damage = random.randint(1, 3)
    player.hp -= damage

    print("\nDu gick i en fälla!")
    print("Du förlorade", damage, "HP.")
    print("Du har", max(0, player.hp), "HP kvar.")


def main():
    player = Player()

    print("================================")
    print("       ÄVENTYRSSPELET")
    print("================================")
    print("Du ska utforska rum och nå level 10!")
    print("Akta dig för monster och fällor.")

    while player.hp > 0 and player.level < 10:
        print("\n------ HUVUDMENY ------")
        print("1. Visa egenskaper")
        print("2. Visa inventory")
        print("3. Gå framåt")
        print("4. Gå höger")
        print("5. Gå vänster")

        choice = input("Vad vill du göra? ")

        if choice == "1":
            player.show_stats()

        elif choice == "2":
            player.show_inventory()

        elif choice in ["3", "4", "5"]:
            if choice == "3":
                print("\nDu går framåt...")
            elif choice == "4":
                print("\nDu går åt höger...")
            else:
                print("\nDu går åt vänster...")

            room = random.choice(["monster", "chest", "trap"])

            if room == "monster":
                monster_room(player)
            elif room == "chest":
                chest_room(player)
            else:
                trap_room(player)

        else:
            print("Ogiltigt val! Välj ett nummer mellan 1 och 5.")

    print("\n==========================")
    if player.hp <= 0:
        print("GAME OVER!")
        print("Du fick slut på HP.")
    else:
        print("GRATTIS! DU VANN!")
        print("Du nådde level 10!")

    print("==========================")


main()
