import sys
import random
import pygame


WIDTH, HEIGHT = 700, 420
FPS = 60
GROUND_Y = HEIGHT - 80

GRAVITY = 0.8
JUMP_VEL = -14

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jump and Win")
clock = pygame.time.Clock()

font = pygame.font.SysFont("Consolas", 24)
bigfont = pygame.font.SysFont("Consolas", 48)

# color ng design
SKY = (120, 180, 255)
GROUND = (90, 60, 40)
DARK = (30, 20, 20)
PLAYER_OUT = (15, 15, 15)
PLAYER_FILL = (230, 230, 230)
OB_FILL = (200, 50, 50)
OB_OUT = (20, 10, 10)


#sa character
class Player:
    def __init__(self):
        self.w, self.h = 36, 42
        self.x = 110
        self.y = GROUND_Y - self.h
        self.vel_y = 0
        self.on_ground = True
        self.rect = pygame.Rect(self.x, self.y, self.w, self.h)

    def update(self):
        self.vel_y += GRAVITY
        self.y += self.vel_y

        if self.y >= GROUND_Y - self.h:
            self.y = GROUND_Y - self.h
            self.vel_y = 0
            self.on_ground = True

        self.rect.topleft = (self.x, self.y)

    def jump(self):
        if self.on_ground:
            self.vel_y = JUMP_VEL
            self.on_ground = False

    def draw(self, surf):
        pygame.draw.rect(surf, PLAYER_OUT, self.rect.inflate(6, 6))
        pygame.draw.rect(surf, PLAYER_FILL, self.rect)
        eye = pygame.Rect(self.x + 22, self.y + 14, 6, 6)
        pygame.draw.rect(surf, DARK, eye)


#para sa obstacles
class Obstacle:
    def __init__(block, x, speed):
        block.w = random.choice([28, 32, 38])
        block.h = random.choice([48, 54, 64])
        block.x = x
        block.y = GROUND_Y - block.h
        block.speed = speed
        block.rect = pygame.Rect(block.x, block.y, block.w, block.h)
        block.passed = False

    def update(block, dt, global_speed):
        block.x -= (block.speed + global_speed) * dt
        block.rect.topleft = (block.x, block.y)

    def draw(self, surf):
        pygame.draw.rect(surf, OB_OUT, self.rect.inflate(6, 6))
        pygame.draw.rect(surf, OB_FILL, self.rect)

    def offscreen(self):
        return self.x + self.w < -50


#text
def draw_text_center(text, y, font, color):
    t = font.render(text, True, color)
    screen.blit(t, t.get_rect(center=(WIDTH // 2, y)))



#loop ng game
def game_loop():
    player = Player()
    obstacles = []
    score = 0
    global_speed = 0
    game_over = False
    next_gap = random.randint(160, 300)

    while True:
        dt = clock.tick(FPS) / (1000 / 60)

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if e.key == pygame.K_SPACE and not game_over:
                    player.jump()
                if e.key == pygame.K_r and game_over:
                    return

        # logic ng game
        global_speed += 0.001 * dt

        if len(obstacles) == 0 or obstacles[-1].x < WIDTH - next_gap:
            obstacles.append(Obstacle(WIDTH + 60, 5))
            next_gap = random.randint(150, 320)

        player.update()

        for o in obstacles:
            o.update(dt, global_speed)
            if not o.passed and o.x + o.w < player.x:
                o.passed = True
                score += 1

        obstacles = [o for o in obstacles if not o.offscreen()]

        if any(player.rect.colliderect(o.rect) for o in obstacles):
            game_over = True

        # layout ng design
        screen.fill(SKY)
        pygame.draw.rect(screen, GROUND, (0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y))

        player.draw(screen)
        for o in obstacles:
            o.draw(screen)

        screen.blit(font.render(f"Score: {score}", True, DARK), (10, 10))

        if game_over:
            draw_text_center("GAME OVER", HEIGHT // 2 - 20, bigfont, DARK)
            draw_text_center("Press R to Retry", HEIGHT // 2 + 40, font, DARK)

        pygame.display.flip()


# para sa looping
def main():
    while True:
        game_loop()


main()
