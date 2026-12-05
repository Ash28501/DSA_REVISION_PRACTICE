from collections import deque
from typing import List

def numIslands( grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    
    rows,cols = len(grid),len(grid[0])
    visited  = set()
    count = 0

    directions =[(-1,0),(1,0),(0,-1),(0,1)]

    def dfs(row,col):
        if (row<0 or row>=rows or col<0 or col>=cols or grid[row][col]=='0' or(row,col) in visited ):
            return
        
        visited.add((row,col))
        for dr,dc in directions:
            dfs(row + dr, col + dc)

    for row in range(rows):
        for col in range(cols):
            if grid[row][col]=='1' and (row,col) not in visited:
                count+=1
                dfs(row,col)

    return count






grid = [
    ["1","1","0","0","1"],
    ["1","1","0","0","1"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
  ]

print(numIslands(grid))