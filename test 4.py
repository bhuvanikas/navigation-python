import pygame
import random
import math

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Autonomous Robot Navigation")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 200, 0)

# Robot settings
robot_size = 20
robot_x, robot_y = 50, 50
robot_speed = 3

# Goal position
goal = pygame.Rect(WIDTH - 60, HEIGHT - 60, 30, 30)

# Obstacles
obstacles = []
for _ in range(20):  # 20 random obstacles
    x = random.randint(50, WIDTH-90)
    y = random.randint(50, HEIGHT-90)
    obstacles.append(pygame.Rect(x, y, 40, 40))

clock = pygame.time.Clock()
run = True

def distance(x1, y1, x2, y2):
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)

while run:
    clock.tick(30)
    WIN.fill(WHITE)

    # Draw goal
    pygame.draw.rect(WIN, GREEN, goal)

    # Draw obstacles
    for obs in obstacles:
        pygame.draw.rect(WIN, BLACK, obs)

    # Robot
    robot = pygame.Rect(robot_x, robot_y, robot_size, robot_size)
    pygame.draw.rect(WIN, BLUE, robot)

    # Move towards goal
    dx = goal.x - robot_x
    dy = goal.y - robot_y
    dist = distance(robot_x, robot_y, goal.x, goal.y)
    if dist != 0:
        robot_x += int(robot_speed * dx / dist)
        robot_y += int(robot_speed * dy / dist)

    # Obstacle avoidance (if collision → sidestep)
    for obs in obstacles:
        if robot.colliderect(obs):
            if abs(dx) > abs(dy):  # More horizontal movement
                robot_y += random.choice([-30, 30])  # sidestep
            else:
                robot_x += random.choice([-30, 30])

    # Check if reached goal
    if robot.colliderect(goal):
        font = pygame.font.SysFont(None, 50)
        text = font.render("Goal Reached!", True, RED)
        WIN.blit(text, (WIDTH//2 - 120, HEIGHT//2))
        pygame.display.update()
        pygame.time.delay(3000)
        run = False

    pygame.display.update()

    # Exit condition
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()

