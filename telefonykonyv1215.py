import os
os.system('cls')

FAJL="telefonkonyv.txt"
SEGEDLET="segedlet.txt"


def menu():
    print ()
    print("Telefonkönyv")
    print("-------------------------------")
    print("1. Telefonkönyv kilistázása")
    print("2. Új adat bevitele")
    print("3. Keresés név szerint")
    print("4. Kilépés a telefonkönyvből")
    print("5. Segédlet")
    print()

    
def beolvas():
    adatok = []
    fajl = open(FAJL, "r", encoding="utf-8")
    for sor in fajl:
        sor = sor.strip()
        if sor != "":

            adatok.append(sor.split(";"))
        fajl.close()
        return adatok


def listazas():
    adatok = beolvas()
    print()
    print("Telefonkönyv tartalma")
    print("------------------------")
    if len(adatok) == 0:
        print("A telefonkönyv tartalma üres.")
    else:
        for sor in adatok:
            print(sor[0].ljust(20) + sor[1].ljust(15) + sor[2])

def ujadat():
    print()
    print("Új adat bevitele")
    print('----------------------------------')
    nev = input("Név: ").strip
    if nev =="":
        print("A név nem lehet üres")
        return
    
    adatok = beolvas()
    van_ilyen = False
    for sor in adatok:
        if sor[0].lower() == nev.lower():
            van_ilyen = True
                    
    if van_ilyen:
        print("Ilyen név már van a telefonkönyvben")
    else:
        telefon =input("Telefonszám:   ").strip()
        email =input("Email:   ").strip()
        fajl = open(FAJL, "a", encoding="utf-8")
        fajl.write(nev + ";" + telefon + ";" + email + "\n")
        fajl.close
        print("Az adat mentése megtörtént")





def kereses():
    print()
    nev=input("Kit keresel?")
    print('----------------------------------')
    nev = input("Keresett név:").strip()

    adatok = beolvas()
    talalt = False    
    for sor in adatok:
        if sor[0].lower() == nev.lower():
            print("Név: ")
    + sor [0]
    print("Telefonszám:    ")
    + sor [1]
    print("Email:   ")
    + sor [2]
    talalt = True
    if talalt == False:
        print("Nincs ilyen kontakt a telefonkönyvben")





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
            ujadat()
        elif valasztas == "3":
            kereses()
        elif valasztas == "4":
            print("ön kilépett a programból")
        elif valasztas == "5":
            segedlet()
        else:
            print("Hibás menüpont választás")








menu()
ujadat()
listazas()
kereses()
segedlet()
main()
beolvas()