import random

import modul_classer

spelare = modul_classer.Spelare(1000, 200, 10)

körs = True

while körs:
    val = input("Vad vill du göra? (1: egenskaper, 2: inventory, 3: välj dörr, 4: spara spel): ")

    if val == "1":

        spelare.visa_egenskaper()

        pass
   
    elif val == "2":

        print("I spelarens iventory ligger nu:", spelare.inventory)

        pass

    elif val == "3":
        händelse = random.choice(["hinder", "monster", "chest"])

        if händelse == "hinder":
            print(f"järnspikar! Ett hinder  drar  hp")
            #mer kod som gör skada på spelaren
            hinder = modul_classer.Hinder("Björnfälla", 150)
           
            spelare.HP = spelare.HP - hinder.kostnad
        elif händelse == "monster":
            #kod om det är ett monster i rummet
            min_monster = modul_classer.Monster("Yeti", 100, 25)
            annat_monster = modul_classer.Monster("Bigfoot", 90, 10)


            #Anropa metoden och uppdatera monsters attribut 
            hinder.aktivera() 

            min_monster.hp = min_monster.hp - 1 # skada med händerna
            print("hp kvar:", min_monster.hp)
        elif händelse == "chest":
            #kod om det är en kista
            yxa = modul_classer.Items("Yxa", 5, 0)
            svärd = modul_classer.Items("Svärd", 10, 0)

            chest = modul_classer.Chest()
            print(chest.content)

            spelare.inventory.append(chest.content)       
            for item in spelare.inventory:
                print(item.name)
        
        #Skapa objekten (instanserna)

    elif val == 4:
        print("Tack för du har spelat")
        break
        