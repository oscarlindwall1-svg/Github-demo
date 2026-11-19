import random

import modul_classer

spelare = modul_classer.Spelare(1000, 200)


körs = True


while körs:
    val = input("Vad vill du göra? (1: egenskaper, 2: inventory, 3: välj dörr): ")


    if val == "1":
        pass
   
    elif val == "2":
        pass

    elif val == "3":
        def aktivera(self):
            print(f"järnspikar! Ett hinder ({self.typ}) drar {self.kostnad} hp")

        
        # Skapa objekten (instanserna)
        min_monster = modul_classer.Monster("Yeti", 100, 25)
        hinder = modul_classer.Hinder("Björnfälla", 15)

        annat_monster = modul_classer.Monster("Bigfoot", 90, 10)


        # Anropa metoden och uppdatera monsters attribut 
        hinder.aktivera()
        min_monster.hp -= hinder.kostnad
        print("hp kvar:", min_monster.hp)

        
        yxa = modul_classer.items("Yxa", 5, 0)
        svärd = modul_classer.items("Svärd", 10, 0)
        spelare.inventory.append(yxa)
       
       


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
