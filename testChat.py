import random
from collections import deque

# Paramètres
W = 39   # largeur en tuiles (impair recommandé)
H = 31   # hauteur en tuiles (impair recommandé)
SYMMETRY = 'horizontal'  # 'horizontal' or None
LOOP_REMOVALS = 300      # plus = plus de boucles
CREATE_TUNNEL = True     # passage gauche-droite
SEED = None

if SEED is not None:
    random.seed(SEED)

# Représentation : True = mur, False = couloir
def make_grid(w, h):
    return [[True for _ in range(w)] for __ in range(h)]

# Carving with DFS on odd cells
def carve_dfs(grid):
    h = len(grid); w = len(grid[0])
    # start at an odd cell
    start = (1,1)
    stack = [start]
    grid[start[1]][start[0]] = False
    dirs = [(2,0),(-2,0),(0,2),(0,-2)]
    while stack:
        x,y = stack[-1]
        random.shuffle(dirs)
        carved = False
        for dx,dy in dirs:
            nx,ny = x+dx, y+dy
            if 0 < nx < w-1 and 0 < ny < h-1 and grid[ny][nx]:
                # knock down wall between
                grid[ (y+ny)//2 ][ (x+nx)//2 ] = False
                grid[ny][nx] = False
                stack.append((nx,ny))
                carved = True
                break
        if not carved:
            stack.pop()
    return grid

# Mirror horizontally (left-right)
def apply_symmetry(grid):
    h = len(grid); w = len(grid[0])
    mid = w//2
    for y in range(h):
        for x in range(mid):
            grid[y][w-1-x] = grid[y][x]
    return grid

# Remove random walls to create loops (but avoid creating 2x2 empty blocks of walls if undesired)
def make_loops(grid, removals):
    h = len(grid); w = len(grid[0])
    tries = 0
    while removals > 0 and tries < removals*10:
        tries += 1
        x = random.randrange(1, w-1)
        y = random.randrange(1, h-1)
        if grid[y][x]:  # is wall -> consider removing
            # simple check: don't create 2x2 block of walls removal leading to large open block?
            # For Pac-Man style we want open areas; we'll allow most removals but keep borders intact.
            # Also keep ghost house area (optional) safe — omitted here for simplicity.
            grid[y][x] = False
            removals -= 1
    return grid

# Ensure outer border walls
def enforce_borders(grid):
    h = len(grid); w = len(grid[0])
    for x in range(w):
        grid[0][x] = True
        grid[h-1][x] = True
    for y in range(h):
        grid[y][0] = True
        grid[y][w-1] = True

# Create tunnel (left-right wrap) by knocking walls at middle row
def create_tunnel(grid):
    h = len(grid); w = len(grid[0])
    mid_row = h//2
    grid[mid_row][0] = False
    grid[mid_row][w-1] = False

# Check connectivity (BFS) across corridors
def is_connected(grid):
    h = len(grid); w = len(grid[0])
    start = None
    for y in range(h):
        for x in range(w):
            if not grid[y][x]:
                start = (x,y); break
        if start: break
    if not start: return False
    q = deque([start])
    seen = {start}
    while q:
        x,y = q.popleft()
        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx,ny = x+dx,y+dy
            if 0<=nx<w and 0<=ny<h and not grid[ny][nx] and (nx,ny) not in seen:
                seen.add((nx,ny)); q.append((nx,ny))
    # count corridors
    total = sum(1 for y in range(h) for x in range(w) if not grid[y][x])
    return len(seen) == total

# Build maze
grid = make_grid(W,H)
enforce_borders(grid)
grid = carve_dfs(grid)
if SYMMETRY == 'horizontal':
    grid = apply_symmetry(grid)
grid = make_loops(grid, LOOP_REMOVALS)
if CREATE_TUNNEL:
    create_tunnel(grid)
enforce_borders(grid)

# ensure connectivity; if not, try a few times or re-run carving
if not is_connected(grid):
    # simple fallback: rerun carving until connected (should rarely trigger)
    for _ in range(5):
        grid = make_grid(W,H)
        enforce_borders(grid)
        grid = carve_dfs(grid)
        if SYMMETRY == 'horizontal': grid = apply_symmetry(grid)
        grid = make_loops(grid, LOOP_REMOVALS)
        if CREATE_TUNNEL: create_tunnel(grid)
        enforce_borders(grid)
        if is_connected(grid):
            break

# Print ASCII
for row in grid:
    print(''.join('#' if cell else ' ' for cell in row))
