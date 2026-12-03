import pygame
#py -3.13 C:\Python\practice.py

pygame.init()
screen = pygame.display.set_mode((1000, 800))
pygame.display.set_caption("Test")
clock = pygame.time.Clock()

x = 500
y = 400
radius = 40
dragging = False
offset_x = 0
offset_y = 0
speed = 500

running = True
while running:
    dt = clock.tick(150)/1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse = pygame.Vector2(event.pos)
            mx, my = event.pos
            if (mx - x)**2 + (my - y)**2 <= radius**2:
                dragging = True
                offset_x = x - mx
                offset_y = y - my
                
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            dragging = False
        elif event.type == pygame.MOUSEMOTION and dragging:
            mx, my = event.pos
            x = mx + offset_x
            y = my + offset_y

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        y -= speed * dt
    if keys[pygame.K_s]:
        y += speed * dt
    if keys[pygame.K_a]:
        x -= speed * dt
    if keys[pygame.K_d]:
        x += speed * dt
    x = max(radius, min(1000 - radius, x))
    y = max(radius, min(800 - radius, y))
    screen.fill((30, 30, 40))
    color = (255, 120, 80)
    pygame.draw.circle(screen, color, (x, y), 40)
    pygame.display.flip()

pygame.quit()