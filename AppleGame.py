import pygame
import random
import time

pygame.init()
pygame.font.init()
game_font = pygame.font.Font(None, 36)
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Catch the Apple!")
clock = pygame.time.Clock()

speed = int(input("Basket Speed: \nRecommended is 500-600 "))
apple_speed = int(input("Apple Speed: \nRecommended is 400-500 "))
basket_pos = pygame.Vector2(0, 500)
apple_pos = pygame.Vector2(400, 0)
radius = 20
score = 0
life = 10
initial_life = 10
bg = pygame.image.load("bg.jpg").convert()
bg = pygame.transform.scale(bg, (800,600))
image = pygame.image.load("Basket.png").convert_alpha()
image = pygame.transform.scale(image, (100, 100))
life_text =  game_font.render(f"Life: {life}/{initial_life}", True, (255, 50, 50))
score_text = game_font.render(f"Score {score}", True, (50, 255, 50))

print("in 3 seconds, go back to pygame")
time.sleep(0.2)
for i in range(3,0,-1):
    print(i)
    time.sleep(1)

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
    if basket_pos.x > 700:
        basket_pos.x = 699
    if basket_pos.x < 0:
        basket_pos.x = 1
    if apple_pos.y >= 600:
        apple_pos.y = 0
        apple_pos.x = random.randint(50, 750)
        life -= 1
    if a_bot >= b_top and a_right >= b_left and a_left <= b_right:
        score += 1
        apple_pos.y = 0
        apple_pos.x = random.randint(50, 750)
    if life <= 0:
        running = False
    color = ("red")
    screen.blit(bg, (0, 0))
    life_text =  game_font.render(f"Life: {life}/{initial_life}", True, (255, 50, 50))
    score_text = game_font.render(f"Score {score}", True, (50, 255, 50))
    pygame.draw.circle(screen, color, (int(apple_pos.x), int(apple_pos.y)), 20)
    screen.blit(image, (int(basket_pos.x), int(basket_pos.y)))
    screen.blit(life_text, (20,20))
    screen.blit(score_text, (20,60))
    pygame.display.flip()
print("Game Over!")
time.sleep(1)
pygame.quit()