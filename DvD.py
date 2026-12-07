import pygame
import random

pygame.init()
screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("DVD ts")
clock = pygame.time.Clock()

rect_pos = pygame.Vector2(600, 400)
width = 150
height = 110
velocity = pygame.Vector2(400, 400)
image = pygame.image.load("Dvdlogo.png").convert_alpha()
image = pygame.transform.scale(image, (150, 150))
tinted = image.copy()
tinted.fill((100, 100, 100), special_flags=pygame.BLEND_RGBA_ADD)

running = True
while running:
    dt = clock.tick(120) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    L_edge = rect_pos.x
    R_edge = rect_pos.x + width
    B_edge = rect_pos.y + height
    T_edge = rect_pos.y
    if L_edge <= 0 or R_edge >= 1200:
        velocity.x *= -1
        random_red = random.randint(50, 255)
        random_green= random.randint(50, 255)
        random_blue = random.randint(50, 255)
        tinted = image.copy()
        tinted.fill((random_red, random_green, random_blue, 0), special_flags=pygame.BLEND_RGBA_ADD)
    if T_edge <= 0 or B_edge >= 800:
        velocity.y *= -1
        random_red = random.randint(50, 255)
        random_green= random.randint(50, 255)
        random_blue = random.randint(50, 255)
        tinted = image.copy()
        tinted.fill((random_red, random_green, random_blue, 0), special_flags=pygame.BLEND_RGBA_ADD)
    rect_pos += velocity * dt
    #Draw
    screen.fill("black")
    screen.blit(tinted, (int(rect_pos.x), int(rect_pos.y)))
    pygame.display.flip()
pygame.quit()