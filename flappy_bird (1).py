"""
🎮 FLAPPY BIRD
Built with: Pygame
"""

import pygame
import random
import sys

# ── Init ──────────────────────────────────────────────────────────────────────
pygame.init()
pygame.font.init()

# ── Constants ─────────────────────────────────────────────────────────────────
W, H        = 480, 640
FPS         = 60
GRAVITY     = 0.45
FLAP_POWER  = -8.5
PIPE_SPEED  = 3.5
PIPE_GAP    = 160
PIPE_FREQ   = 90   # frames between pipes

# ── Vivid Colour Palette ──────────────────────────────────────────────────────
SKY_TOP     = (30,  144, 255)   # dodger blue
SKY_BOT     = (135, 206, 250)   # light sky blue
GROUND_COL  = (210, 180, 140)   # tan
GRASS_COL   = (50,  205,  50)   # lime green
BIRD_BODY   = (255, 220,   0)   # bright yellow
BIRD_WING   = (255, 165,   0)   # orange
BIRD_EYE    = (255, 255, 255)
BIRD_PUPIL  = (0,     0,   0)
BIRD_BEAK   = (255,  80,   0)
PIPE_COLORS = [
    (255,  80,  80),  # red
    (80,  200,  80),  # green
    (80,  140, 255),  # blue
    (220,  80, 220),  # purple
    (255, 160,   0),  # amber
]
WHITE       = (255, 255, 255)
BLACK       = (0,     0,   0)
YELLOW      = (255, 220,   0)
DARK        = (30,   30,  30)

# ── Screen ────────────────────────────────────────────────────────────────────
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Flappy Bird")
clock  = pygame.time.Clock()

# ── Fonts ─────────────────────────────────────────────────────────────────────
font_big   = pygame.font.SysFont("Arial", 52, bold=True)
font_med   = pygame.font.SysFont("Arial", 32, bold=True)
font_small = pygame.font.SysFont("Arial", 22)

# ── Helper: draw gradient background ─────────────────────────────────────────
def draw_background():
    for y in range(H):
        t   = y / H
        r   = int(SKY_TOP[0] * (1-t) + SKY_BOT[0] * t)
        g   = int(SKY_TOP[1] * (1-t) + SKY_BOT[1] * t)
        b   = int(SKY_TOP[2] * (1-t) + SKY_BOT[2] * t)
        pygame.draw.line(screen, (r, g, b), (0, y), (W, y))

# ── Helper: draw a fluffy cloud ───────────────────────────────────────────────
def draw_cloud(x, y):
    for dx, dy, r in [(0,0,22),(20,0,26),(-20,0,18),(10,-14,18),(-8,-12,16)]:
        pygame.draw.circle(screen, (255,255,255,180), (x+dx, y+dy), r)

# ── Bird class ────────────────────────────────────────────────────────────────
class Bird:
    X = 90
    R = 22

    def __init__(self):
        self.y   = H // 2
        self.vel = 0
        self.angle = 0

    def flap(self):
        self.vel = FLAP_POWER

    def update(self):
        self.vel   += GRAVITY
        self.y     += self.vel
        self.angle  = max(-30, min(90, -self.vel * 5))

    def draw(self):
        surf = pygame.Surface((50, 50), pygame.SRCALPHA)
        cx, cy = 25, 25

        # wing
        wing_y = cy + (4 if self.vel > 0 else -4)
        pygame.draw.ellipse(surf, BIRD_WING,
                            (cx-18, wing_y-6, 20, 12))

        # body
        pygame.draw.circle(surf, BIRD_BODY, (cx, cy), 18)

        # eye white & pupil
        pygame.draw.circle(surf, BIRD_EYE,   (cx+8, cy-5), 7)
        pygame.draw.circle(surf, BIRD_PUPIL, (cx+10, cy-4), 4)

        # beak
        pygame.draw.polygon(surf, BIRD_BEAK,
                            [(cx+14, cy+1),(cx+22, cy+5),(cx+14, cy+9)])

        # rotate
        rotated = pygame.transform.rotate(surf, -self.angle)
        rect    = rotated.get_rect(center=(self.X, int(self.y)))
        screen.blit(rotated, rect.topleft)

    def get_rect(self):
        return pygame.Rect(self.X - self.R + 4,
                           int(self.y) - self.R + 4,
                           self.R * 2 - 8,
                           self.R * 2 - 8)

