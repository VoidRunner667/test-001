#Zadejte obsah levého kelímku: malinovka
# Zadejte obsah pravého kelímku: kofola

#Před výměnou: levy_kelimek='malinovka', pravy_kelimek='kofola'
#Po výměně:    levy_kelimek='kofola', pravy_kelimek='malinovka'
#V levém kelímku je nyní kofola a v pravém malinovka.

levy_kelimek = input("Zadejte obsah levého kelímku: ").strip()
pravy_kelimek = input("Zadejte obsah pravého kelímku: ").strip()

print(f"\nPřed výměnou: {levy_kelimek=}, {pravy_kelimek=}")

levy_kelimek, pravy_kelimek = pravy_kelimek, levy_kelimek
print(f"Po výměně: {levy_kelimek=}, {pravy_kelimek=}")
