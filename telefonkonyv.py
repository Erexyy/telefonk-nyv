import os
os.system('cls')

FAJL="telefonkonyv.txt"
SEGEDLET="segedlet.txt"


def kereses():
    print()
    nev=input("Kit keresel?
    




def segedlet():
    print()
    try:
        f = open(SEGEDLET, "r", encoding="UTF-8")
        for sor in f:
            print(sor.rstrip())
            f.close()
    except FileNotFoundError:
        print("A segedlet.txt fájl nem található")


def main():
    valasztas = ""
    while valasztas != "4":
        menu()
        valasztas = input("Válassz menüpontot (1-5): ").strip()

        if valasztas == "1":
            listazas()
        elif valasztas == "2":
            uj_adat()
        elif valasztas == "3":
            kereses()
        elif valasztas == "4":
            print("ön kilépett a programból")
        elif valasztas == "5":
            segedlet()
        else:
            print("Hibás menüpont választás")











kereses()
segedlet()
main()