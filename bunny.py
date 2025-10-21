import pygame, random, sys
pygame.init()

# Screen setup
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐰 Catch the Carrots 🥕")
clock = pygame.time.Clock()

# Colors & Font
WHITE = (255, 255, 255)
font = pygame.font.SysFont("Comic Sans MS", 32, bold=True)

# Load images
background = pygame.image.load("background.jpg")
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

bunny_img = pygame.image.load("bunny.png")
bunny_img = pygame.transform.scale(bunny_img, (80, 80))

carrot_img = pygame.image.load("carrot.png")
carrot_img = pygame.transform.scale(carrot_img, (40, 60))

# Sound (optional)
try:
    pygame.mixer.music.load("music.mp3")
    pygame.mixer.music.play(-1)  # loop forever
except:
    print("Music not found — continuing without it 🎵")

# Game objects
bunny_rect = bunny_img.get_rect(center=(WIDTH // 2, HEIGHT - 80))
carrot_rect = carrot_img.get_rect(center=(random.randint(40, WIDTH - 40), 0))
score = 0
misses = 0
game_over = False

# --- Game loop ---
while True:
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if not game_over:
        if keys[pygame.K_LEFT] and bunny_rect.left > 0:
            bunny_rect.x -= 8
        if keys[pygame.K_RIGHT] and bunny_rect.right < WIDTH:
            bunny_rect.x += 8

        # Move carrot
        carrot_rect.y += 6

        # If carrot missed
        if carrot_rect.y > HEIGHT:
            carrot_rect.y = 0
            carrot_rect.x = random.randint(40, WIDTH - 40)
            misses += 1

        # Collision check
        if bunny_rect.colliderect(carrot_rect):
            score += 1
            carrot_rect.y = 0
            carrot_rect.x = random.randint(40, WIDTH - 40)

        # Game over condition
        if misses >= 5:
            game_over = True

        # Draw images
        screen.blit(bunny_img, bunny_rect)
        screen.blit(carrot_img, carrot_rect)

        # Score text
        score_text = font.render(f"Score: {score}", True, WHITE)
        miss_text = font.render(f"Missed: {misses}/5", True, WHITE)
        screen.blit(score_text, (10, 10))
        screen.blit(miss_text, (10, 50))
    else:
        # Game over screen
        over_text = font.render("💔 GAME OVER 💔", True, WHITE)
        final_score = font.render(f"Final Score: {score}", True, WHITE)
        tip = font.render("Press SPACE to Restart", True, WHITE)
        screen.blit(over_text, (100, 200))
        screen.blit(final_score, (130, 260))
        screen.blit(tip, (80, 320))

        if keys[pygame.K_SPACE]:
            # Restart
            score, misses = 0, 0
            game_over = False
            carrot_rect.y = 0
            bunny_rect.centerx = WIDTH // 2

    pygame.display.flip()
    clock.tick(30)
