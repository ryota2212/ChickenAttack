import pygame
import random
import sys

pygame.init()

ANCHO, ALTO = 900, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("CHICKEN ATTACK - Versión Juan")

clock = pygame.time.Clock()

fondo = pygame.image.load("fondo.png")
fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))

nave_img = pygame.image.load("nave.png")
nave_img = pygame.transform.scale(nave_img, (70, 70))

pollo_img = pygame.image.load("pollo.png")
pollo_img = pygame.transform.scale(pollo_img, (60, 60))

explosion_img = pygame.image.load("explosion.png")
explosion_img = pygame.transform.scale(explosion_img, (120, 120))

titulo_font = pygame.font.SysFont("Arial", 70, bold=True)
menu_font = pygame.font.SysFont("Arial", 40)
fuente = pygame.font.SysFont("Arial", 50)

menu = True
game_over = False

nave_x = ANCHO // 2
nave_y = ALTO - 100
nave_vel = 6

balas = []
vel_bala = 8

pollos = []
filas = 5
columnas = 8
espacio = 80

for fila in range(filas):
    for col in range(columnas):
        x = 80 + col * espacio
        y = 40 + fila * espacio
        pollos.append([x, y])

huevos = []
vel_huevo = 5


def mostrar_menu():

    brillo = 150 + int(105 * abs(pygame.time.get_ticks() % 1500 - 750) / 750)
    pantalla.fill((0, 0, 20))

    titulo = titulo_font.render("CHICKEN ATTACK", True, (255, brillo, 0))
    pantalla.blit(titulo, (ANCHO//2 - titulo.get_width()//2, 120))

    subtitulo = menu_font.render("Versión Juan", True, (255, 255, 255))
    pantalla.blit(subtitulo, (ANCHO//2 - subtitulo.get_width()//2, 210))

    presiona = menu_font.render("Presiona ENTER para comenzar", True, (255, brillo, brillo))
    pantalla.blit(presiona, (ANCHO//2 - presiona.get_width()//2, 370))

    pygame.display.update()



while True:

    
    if menu:
        mostrar_menu()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                menu = False   

        continue


    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if not game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                balas.append([nave_x + 30, nave_y - 10])

    if game_over:
        pantalla.blit(fondo, (0, 0))
        texto = fuente.render("FIN DEL JUEGO", True, (255, 0, 0))
        pantalla.blit(texto, (ANCHO//2 - 150, ALTO//2 - 30))
        pantalla.blit(explosion_img, (nave_x - 25, nave_y - 25))
        pygame.display.update()
        continue

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        nave_x -= nave_vel
    if teclas[pygame.K_RIGHT]:
        nave_x += nave_vel

    nave_x = max(0, min(ANCHO - 70, nave_x))

    for bala in balas:
        bala[1] -= vel_bala

    balas = [b for b in balas if b[1] > -20]

    for bala in balas:
        for pollo in pollos:
            bx, by = bala
            px, py = pollo

            if px < bx < px + 60 and py < by < py + 60:
                pollos.remove(pollo)
                balas.remove(bala)
                break

    for px, py in pollos:
        if random.randint(0, 500) == 1:
            huevos.append([px + 25, py + 50])

    for huevo in huevos:
        huevo[1] += vel_huevo

    huevos = [h for h in huevos if h[1] < ALTO + 20]

    for huevo in huevos:
        hx, hy = huevo
        if nave_x < hx < nave_x + 70 and nave_y < hy < nave_y + 70:
            print("¡¡Te golpeó un huevo!!")
            game_over = True
            break

    pantalla.blit(fondo, (0, 0))
    pantalla.blit(nave_img, (nave_x, nave_y))

    for bala in balas:
        pygame.draw.rect(pantalla, (255, 255, 0), (bala[0], bala[1], 5, 15))

    for px, py in pollos:
        pantalla.blit(pollo_img, (px, py))

    for hx, hy in huevos:
        pygame.draw.ellipse(pantalla, (255, 255, 255), (hx, hy, 12, 18))

    pygame.display.update()
    clock.tick(60)
