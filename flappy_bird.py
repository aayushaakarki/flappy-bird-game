import pygame
import sys
import random

# Controls: SPACE or mouse click to flap (jump).
# Run: pip install pygame ; python flappy_game.py

WIDTH, HEIGHT = 400, 600
FPS = 60

# Bird properties
BIRD_X = 80
BIRD_SIZE = 30
GRAVITY = 0.45
FLAP_STRENGTH = -8.5

# Pipe properties
PIPE_WIDTH = 70
PIPE_GAP = 160
PIPE_SPEED = 2.5
PIPE_FREQUENCY = 1500  # milliseconds

# Colors
BG_COLOR = (135, 206, 235)      # sky blue
BIRD_COLOR = (255, 220, 0)      # yellow
PIPE_COLOR = (34, 139, 34)      # green
BASE_COLOR = (222, 184, 135)    # sandy base
TEXT_COLOR = (20, 20, 20)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Flappy Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# Bird class
class Bird:
    def __init__(self):
        self.x = BIRD_X
        self.y = HEIGHT // 2
        self.vel = 0
        self.rect = pygame.Rect(self.x, self.y, BIRD_SIZE, BIRD_SIZE)

    def flap(self):
        self.vel = FLAP_STRENGTH

    def update(self):
        self.vel += GRAVITY
        self.y += self.vel
        self.rect.topleft = (self.x, int(self.y))

    def draw(self, surf):
        pygame.draw.ellipse(surf, BIRD_COLOR, self.rect)

# Pipe class
class Pipe:
    def __init__(self, x):
        self.x = x
        self.gap_y = random.randint(80, HEIGHT - 200)
        self.passed = False

    def update(self):
        self.x -= PIPE_SPEED

    def offscreen(self):
        return self.x + PIPE_WIDTH < 0

    def collides_with(self, rect):
        top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.gap_y)
        bottom_rect = pygame.Rect(self.x, self.gap_y + PIPE_GAP, PIPE_WIDTH, HEIGHT - (self.gap_y + PIPE_GAP))
        return rect.colliderect(top_rect) or rect.colliderect(bottom_rect)

    def draw(self, surf):
        top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.gap_y)
        bottom_rect = pygame.Rect(self.x, self.gap_y + PIPE_GAP, PIPE_WIDTH, HEIGHT - (self.gap_y + PIPE_GAP))
        pygame.draw.rect(surf, PIPE_COLOR, top_rect)
        pygame.draw.rect(surf, PIPE_COLOR, bottom_rect)

# Draw text helper
def draw_text(surf, text, size, x, y):
    f = pygame.font.SysFont(None, size)
    img = f.render(text, True, TEXT_COLOR)
    surf.blit(img, (x, y))

# Main game loop
def main():
    bird = Bird()
    pipes = []
    score = 0
    last_pipe_time = pygame.time.get_ticks()
    running = True
    game_over = False

    while running:
        dt = clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
                break
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if game_over:
                    bird = Bird()
                    pipes = []
                    score = 0
                    game_over = False
                bird.flap()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if game_over:
                    bird = Bird()
                    pipes = []
                    score = 0
                    game_over = False
                bird.flap()

        if not game_over:
            bird.update()

            # Spawn pipes
            now = pygame.time.get_ticks()
            if now - last_pipe_time > PIPE_FREQUENCY:
                last_pipe_time = now
                pipes.append(Pipe(WIDTH + 10))

            for pipe in pipes:
                pipe.update()
                if not pipe.passed and pipe.x + PIPE_WIDTH < bird.x:
                    pipe.passed = True
                    score += 1
                if pipe.collides_with(bird.rect):
                    game_over = True

            pipes = [p for p in pipes if not p.offscreen()]

            # Check floor or ceiling
            if bird.y + BIRD_SIZE > HEIGHT - 40 or bird.y < 0:
                game_over = True

        # Draw everything
        screen.fill(BG_COLOR)
        for pipe in pipes:
            pipe.draw(screen)
        pygame.draw.rect(screen, BASE_COLOR, (0, HEIGHT - 40, WIDTH, 40))
        bird.draw(screen)

        draw_text(screen, f"Score: {score}", 32, 10, 10)
        if game_over:
            draw_text(screen, "Game Over! Press SPACE or Click to restart", 22, 20, HEIGHT // 2 - 20)

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()