# ── Pipe class ────────────────────────────────────────────────────────────────
class Pipe:
    W = 70

    def __init__(self, color):
        self.x      = W + 50
        self.top    = random.randint(80, H - PIPE_GAP - 120)
        self.bot    = self.top + PIPE_GAP
        self.color  = color
        self.passed = False
        # darker shade for border
        self.dark   = tuple(max(0, c-60) for c in color)

    def update(self):
        self.x -= PIPE_SPEED

    def draw(self):
        cap = 12   # cap height

        # ── top pipe ─────────────────────────────────────────────────────────
        body_top = pygame.Rect(self.x, 0, self.W, self.top)
        cap_top  = pygame.Rect(self.x - 6, self.top - cap, self.W + 12, cap)
        pygame.draw.rect(screen, self.color,  body_top, border_radius=4)
        pygame.draw.rect(screen, self.dark,   body_top, 3, border_radius=4)
        pygame.draw.rect(screen, self.color,  cap_top,  border_radius=6)
        pygame.draw.rect(screen, self.dark,   cap_top,  3, border_radius=6)

        # ── bottom pipe ──────────────────────────────────────────────────────
        body_bot = pygame.Rect(self.x, self.bot, self.W, H - self.bot)
        cap_bot  = pygame.Rect(self.x - 6, self.bot, self.W + 12, cap)
        pygame.draw.rect(screen, self.color,  body_bot, border_radius=4)
        pygame.draw.rect(screen, self.dark,   body_bot, 3, border_radius=4)
        pygame.draw.rect(screen, self.color,  cap_bot,  border_radius=6)
        pygame.draw.rect(screen, self.dark,   cap_bot,  3, border_radius=6)

    def collides(self, bird_rect):
        top_rect = pygame.Rect(self.x, 0, self.W, self.top)
        bot_rect = pygame.Rect(self.x, self.bot, self.W, H)
        return bird_rect.colliderect(top_rect) or bird_rect.colliderect(bot_rect)

    def off_screen(self):
        return self.x + self.W < 0

# ── Ground ────────────────────────────────────────────────────────────────────
GROUND_Y = H - 70

