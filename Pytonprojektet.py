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
            #mer kod som gör skada på spelaren
            hinder = modul_classer.Hinder("Björnfälla", 150)
            print(f"järnspikar! Ett hinder drar {hinder.kostnad} hp")
           
            spelare.HP = spelare.HP - hinder.kostnad
        elif händelse == "monster":
            #kod om det är ett monster i rummet
            min_monster = modul_classer.Monster("Yeti", 100, 25)
            annat_monster = modul_classer.Monster("Bigfoot", 90, 10) #det står hp kvar: 100. det ska stå biggfoots hp 90 och skada 10
            alla_monster = [min_monster, annat_monster]
            random_monster = random.choice(alla_monster)

            #Fajt mot random_monster
            print(f"Du slåss mot {random_monster.namn}!")

            random_monster.hp = random_monster.hp - 10 # skada med händerna
            print("hp kvar:", min_monster.hp)
        elif händelse == "chest":
            #kod om det är en kista
            yxa = modul_classer.Items("Yxa", 50, 0)
            svärd = modul_classer.Items("Svärd", 70, 0)
            pistol = modul_classer.Items("pistol", 500, 0)

            chest = modul_classer.Chest()
            print(chest.content)

            spelare.inventory.append(chest.content)       
            for item in spelare.inventory:
                print(item)
        
        #Skapa objekten (instanserna)

    elif val == 4:
        print("Tack för du har spelat")
        break
        