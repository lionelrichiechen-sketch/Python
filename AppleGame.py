import pygame
import random
#notes = make clamping next, add randoms for apple x, 



pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Catch the Apple!")
clock = pygame.time.Clock()

#Init-------------------------------------------------------
speed = 500
apple_speed = 400
basket_pos = pygame.Vector2(0, 500)
apple_pos = pygame.Vector2(400, 0)
radius = 20
score = 0
bg = pygame.image.load("bg.jpg").convert()
bg = pygame.transform.scale(bg, (800,600))
image = pygame.image.load("Basket.png").convert_alpha()
image = pygame.transform.scale(image, (100, 100))

#------------------------------------------------------------

running = True
while running:
    dt = clock.tick(120)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        basket_pos.x -= speed * dt
    if keys[pygame.K_d]:
        basket_pos.x += speed * dt

    b_top = basket_pos.y 
    b_left = basket_pos.x
    b_right = basket_pos.x + 100
    b_bot = basket_pos.y + 100


    a_top = apple_pos.y 
    a_left = apple_pos.x
    a_right = apple_pos.x - radius
    a_bot = apple_pos.y - radius
    apple_pos.y += apple_speed * dt
    if apple_pos.y >= 600:
        apple_pos.y = 0
        apple_pos.x = random.randint(50, 750)
    if a_bot >= b_top and a_right >= b_left and a_left <= b_right:
        score += 1
        print(f"score:{score}")
        apple_pos.y = 0
        apple_pos.x = random.randint(50, 750)
    color = ("red")
    screen.blit(bg, (0, 0))
    pygame.draw.circle(screen, color, (int(apple_pos.x), int(apple_pos.y)), 20)
    screen.blit(image, (int(basket_pos.x), int(basket_pos.y)))
    pygame.display.flip()
pygame.quit()