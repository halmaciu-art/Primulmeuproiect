import random


def main():
    numar_secret = random.randint(1, 100)
    incercari = 0

    print("Bun venit la «Ghicește numărul»!")
    print("M-am gândit la un număr între 1 și 100. Tastează «q» pentru a ieși.")

    while True:
        raspuns = input("Alege un număr: ").strip()

        if raspuns.lower() == "q":
            print(f"Joc încheiat. Numărul era {numar_secret}.")
            break

        try:
            alegere = int(raspuns)
        except ValueError:
            print("Te rog să introduci un număr întreg sau «q» pentru ieșire.")
            continue

        if not 1 <= alegere <= 100:
            print("Numărul trebuie să fie între 1 și 100.")
            continue

        incercari += 1

        if alegere < numar_secret:
            print("Prea mic! Mai încearcă.")
        elif alegere > numar_secret:
            print("Prea mare! Mai încearcă.")
        else:
            print(f"Bravo! Ai ghicit numărul în {incercari} încercări.")
            break


if __name__ == "__main__":
    main()
