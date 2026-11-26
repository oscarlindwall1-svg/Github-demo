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


# En klass med flera attribut
class Monster:
    def __init__(self, namn, hp, dmg):
        self.namn = namn
        self.hp = hp
        self.dmg = dmg


# En klass med både attribut och metod
class Hinder:
    def __init__(self, typ, kostnad):
        self.typ = typ
        self.kostnad = kostnad

    def aktivera(self):
        pass


class Chest: 
    def __init__(self):
        self.content = random.choice(["yxa", "svärd", "hjälm",])
        

class Items: 
    def __init__(self, namn, attack_damage, defens_power):
        self.name = namn
        self.attack_damage = attack_damage
        self.defens_power = defens_power



