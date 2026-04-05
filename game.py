import pygame
import random
import sys

# --- Configuration & Constants ---
WIDTH = 800
HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 50, 50)
GREEN = (50, 255, 50)
YELLOW = (255, 255, 0)

# Game Settings
PLAYER_SPEED = 7
BULLET_SPEED = -10
ENEMY_SPEED = 3
ENEMY_SPAWN_RATE = 30  # Lower is faster spawning

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 40), pygame.SRCALPHA)
        # Draw a simple ship shape (Triangle)
        pygame.draw.polygon(self.image, GREEN, [(25, 0), (0, 40), (50, 40)])
        self.rect = self.image.get_rect(midbottom=(WIDTH // 2, HEIGHT - 20))

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += PLAYER_SPEED

    def shoot(self):
        return Bullet(self.rect.centerx, self.rect.top)

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 30), pygame.SRCALPHA)
        # Draw an enemy ship shape
        pygame.draw.rect(self.image, RED, (0, 0, 40, 30), border_radius=5)
        pygame.draw.rect(self.image, WHITE, (10, 5, 20, 10)) # Windshield
        self.rect = self.image.get_rect(
            x=random.randint(0, WIDTH - 40),
            y=random.randint(-100, -40)
        )

    def update(self):
        self.rect.y += ENEMY_SPEED
        if self.rect.top > HEIGHT:
            self.kill() # Remove enemy if it goes off screen

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 15))
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect(center=(x, y))

    def update(self):
        self.rect.y += BULLET_SPEED
        if self.rect.bottom < 0:
            self.kill()

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Space Ships Shooter")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 24)

    # Sprite Groups
    all_sprites = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    player = Player()
    all_sprites.add(player)

    score = 0
    spawn_timer = 0
    game_over = False

    # --- Game Loop ---
    while True:
        # 1. Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not game_over:
                    bullet = player.shoot()
                    all_sprites.add(bullet)
                    bullets.add(bullet)
                if event.key == pygame.K_r and game_over:
                    main() # Restart game

        if not game_over:
            # 2. Logic / Updates
            all_sprites.update()

            # Spawn enemies
            spawn_timer += 1
            if spawn_timer >= ENEMY_SPAWN_RATE:
                enemy = Enemy()
                all_sprites.add(enemy)
                enemies.add(enemy)
                spawn_timer = 0

            # Collision: Bullets vs Enemies
            hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
            for hit in hits:
                score += 10

            # Collision: Player vs Enemies
            if pygame.sprite.spritecollide(player, enemies, False):
                game_over = True

        # 3. Drawing
        screen.fill(BLACK)
        
        # Draw a simple starfield background
        for _ in range(10):
            rx, ry = random.randint(0, WIDTH), random.randint(0, HEIGHT)
            pygame.draw.circle(screen, WHITE, (rx, ry), 1)

        all_sprites.draw(screen)

        # Draw Score
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if game_over:
            over_text = font.render("GAME OVER! Press 'R' to Restart", True, WHITE)
            text_rect = over_text.get_rect(center=(WIDTH//2, HEIGHT//2))
            screen.blit(over_text, text_rect)

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
