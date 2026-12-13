import pygame

# Nastavení hry
SIRKA = 600
VYSKA = 400
RYCHLOST_FPS = 9  # Počet kroků za sekundu (vyšší = rychlejší)

BARVA_POZADI = (30, 30, 46)


class HraHad:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Had (Snake) - Pygame")

        self.okno = pygame.display.set_mode((SIRKA, VYSKA))
        self.hodiny = pygame.time.Clock()
        self.bezi = True

    def zpracuj_udalosti(self) -> None:
        """Zpracuje vstupy z klávesnice a zavření okna."""
        for udalost in pygame.event.get():
            if udalost.type == pygame.QUIT:
                self.bezi = False
            elif udalost.type == pygame.KEYDOWN:
                if udalost.key == pygame.K_ESCAPE:
                    self.bezi = False

    def vykresli(self) -> None:
        """Vykreslí herní plochu."""
        self.okno.fill(BARVA_POZADI)
        pygame.display.flip()

    def spust(self) -> None:
        """Hlavní herní smyčka."""
        while self.bezi:
            self.zpracuj_udalosti()
            self.vykresli()
            self.hodiny.tick(RYCHLOST_FPS)

        pygame.quit()


def hlavni() -> None:
    hra = HraHad()
    hra.spust()


if __name__ == "__main__":
    hlavni()