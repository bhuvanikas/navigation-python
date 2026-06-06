import pygame
import heapq

# Initialize
pygame.init()
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 30, 30
CELL_SIZE = WIDTH // COLS
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Autonomous Robot Path Planning")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE  = (0, 0, 255)
GREEN = (0, 255, 0)
RED   = (255, 0, 0)

# Obstacles
obstacles = {(5,5),(5,6),(5,7),(10,10),(11,10),(12,10),(15,20)}

start = (0, 0)
goal = (20, 25)

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(start, goal):
    open_list = []
    heapq.heappush(open_list, (0, start))
    came_from = {}
    g_score = {start: 0}
    while open_list:
        _, current = heapq.heappop(open_list)
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            neighbor = (current[0]+dx, current[1]+dy)
            if 0 <= neighbor[0] < ROWS and 0 <= neighbor[1] < COLS:
                if neighbor in obstacles: 
                    continue
                temp_g = g_score[current] + 1
                if neighbor not in g_score or temp_g < g_score[neighbor]:
                    g_score[neighbor] = temp_g
                    f = temp_g + heuristic(neighbor, goal)
                    heapq.heappush(open_list, (f, neighbor))
                    came_from[neighbor] = current
    return None

path = astar(start, goal)

# Main loop
run = True
i = 0
clock = pygame.time.Clock()

while run:
    clock.tick(5)
    WIN.fill(WHITE)

    # Draw grid
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(WIN, BLACK, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(WIN, BLACK, (0, y), (WIDTH, y))

    # Obstacles
    for obs in obstacles:
        pygame.draw.rect(WIN, BLACK, (obs[1]*CELL_SIZE, obs[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Path
    if path:
        for p in path:
            pygame.draw.rect(WIN, GREEN, (p[1]*CELL_SIZE, p[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Robot
    if path and i < len(path):
        r = path[i]
        pygame.draw.rect(WIN, BLUE, (r[1]*CELL_SIZE, r[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        i += 1

    # Goal
    pygame.draw.rect(WIN, RED, (goal[1]*CELL_SIZE, goal[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()
