import pygame as pg
import random

pg.init()

class Spiller:
    def __init__(self, posx, posy, bredde, høyde, fart, vindu, farge):
        self._posx = posx
        self._posy = posy
        self._bredde = bredde
        self._høyde = høyde
        self._fart = fart
        self._vindu = vindu
        self._farge = farge
        self._y_fart = 0
        self._på_bakken = True

    def tegn(self):
        """Tegner spilleren på skjermen"""
        pg.draw.rect(self._vindu,self._farge,(self._posx, self._posy, self._bredde, self._høyde))

    def hopp(self):
        """Spilleren får lov til å hoppe hvis den står på bakken"""
        if self._på_bakken and self._fart != 0:
            self._y_fart = -15 #gir spillern fart oppover
            self._på_bakken = False

    def flytt(self):
        """Flytter spilleren i spillet"""
        if self._fart != 0:
            self._y_fart +=1 #tyngdekraft
            self._posy += self._y_fart

        #sjekk om spilleren treffer bakken
        if self._posy >= self._vindu.get_height() - self._høyde:
            self._posy = self._vindu.get_height() - self._høyde
            self._y_fart = 0
            self._på_bakken = True

    def sjekk_kollisjon(self, hindring):
        """Sjekker kollisjon mellom spiller og hindring."""
        spiller_rektangel = pg.Rect(self._posx, self._posy, self._bredde, self._høyde)
        hindring_rektangel = pg.Rect(hindring._posx, hindring._posy, hindring._bredde, hindring._høyde)

        if spiller_rektangel.colliderect(hindring_rektangel):
            self._fart = 0  #game over

    def restart(self):
        """Starter spillet på nytt"""
        self._posx = 100
        self._posy = 300
        self._y_fart = 0
        self._fart = 5
        self._på_bakken = True


class Hindring:
    def __init__(self, posx, posy, bredde, høyde, fart, vindu, farge):
        self._posx = posx
        self._posy = posy
        self._bredde = bredde
        self._høyde = høyde
        self._fart = fart
        self._vindu = vindu
        self._farge = farge

    def tegn(self):
        """Tegner hindringen."""
        pg.draw.rect(self._vindu,self._farge,(self._posx, self._posy, self._bredde, self._høyde))

    def flytt(self):
        """Flytter hindringen mot venstre"""
        self._posx -= self._fart


        if self._posx < -self._bredde:  #hvis hindringen går ut av skjermen flytter den tilbake
            self._posx = self._vindu.get_width() + random.randint(100, 300)

    def restart(self):
        """Flytter hindringen tilbake til startposisjon"""
        self._posx = self._vindu.get_width() + 200


VINDU_BREDDE = 500
VINDU_HØYDE = 500
vindu = pg.display.set_mode((VINDU_BREDDE, VINDU_HØYDE)) #lager spillvindu
pg.display.set_caption("Hopp over hindring")

font = pg.font.SysFont("Arial", 50) 
klokke = pg.time.Clock() #FPS

spiller = Spiller(100, 300, 50, 70, 5,vindu,(255,0,0))
hindring = Hindring(500, 450, 30, 50, 6,vindu,(0, 0, 0))

fortsett = True
while fortsett:
    klokke.tick(60) #FPS
    vindu.fill((255, 255, 255)) #hvit bakgrunn

    trykkede_taster = pg.key.get_pressed()
    spiller.tegn()#tegner figurene
    hindring.tegn()

    if spiller._fart != 0:
        if trykkede_taster[pg.K_SPACE]:
            spiller.hopp()

        spiller.flytt()
        hindring.flytt()
        spiller.sjekk_kollisjon(hindring)

    else:
        tekst = font.render("GAME OVER", True, (0, 0, 0)) # Game over tekst 
        vindu.blit(tekst, (120, 220))

        if trykkede_taster[pg.K_UP]: #restart når man trykker up
            spiller.restart()
            hindring.restart()

    pg.display.flip()

    for event in pg.event.get(): #sjekker om spillvinduet lukkes
        if event.type == pg.QUIT:
            fortsett = False

pg.quit()
