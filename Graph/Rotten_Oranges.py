from typing import List
from collections import deque
def orangesRotting( grid: List[List[int]]) -> int:
    if not grid or not grid[0]:
        return -1
    
    rows = len(grid)
    cols = len(grid[0])
    queue = deque()
    count = 0
    direction = [(0,-1),(-1,0),(0,1),(1,0)]
    minutes = 0


    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 2:
                queue.append((row,col,0))

            elif grid[row][col] == 1:
                count +=1

    while queue:
        cr,cc ,min = queue.popleft()
        minutes = max(min,minutes)
        for dr , dc in direction:
            nr = cr + dr
            nc = cc + dc
            if 0 <= nr < rows and 0 <= nc <cols and grid[nr][nc] == 1:
                grid [nr][nc] = 2
                queue.append((nr,nc,min+1))
                count -=1

            
        
    return -1 if count > 0 else minutes 



# grid = [[1,1,0],
#         [0,1,1],
#         [0,1,2]]
# # Output: 4w


grid =[[1,0,1],
       [0,2,0],
       [1,0,1]]

print(orangesRotting(grid))