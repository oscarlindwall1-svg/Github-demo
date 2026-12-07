import random

class Spelare:
    def __init__(self, HP, STR, LVL ):
        self.HP = HP
        self.STR = STR
        self.LVL = LVL
        self.inventory = []

    def visa_egenskaper(self):
        print("=========================")
        print(f"HP: {self.HP}")
        print(f"STR: {self.STR}")
        print(f"LVL: {self.LVL}")
        print(f"========================")

    def attackera(self, monster, chest):
        monster.hp -= vapen.attack_damage
        print(f"Du attackerar med {vapen.name}!")


# En klass med flera attribut
class Monster:
    def __init__(self, namn, hp, dmg):
        self.namn = namn
        self.hp = hp
        self.dmg = dmg

    def attackera(self, spelare):
        spelare.HP -=self.dmg
        print(f"{self.namn} attackerar dig!")


# En klass med både attribut och metod
class Hinder:
    def __init__(self, typ, kostnad):
        self.typ = typ
        self.kostnad = kostnad
    

   


class Chest: 
    def __init__(self):
        self.content = random.choice(["yxa", "svärd", "pistol",])
        

class Items: 
    def __init__(self, namn, attack_damage, defens_power):
        self.name = namn
        self.attack_damage = attack_damage
        self.defens_power = defens_power



