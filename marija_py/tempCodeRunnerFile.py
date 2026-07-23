import pygame
import random
import sys

# 1. Inicijalizacija PyGame-a
pygame.init()

# 2. Podešavanje prozora
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Matematički Izazov")

# 3. Boje (RGB format)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 150, 255)
GREEN = (50, 200, 120)
RED = (230, 70, 70)
GRAY = (220, 220, 220)

# 4. Fontovi
font_naslov = pygame.font.SysFont("Arial", 40, bold=True)
font_tekst = pygame.font.SysFont("Arial", 30)

# 5. Globalne varijable za igru
score = 0
vrijeme = 30  # sekunde
zadatak_tekst = ""
tacan_odgovor = 0
ponudjeni_odgovori = []
igra_aktivna = False
game_over = False

# Tajmer događaj (okida se svake sekunde)
TAJMER_EVENT = pygame.USEREVENT + 1

def generisi_zadatak():
    """Funkcija koja nasumično generiše matematički zadatak i 4 odgovora"""
    global zadatak_tekst, tacan_odgovor, ponudjeni_odgovori
    
    broj1 = random.randint(1, 20)
    broj2 = random.randint(1, 10)
    operacija = random.choice(['+', '-', '*'])
    
    if operacija == '+':
        tacan_odgovor = broj1 + broj2
    elif operacija == '-':
        tacan_odgovor = broj1 - broj2
    else:
        tacan_odgovor = broj1 * broj2
        
    zadatak_tekst = f"{broj1} {operacija} {broj2} = ?"
    
    # Generisanje 3 netačna odgovora koji su blizu tačnog
    netacni = set()
    while len(netacni) < 3:
        lazni = tacan_odgovor + random.randint(-5, 5)
        if lazni != tacan_odgovor:
            netacni.add(lazni)
            
    # Spajanje i miješanje odgovora
    ponudjeni_odgovori = list(netacni) + [tacan_odgovor]
    random.shuffle(ponudjeni_odgovori)

def nacrtaj_dugme(tekst, x, y, w, h, boja_bg, boja_teksta):
    """Pomoćna funkcija za crtanje dugmića i detekciju klika"""
    mis_pos = pygame.mouse.get_pos()
    rect = pygame.Rect(x, y, w, h)
    
    # Efekat prelaza mišem (hover)
    if rect.collidepoint(mis_pos):
        pygame.draw.rect(screen, (boja_bg[0]-30 if boja_bg[0]>=30 else 0, 
                                  boja_bg[1]-30 if boja_bg[1]>=30 else 0, 
                                  boja_bg[2]-30 if boja_bg[2]>=30 else 0), rect)
    else:
        pygame.draw.rect(screen, boja_bg, rect)
        
    pygame.draw.rect(screen, BLACK, rect, 2)  # Okvir dugmeta
    
    renderovani_tekst = font_tekst.render(str(tekst), True, boja_teksta)
    tekst_rect = renderovani_tekst.get_rect(center=rect.center)
    screen.blit(renderovani_tekst, tekst_rect)
    return rect

# Pokreni generisanje prvog zadatka odmah
generisi_zadatak()

# Glavna petlja igre
clock = pygame.time.Clock()

while True:
    screen.fill(WHITE)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == TAJMER_EVENT and igra_aktivna:
            vrijeme -= 1
            if vrijeme <= 0:
                igra_aktivna = False
                game_over = True
                pygame.time.set_timer(TAJMER_EVENT, 0) # Zaustavi tajmer
                
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = pygame.mouse.get_pos()
            
            # Ako smo na startnom ekranu
            if not igra_aktivna and not game_over:
                if dugme_start.collidepoint(pos):
                    igra_aktivna = True
                    score = 0
                    vrijeme = 30
                    generisi_zadatak()
                    pygame.time.set_timer(TAJMER_EVENT, 1000) # Pokreni tajmer svake sekunde
                    
            # Ako igra traje (klik na odgovore)
            elif igra_aktivna:
                for i, rect in enumerate(dugmad_odgovora):
                    if rect.collidepoint(pos):
                        if ponudjeni_odgovori[i] == tacan_odgovor:
                            score += 1
                        else:
                            score -= 1  # Kazna za netačan odgovor (opciono)
                        generisi_zadatak() # Odmah daj sledeći zadatak
                        
            # Ako je kraj igre
            elif game_over:
                if dugme_restart.collidepoint(pos):
                    game_over = False
                    igra_aktivna = True
                    score = 0
                    vrijeme = 30
                    generisi_zadatak()
                    pygame.time.set_timer(TAJMER_EVENT, 1000)

    # --- ISCRTAVANJE EKRANA ---
    
    # EKRAN 1: Glavni meni
    if not igra_aktivna and not game_over:
        naslov = font_naslov.render("MATEMATIČKI IZAZOV", True, BLUE)
        screen.blit(naslov, (WIDTH//2 - naslov.get_width()//2, 150))
        
        uputstvo = font_tekst.render("Odgovori na što više zadataka za 30 sekundi!", True, BLACK)
        screen.blit(uputstvo, (WIDTH//2 - uputstvo.get_width()//2, 230))
        
        dugme_start = nacrtaj_dugme("START", WIDTH//2 - 100, 350, 200, 60, GREEN, WHITE)
        
    # EKRAN 2: Igra u toku
    elif igra_aktivna:
        # Prikaz skora i vremena
        skor_tekst = font_tekst.render(f"Skor: {score}", True, BLACK)
        vreme_tekst = font_tekst.render(f"Vrijeme: {vrijeme}s", True, RED if vrijeme <= 5 else BLACK)
        screen.blit(skor_tekst, (50, 40))
        screen.blit(vreme_tekst, (WIDTH - vreme_tekst.get_width() - 50, 40))
        
        # Prikaz zadatka
        zadatak_render = font_naslov.render(zadatak_tekst, True, BLACK)
        screen.blit(zadatak_render, (WIDTH//2 - zadatak_render.get_width()//2, 180))
        
        # Prikaz 4 dugmeta sa odgovorima (2x2 raspored)
        dugmad_odgovora = []
        pozicije = [
            (WIDTH//2 - 220, 300), (WIDTH//2 + 20, 300),
            (WIDTH//2 - 220, 400), (WIDTH//2 + 20, 400)
        ]
        
        for i in range(4):
            rect = nacrtaj_dugme(ponudjeni_odgovori[i], pozicije[i][0], pozicije[i][1], 200, 60, GRAY, BLACK)
            dugmad_odgovora.append(rect)
            
    # EKRAN 3: Game Over
    elif game_over:
        kraj_naslov = font_naslov.render("VRIJEME JE ISTEKLO!", True, RED)
        screen.blit(kraj_naslov, (WIDTH//2 - kraj_naslov.get_width()//2, 150))
        
        rezultat_tekst = font_tekst.render(f"Vaš konačni skor je: {score}", True, BLACK)
        screen.blit(rezultat_tekst, (WIDTH//2 - rezultat_tekst.get_width()//2, 240))
        
        dugme_restart = nacrtaj_dugme("Igraj Ponovo", WIDTH//2 - 120, 350, 240, 60, BLUE, WHITE)

    pygame.display.flip()
    clock.tick(30)