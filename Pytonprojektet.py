import random

import modul_classer

spelare = modul_classer.Spelare(1000, 200, 10)

körs = True

while körs:
    val = input("Vad vill du göra? (1: egenskaper, 2: inventory, 3: välj dörr): ")

    if val == "1":

        spelare.visa_egenskaper()

        pass
   
    elif val == "2":

        print("I spelarens iventory ligger nu:", spelare.inventory)

        pass

    elif val == "3":

        print(f"järnspikar! Ett hinder  drar  hp")

        
        #Skapa objekten (instanserna)


        min_monster = modul_classer.Monster("Yeti", 100, 25)
        hinder = modul_classer.Hinder("Björnfälla", 15)
        annat_monster = modul_classer.Monster("Bigfoot", 90, 10)


        #Anropa metoden och uppdatera monsters attribut 
        hinder.aktivera() 

        min_monster.hp -= kostnad
        print("hp kvar:", min_monster.hp)

        
        yxa = modul_classer.items("Yxa", 5, 0)
        svärd = modul_classer.items("Svärd", 10, 0)

        kista = modul_classer.Chest()
        print(kista.content.name)

        spelare.inventory.append(kista.content)       
        for item in spelare.inventory:
            print(self.name)

    elif val == 4:
        print("Tack för du har spelat")
        break