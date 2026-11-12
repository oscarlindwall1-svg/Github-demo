import random

spelare = {
            "namn": "Ragnar the viking",
            "poäng": 0,
            "liv": 5
        }

körs = True

while körs:
    val = input("Vad vill du göra? (1: egenskaper, 2: inventory, 3: välj dörr): ")

    if val == "1":
        #läs av värden från ordboken
        print("poäng:", spelare["poäng"])
        print("liv:", spelare["liv"])

        pass

    elif val == "2":
        

        pass

    elif val == "3":
        alternativ = ["Monster", "Fälla", "Kista"]
        händelse = random.choice(alternativ)
        print(händelse)

        pass


# try:
#     x = int(input("Skriv ett tal"))
#     tal = 1/x
#     print(tal)
# except ZeroDivisionError:
#     print("Du får inte ange 0")
# except ValueError:
#     print("Du måste ange ett heltal!")