import random

class Spelare:
    def __init__(self, HP, STR, LVL ):
        self.HP = HP
        self.STR = STR
        self.


user = Spelare(1000, 200, )

spelare = {
            "namn": "Ragnar the viking",
            "poäng": 0,
            "liv": 5
        }

körs = True

while körs:
    val = input("Vad vill du göra? (1: egenskaper, 2: inventory, 3: välj dörr): ")

    if val == "1":
        pass
    
    elif val == "2":
        pass

    elif val == "3":
        pass

# En klass med flera attribut
class Monster:
    def __init__(self, namn, hp, dmg):
        self.namn = namn
        self.hp = hp
        self.dmg = dmg

# En klass med både attrinut och metod
class Hinder:
    def __init__(self, typ, kostnad):
        self.typ = typ
        self.konstnad = kostnad

def aktivera(self):
    print(f"järnspikar! Ett hinder ({self.typ}) drar {self.kostnad} hp")

# Skapa objekten (instanserna)
min_monster = Monster("stats", 100, 25)
hinder = Hinder("Björnfälla", 15)

# Anropa metoden och uppdatera monsters attribut
hinder.aktivera()
min_monster.hp -= hinder.kostnad
print("hp kvar:", min_monster.hp)



class Chest: 
    def __init__(self):
        self.content = random.choice(["yxa", "svärd", "hjälm", "svärd"])
        

class items: 
    def __init__(self, namn, attack_damage, defens_power):
        self.name = namn
        self.attack_damage = attack_damage
        self.defens_power = defens_power

yxa = items("Yxa", "5")
svärd = items("Svärd", "10")
inventory = []
inventory.append()
        
        

# class Bil: 
#     def __init__(self, make, hp, year):
#         self.make = make
#         self.hp = hp
#         self.year = year

#     def print_info(self):
#         print(f"Det här är en {self.make} med {self.hp} hästkrafter")

# lambo = Bil("Lamborghini", 1000, 2024)

kista = Chest()

print(kista.content)