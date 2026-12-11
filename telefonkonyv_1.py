ADATFAJL = "telefonkonyv.txt"
SEGEDLET = "segedlet.txt"

def adatok_beolvasasa():
    adatok = []
    try:
        with open (ADATFAJL, "r", encoding = "utf-8") as fajl:
            fejlec = fajl.readline() #Fejléc átugrása
            for sor in fajl:
                sor = sor.strip() #Sorvégi újsor levágása
                if sor:
                    reszek = sor.split(";")
                    if len(reszek)==3:
                        adatok.append(reszek)
    except FileNotFoundError:
        pass 
    return adatok

def telefonkonyv_listazasa():
    adatok = adatok_beolvasasa()
    if len(adatok) == 0:
        print("A telefonkönyv üres.")
    else:
        for adat in adatok:
            print(f"{adat[0]} - {adat[1]} - {adat[2]}")

def uj_adat_bevitele():
    adatok = adatok_beolvasasa()

    nev = input("Név: ")
    for adat in adatok:
        if adat[0].lower() == nev.lower():
            print("Ez a név már szerepel a telefonkönyvben.")
            return
    telefonszam = input("Telefonszám: ")
    email = input("E-mail cím: ")

    with open(ADATFAJL, "a", encoding ="utf-8") as fajl:
        # Ha a fájl üres volt akkor kiírjuk a fejlécet.
        if len(adatok) == 0:
            fajl.write("Név; Telefonszám; E-mail\n")
        fajl.write(f"{nev}; {telefonszam}; {email}\n")
    print("Az adatok elmentésre kerültek.")

def nev_szerinti_kereses():
    keresett_nev = input("Keresett név: ")
    adatok = adatok_beolvasasa()

    for adat in adatok:
        if adat[0].lower() == keresett_nev.lower():
            print("Név:", adat[0])
            print("Telefonszám:", adat[1])
            print("E-mail cím:", adat[2])
            return
    print("Ilyen név nem található a telefonkönyvben.")

def kilepes():
    print("Kiléptél a programból.")

def segedlet_megjelenitese():
    try:
        with open(SEGEDLET, "r", encoding = "utf-8") as fajl:
            print(fajl.read())
    except FileNotFoundError:
        print("A segedlet.txt fájl nem található meg.")

def menu():
    print("\nTelefonkönyv")
    print("1. Telefonkönyv listázása")
    print("2. Új adat bevitele")
    print("3. Keresés név szerint")
    print("4. Kilépés")
    print("5. Segédlet")

futas = True
while futas:
    menu()
    valasztas = input("Válassz ki egy menüpontot: ")

    if valasztas == "1":
        telefonkonyv_listazasa()
    elif valasztas == "2":
        uj_adat_bevitele()
    elif valasztas == "3":
        nev_szerinti_kereses()
    elif valasztas == "4":
        kilepes()
        futas = False
    elif valasztas == "5":
        segedlet_megjelenitese()
    else:
        print("Nincs ilyen menüpont.")

#Főeljárás
adatok_beolvasasa()
telefonkonyv_listazasa()
uj_adat_bevitele()
nev_szerinti_kereses()
kilepes()
segedlet_megjelenitese()