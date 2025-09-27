def area_quadrato(lato):
    return lato ** 2
def area_rettangolo(base, altezza):
    return base * altezza
def area_cerchio(raggio):
    pi = 3.14159
    return pi * (raggio ** 2)
def area_triangolo(base, altezza):
    return (base * altezza) / 2

if __name__ == "__main__":
    while True:

        print("\nCalcolo dell'area di figure geometriche")
        print("1. Quadrato")
        print("2. Rettangolo")
        print("3. Cerchio")
        print("4. Triangolo")
        print("5. Esci")

        scelta = input("Scegli una figura per calcolare l'area (1-5): ")

        if scelta == '1':

            lato_quadrato = float(input("Inserisci il lato del quadrato: "))
            print("Area del quadrato:", area_quadrato(lato_quadrato))

        elif scelta == '2':

            base_rettangolo = float(input("Inserisci la base del rettangolo: "))
            altezza_rettangolo = float(input("Inserisci l'altezza del rettangolo: "))
            print("Area del rettangolo:", area_rettangolo(base_rettangolo, altezza_rettangolo))

        elif scelta == '3':

            raggio_cerchio = float(input("Inserisci il raggio del cerchio: "))
            print("Area del cerchio:", area_cerchio(raggio_cerchio))

        elif scelta == '4':

            base_triangolo = float(input("Inserisci la base del triangolo: "))
            altezza_triangolo = float(input("Inserisci l'altezza del triangolo: "))
            print("Area del triangolo:", area_triangolo(base_triangolo, altezza_triangolo))

        elif scelta == '5':

            print("Grazie per aver usato il programma. Arrivederci!")
            break

        else:
            print("Scelta non valida. Per favore, inserisci un numero tra 1 e 5.")
