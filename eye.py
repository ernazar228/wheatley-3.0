
import pygame
import math
import sys

pygame.init()

WIDTH, HEIGHT = 800, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wheatley - Eye Expressions")

clock = pygame.time.Clock()

# Цвета
BG = (5, 7, 12)
METAL = (125, 133, 140)
METAL_DARK = (65, 72, 82)
DARK = (25, 29, 39)
WHITE = (210, 225, 235)
BLUE_DARK = (10, 65, 140)
BLUE = (25, 115, 220)
BLUE_LIGHT = (50, 165, 255)
CYAN = (105, 215, 255)

CENTER = (WIDTH // 2, HEIGHT // 2)

# Эмоции: верхнее и нижнее веко
EXPRESSIONS = {
    1: {"name": "NEUTRAL", "top": 0, "bottom": 0},
    2: {"name": "SURPRISED", "top": -0.15, "bottom": -0.15},
    3: {"name": "ANGRY", "top": 0.55, "bottom": 0.05},
    4: {"name": "SCARED", "top": 0.05, "bottom": 0.30},
}

current_expression = 1

pupil_x = 0
pupil_y = 0

current_top = 0
current_bottom = 0

MAX_MOVE = 32

def draw_eyelid(center, radius, amount, top=True):
    """Рисует механическое веко поверх линзы."""

    if amount <= 0:
        return

    amount = min(amount, 0.9)

    # Высота закрываемой части
    cover = int(radius * amount)

    if top:
        rect = pygame.Rect(
            center[0] - radius - 2,
            center[1] - radius - 2,
            radius * 2 + 4,
            cover + 2
        )
    else:
        rect = pygame.Rect(
            center[0] - radius - 2,
            center[1] + radius - cover,
            radius * 2 + 4,
            cover + 4
        )

    pygame.draw.rect(screen, METAL_DARK, rect)

    # Металлический край века
    if top:
        y = center[1] - radius + cover
    else:
        y = center[1] + radius - cover

    pygame.draw.line(
        screen,
        METAL,
        (center[0] - radius + 5, y),
        (center[0] + radius - 5, y),
        6
    )


def draw_eye(center):
    # Внешняя оправа
    pygame.draw.circle(screen, METAL_DARK, center, 205)
    pygame.draw.circle(screen, METAL, center, 195)

    # Внутреннее кольцо
    pygame.draw.circle(screen, DARK, center, 174)
    pygame.draw.circle(screen, METAL_DARK, center, 170)
    pygame.draw.circle(screen, WHITE, center, 165, 3)

    # Механические деления
    for angle in range(0, 360, 30):
        rad = math.radians(angle)

        x1 = center[0] + math.cos(rad) * 135
        y1 = center[1] + math.sin(rad) * 135

        x2 = center[0] + math.cos(rad) * 155
        y2 = center[1] + math.sin(rad) * 155

        pygame.draw.line(
            screen, METAL,
            (int(x1), int(y1)),
            (int(x2), int(y2)), 2
        )

    # Линза
    pygame.draw.circle(screen, (5, 35, 80), center, 110)
    pygame.draw.circle(screen, BLUE_DARK, center, 103)
    pygame.draw.circle(screen, BLUE, center, 88)
    pygame.draw.circle(screen, BLUE_LIGHT, center, 67)
    pygame.draw.circle(screen, CYAN, center, 38)

    # Блик
    pygame.draw.circle(
        screen, WHITE,
        (center[0] - 22, center[1] - 25), 9
    )

    # Веки
    draw_eyelid(center, 105, current_top, top=True)
    draw_eyelid(center, 105, current_bottom, top=False)


running = True

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                current_expression = 1
            elif event.key == pygame.K_2:
                current_expression = 2
            elif event.key == pygame.K_3:
                current_expression = 3
            elif event.key == pygame.K_4:
                current_expression = 4
            elif event.key == pygame.K_ESCAPE:
                running = False

    # Плавное изменение эмоции
    target = EXPRESSIONS[current_expression]

    current_top += (target["top"] - current_top) * min(1, dt * 5)
    current_bottom += (target["bottom"] - current_bottom) * min(1, dt * 5)

    # Движение зрачка за мышью
    mouse_x, mouse_y = pygame.mouse.get_pos()

    dx = mouse_x - CENTER[0]
    dy = mouse_y - CENTER[1]

    distance = math.hypot(dx, dy)

    if distance > MAX_MOVE:
        dx = dx / distance * MAX_MOVE
        dy = dy / distance * MAX_MOVE

    pupil_x += (dx - pupil_x) * min(1, dt * 7)
    pupil_y += (dy - pupil_y) * min(1, dt * 7)

    eye_center = (
        int(CENTER[0] + pupil_x),
        int(CENTER[1] + pupil_y)
    )

    screen.fill(BG)

    draw_eye(eye_center)

    # Название эмоции
    font = pygame.font.SysFont("Arial", 20, bold=True)
    label = font.render(
        EXPRESSIONS[current_expression]["name"],
        True, WHITE
    )
    screen.blit(label, (20, 20))

    pygame.display.flip()

pygame.quit()
sys.exit()
