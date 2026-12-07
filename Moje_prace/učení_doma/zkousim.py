# Pevně zadané přihlašovací údaje (v reálné aplikaci by byly v databázi)
SPRAVNE_JMENO = "admin"
SPRAVNE_HESLO = "heslo123"

# Počítadlo pokusů
pokusy = 3

while pokusy > 0:
    uzivatelske_jmeno = input ("Zadej uživatelské jméno: ")
    heslo = input("Zadej heslo: ")

    if uzivatelske_jmeno == SPRAVNE_JMENO and heslo == SPRAVNE_HESLO:
        print("Přihlášení úspěšné!")
        break
    else:
        pokusy -= 1
        print(f"Neplatné přihlašovací údaje. Zbývá pokusů: {pokusy}")

if pokusy == 0:
    print("Přístup odepřen. Vyčerpal/a jsi všechny pokusy.")
