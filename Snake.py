import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

speed_s = 500
apple_pos = pygame.Vector2(random.randint(50,750), random.randint(50, 750))
snake_pos = pygame.Vector2(50, 50)
s_width = 50
first_head = 50
width = 50
height = 50
radius = 20

#add bg here
#def img snake
#def apple image

running = True
while running:
    dt = clock.tick(120)/1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        snake_pos.y -= speed_s * dt
    if keys[pygame.K_s]:
        snake_pos.y += speed_s * dt
    if keys[pygame.K_a]:
        snake_pos.x -= speed_s * dt
    if keys[pygame.K_d]:
        snake_pos.x += speed_s * dt
    
    s_top = snake_pos.y
    s_bot = snake_pos.y + s_width
    s_right = snake_pos.x + first_head
    s_left = snake_pos.x
    
    a_top = apple_pos.y 
    a_left = apple_pos.x
    a_right = apple_pos.x - width
    a_bot = apple_pos.y - height
    
    if a_bot >= s_top and a_right >= s_left and a_left <= s_right:
        apple_pos.y = random.randint(50, 750)
        apple_pos.x = random.randint(50, 750)
    color = ("cyan")
    pygame.draw.circle(screen, color, (int(apple_pos.x), int(apple_pos.y)), radius)
    pygame.draw.rect(screen, color, (int(snake_pos.x), int(snake_pos.y), s_width, first_head))
    pygame.display.flip()
pygame.quit()