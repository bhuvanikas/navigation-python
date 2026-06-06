import matplotlib.pyplot as plt
import random

# Grid size
GRID_SIZE = 15

# Obstacles define பண்ணறது (fixed / random)
obstacles = [(3,3), (3,4), (4,4), (6,7), (7,7), (8,7)]

# Start and Goal
start = (0,0)
goal = (10,10)

# Robot path
path = [start]
x, y = start

while (x, y) != goal:
    if x < goal[0]:
        next_x, next_y = x+1, y
    elif y < goal[1]:
        next_x, next_y = x, y+1
    else:
        break
    
    # Check obstacle
    if (next_x, next_y) in obstacles:
        # avoid பண்ணணும் → y increase பண்ணி move பண்ணிடு
        next_x, next_y = x, y+1
    
    path.append((next_x, next_y))
    x, y = next_x, next_y

# Plotting
plt.figure(figsize=(6,6))
# Obstacles
for ox, oy in obstacles:
    plt.scatter(ox, oy, c='red', marker='s', s=100)

# Path
px, py = zip(*path)
plt.plot(px, py, '-o', c='blue')

plt.title("Robot Path with Obstacle Avoidance")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()
