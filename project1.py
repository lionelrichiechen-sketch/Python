import pygame
#py -3.13 C:\Python\game.py
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Draggable Ball")
clock = pygame.time.Clock()

# Ball state
ball_pos = pygame.Vector2(400, 300)
radius = 40
dragging = False
offset = pygame.Vector2(0, 0)  # distance between mouse and ball center when grabbed
speed = 300
dt = clock.tick(60) / 1000

running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse = pygame.Vector2(event.pos)
            # Did the click land inside the ball?
            if mouse.distance_to(ball_pos) <= radius:
                dragging = True
                offset = ball_pos - mouse

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            dragging = False

        elif event.type == pygame.MOUSEMOTION and dragging:
            ball_pos = pygame.Vector2(event.pos) + offset
            # Keep the ball inside the window
            ball_pos.x = max(radius, min(800 - radius, ball_pos.x))
            ball_pos.y = max(radius, min(600 - radius, ball_pos.y))
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            ball_pos.y -= speed * dt
        if keys[pygame.K_s]:
            ball_pos.y += speed * dt
        if keys[pygame.K_a]:
            ball_pos.x -= speed * dt
        if keys[pygame.K_d]:
            ball_pos.x += speed * dt

    # Draw
    screen.fill((30, 30, 40))
    color = (255, 120, 80) if dragging else (80, 170, 255)
    pygame.draw.circle(screen, color, (int(ball_pos.x), int(ball_pos.y)), radius)
    pygame.display.flip()
    clock.tick(120)

pygame.quit()