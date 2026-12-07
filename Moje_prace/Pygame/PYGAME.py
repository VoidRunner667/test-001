import Moje_prace.Pygame.PYGAME as PYGAME

# Nastavení hry
SIRKA = 600
VYSKA = 400
RYCHLOST_FPS = 9


class HraHad:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Had (Snake) - Pygame")

        self.okno = pygame.display.set_mode((SIRKA, VYSKA))
        self.hodiny = pygame.time.Clock()
        self.bezi = True


def hlavni() -> None:
    hra = HraHad()


if __name__ == "__main__":
    hlavni()
    