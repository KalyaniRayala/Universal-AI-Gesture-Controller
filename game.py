import pygame

pygame.init()

# Window
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gesture Controller Game")

# Clock
clock = pygame.time.Clock()

# Player
player_x = 100
player_y = 300

PLAYER_SIZE = 50
PLAYER_SPEED = 5

running = True

while running:

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= PLAYER_SPEED

    if keys[pygame.K_RIGHT]:
        player_x += PLAYER_SPEED

    if keys[pygame.K_UP]:
        player_y -= PLAYER_SPEED

    if keys[pygame.K_DOWN]:
        player_y += PLAYER_SPEED

    # Keep player inside screen
    if player_x < 0:
        player_x = 0

    if player_x > WIDTH - PLAYER_SIZE:
        player_x = WIDTH - PLAYER_SIZE

    if player_y < 0:
        player_y = 0

    if player_y > HEIGHT - PLAYER_SIZE:
        player_y = HEIGHT - PLAYER_SIZE

    # Background
    screen.fill((30, 30, 30))

    # Player
    pygame.draw.rect(
        screen,
        (0, 150, 255),
        (
            player_x,
            player_y,
            PLAYER_SIZE,
            PLAYER_SIZE
        )
    )

    # Update display
    pygame.display.flip()

    # FPS
    clock.tick(60)

pygame.quit()