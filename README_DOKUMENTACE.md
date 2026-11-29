# Generátor náhodných hesel

Konzolová aplikace v jazyce Python, která uživateli bezpečně vygeneruje náhodné heslo o zvolené délce.

## Hlavní funkce
* **Zaručená komplexnost:** Každé vygenerované heslo obsahuje minimálně jedno malé písmeno, jedno velké písmeno, jednu číslici a jeden speciální znak.
* **Validace vstupu:** Program kontroluje minimální délku hesla (alespoň 4 znaky) a brání pádu aplikace, pokud uživatel místo čísla zadá text.
* **Náhodné promíchání:** Pořadí znaků je vždy náhodně zamícháno, aby struktura hesla nebyla předvídatelná.

## Požadavky a spuštění
1. Nainstalovaný **Python 3** (nevyžaduje instalaci žádných externích knihoven, využívá pouze vestavěné moduly `random` a `string`).
2. Otevři terminál ve složce s projektem a spusť:
   ```bash
   python generator_hesel.py

---

### 2. Soubor `generator_projekt.md`
*(Slouží pro AI a systém k vyhodnocení cíle a postupu tvého projektu)*

```markdown
# Projektová dokumentace: Generátor hesel

## Cíl projektu
Cílem tohoto projektu je vytvořit spolehlivý a bezpečný generátor náhodných hesel v jazyce Python. Projekt demonstruje schopnost rozdělit kód do přehledných funkcí, pracovat se seznamy a ošetřit uživatelské chyby při zadávání dat.

## Použité technologie a principy
* **Moduly `random` a `string`:** Využití předdefinovaných znakových sad (`ascii_lowercase`, `ascii_uppercase`, `digits`, `punctuation`) a funkcí `choice()` a `shuffle()` pro náhodný výběr a promíchání.
* **Práce se seznamy (Listy):** Skládání povinných a doplňkových znaků pomocí *list comprehension* a následný převod na řetězec metodou `.join()`.
* **Ošetření výjimek (`try / except`):** Zachycení chyby `ValueError` v nekonečné smyčce `while True`, díky čemuž program nespadne při neplatném vstupu, ale vyzve uživatele k opakování.
* **Struktura programu:** Oddělení samotné výpočetní logiky (`vygenerovat_heslo`) od uživatelského rozhraní v konzoli (`main`).

## Struktura repozitáře
* `generator_hesel.py` – Hlavní spustitelný soubor se zdrojovým kódem a komentáři.
* `README.md` – Základní popis projektu a návod ke spuštění.
* `generator_projekt.md` – Podrobná dokumentace cílů a technického řešení.