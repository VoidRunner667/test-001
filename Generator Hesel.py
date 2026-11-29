import random
import string

# Funkce pro vytvoření bezpečného hesla podle zadané délky
def vygenerovat_heslo(delka):
    # Definice sad znaků pomocí knihovny string
    male_pismena = string.ascii_lowercase      # a-z
    velke_pismena = string.ascii_uppercase     # A-Z
    cisla = string.digits                      # 0-9
    specialni_znaky = string.punctuation       # !@#$%^&* apod.

    # Zajištění, že heslo bude obsahovat od každého typu alespoň jeden znak
    povinne_znaky = [
        random.choice(male_pismena),
        random.choice(velke_pismena),
        random.choice(cisla),
        random.choice(specialni_znaky)
    ]

    # Spojení všech znaků dohromady pro doplnění zbytku hesla
    vsechny_znaky = male_pismena + velke_pismena + cisla + specialni_znaky
    
    # Výpočet, kolik znaků ještě chybí do požadované délky
    zbytek_delky = delka - len(povinne_znaky)
    
    # Náhodný výběr zbývajících znaků pomocí cyklu v seznamu (list comprehension)
    zbytek_hesla = [random.choice(vsechny_znaky) for _ in range(zbytek_delky)]

    # Spojení povinných a zbývajících znaků do jednoho seznamu
    celkovy_seznam = povinne_znaky + zbytek_hesla
    
    # Náhodné zamíchání pořadí znaků v seznamu, aby nebylo předvídatelné
    random.shuffle(celkovy_seznam)

    # Spojení znaků ze seznamu do výsledného textového řetězce
    return "".join(celkovy_seznam)

# Hlavní část programu (uživatelské rozhraní v konzoli)
def main():
    print("--- GENERÁTOR NÁHODNÝCH HESEL ---")
    
    # Smyčka zajišťuje, že se program zeptá znovu, pokud uživatel zadá nesmysl
    while True:
        # Blok try-except chrání program před pádem při zadání textu místo čísla
        try:
            delka = int(input("Zadej požadovanou délku hesla (minimálně 8): "))
            
            # Podmínka kontroluje minimální bezpečnou délku hesla
            if delka < 4:
                print("Chyba: Heslo musí mít alespoň 4 znaky. Zkus to znovu.")
            else:
                # Zavolání funkce pro vygenerování hesla a výpis výsledku
                nove_heslo = vygenerovat_heslo(delka)
                print(f"\nTvé vygenerované heslo je: {nove_heslo}")
                break  # Ukončení smyčky po úspěšném vygenerování
                
        except ValueError:
            print("Chyba: Musíš zadat celé číslo!")

# Spuštění hlavního programu
vygenerovat_heslo = main()