def draw_ground(offset):
    pygame.draw.rect(screen, GROUND_COL, (0, GROUND_Y + 20, W, H))
    pygame.draw.rect(screen, GRASS_COL,  (0, GROUND_Y,       W, 22))
    # moving dashes
    for i in range(-1, W // 40 + 2):
        x = (i * 40 - offset % 40)
        pygame.draw.rect(screen, (255,255,255,120),
                         (x + 5, GROUND_Y + 8, 28, 6), border_radius=3)

# ── HUD ───────────────────────────────────────────────────────────────────────
def draw_score(score):
    txt  = font_big.render(str(score), True, WHITE)
    shad = font_big.render(str(score), True, DARK)
    screen.blit(shad, (W//2 - txt.get_width()//2 + 2, 32))
    screen.blit(txt,  (W//2 - txt.get_width()//2,     30))

def draw_text_center(text, font, color, y, shadow=True):
    surf = font.render(text, True, color)
    if shadow:
        sh = font.render(text, True, DARK)
        screen.blit(sh, (W//2 - surf.get_width()//2 + 2, y+2))
    screen.blit(surf, (W//2 - surf.get_width()//2, y))

# ── Particles ─────────────────────────────────────────────────────────────────
class Particle:
    def __init__(self, x, y):
        self.x  = x + random.randint(-10, 10)
        self.y  = y + random.randint(-10, 10)
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-4, 1)
        self.life = random.randint(20, 40)
        self.color = random.choice([BIRD_BODY, BIRD_WING, (255,80,80),(80,255,80)])
        self.r  = random.randint(3, 8)

    def update(self):
        self.x    += self.vx
        self.y    += self.vy
        self.vy   += 0.2
        self.life -= 1

    def draw(self):
        alpha = max(0, self.life * 6)
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.r)

# ── Main game loop ────────────────────────────────────────────────────────────
def main():
    state      = "menu"   # menu | playing | dead
    bird       = Bird()
    pipes      = []
    particles  = []
    score      = 0
    best       = 0
    frame      = 0
    ground_off = 0
    pipe_color_idx = 0

    # static clouds
    clouds = [(random.randint(0, W), random.randint(40, 200)) for _ in range(5)]

    while True:
        clock.tick(FPS)
        frame += 1

        # ── Events ───────────────────────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                    if state == "menu":
                        state = "playing"
                        bird.flap()
                    elif state == "playing":
                        bird.flap()
                    elif state == "dead":
                        # restart
                        bird       = Bird()
                        pipes      = []
                        particles  = []
                        score      = 0
                        frame      = 0
                        ground_off = 0
                        state      = "playing"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if state == "menu":
                    state = "playing"; bird.flap()
                elif state == "playing":
                    bird.flap()
                elif state == "dead":
                    bird       = Bird()
                    pipes      = []
                    particles  = []
                    score      = 0
                    frame      = 0
                    ground_off = 0
                    state      = "playing"

        # ── Update ───────────────────────────────────────────────────────────
        if state == "playing":
            bird.update()
            ground_off += PIPE_SPEED

            # spawn pipes
            if frame % PIPE_FREQ == 0:
                col = PIPE_COLORS[pipe_color_idx % len(PIPE_COLORS)]
                pipe_color_idx += 1
                pipes.append(Pipe(col))

            for p in pipes:
                p.update()
                if not p.passed and p.x + p.W < Bird.X:
                    p.passed = True
                    score   += 1

            pipes = [p for p in pipes if not p.off_screen()]

            # collision
            brect = bird.get_rect()
            hit   = bird.y - Bird.R > GROUND_Y or bird.y + Bird.R < 0
            hit   = hit or any(p.collides(brect) for p in pipes)

            if hit:
                best  = max(best, score)
                state = "dead"
                for _ in range(30):
                    particles.append(Particle(Bird.X, bird.y))

        if state == "dead":
            for pt in particles:
                pt.update()
            particles = [pt for pt in particles if pt.life > 0]

        # ── Draw ─────────────────────────────────────────────────────────────
        draw_background()

        # clouds (static)
        for cx, cy in clouds:
            draw_cloud(cx, cy)

        # pipes
        for p in pipes:
            p.draw()

        # ground
        draw_ground(ground_off if state == "playing" else ground_off)

        # bird
        if state != "dead" or particles:
            bird.draw()

        # particles
        for pt in particles:
            pt.draw()

        # ── Overlays ─────────────────────────────────────────────────────────
        if state == "menu":
            # semi-transparent panel
            panel = pygame.Surface((360, 220), pygame.SRCALPHA)
            panel.fill((0, 0, 0, 120))
            screen.blit(panel, (W//2 - 180, H//2 - 170))

            draw_text_center("🐦 FLAPPY BIRD", font_big,   YELLOW,   H//2 - 155)
            draw_text_center("Colorful Edition",font_small, WHITE,    H//2 -  98)
            draw_text_center("SPACE / CLICK to Flap", font_med, WHITE, H//2 - 60)
            draw_text_center("Avoid the pipes!", font_small,(200,255,200), H//2 - 20)

        elif state == "playing":
            draw_score(score)

        elif state == "dead":
            panel = pygame.Surface((360, 260), pygame.SRCALPHA)
            panel.fill((0, 0, 0, 150))
            screen.blit(panel, (W//2 - 180, H//2 - 160))

            draw_text_center("GAME OVER",  font_big,   (255, 80, 80), H//2 - 145)
            draw_text_center(f"Score : {score}", font_med, WHITE,       H//2 -  80)
            draw_text_center(f"Best  : {best}",  font_med, YELLOW,      H//2 -  40)
            draw_text_center("SPACE / CLICK to Retry", font_small,
                             (180, 255, 180), H//2 + 10)

        pygame.display.flip()

if __name__ == "__main__":
    main()
