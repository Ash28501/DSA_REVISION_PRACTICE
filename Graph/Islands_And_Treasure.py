from typing import List
from collections import deque
def islandsAndTreasure(grid: List[List[int]]) -> None:
    rows, cols = len(grid), len(grid[0])
    INF = 2147483647
    queue = deque()
    dir = [(-1,0),(0,1),(1,0),(0,-1)]

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 0:
                queue.append((row,col))


    while queue:
        r, c = queue.popleft()

        for dr,dc in dir:
            nr = r + dr
            nc = c + dc
            if 0 <= nr < rows and 0 <= nc < cols  and grid[nr][nc]==INF :
                grid[nr][nc] = grid[r][c] + 1   # one step farther
                queue.append((nr, nc))

Input =[
  [2147483647,-1,0,2147483647],
  [2147483647,2147483647,2147483647,-1],
  [2147483647,-1,2147483647,-1],
  [0,-1,2147483647,2147483647]
]
    

islandsAndTreasure(Input)
print(Input)



    








# Output: [
#   [3,-1,0,1],
#   [2,2,1,-1],
#   [1,-1,2,-1],
#   [0,-1,3,4]
# ]