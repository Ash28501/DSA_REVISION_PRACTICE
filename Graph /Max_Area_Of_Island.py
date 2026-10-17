from typing import List
def maxAreaOfIsland( grid: List[List[int]]) -> int:
    
    rows = len(grid)
    cols = len(grid[0])
    max_area = 0
    visited = set()
    dir = [(-1,0),(1,0),(0,-1),(0,1)]

    def dfs(row,col):
        if row < 0 or row >= rows or col< 0 or col >= cols or (row,col) in visited or grid[row][col] == 0:
            return 0
        
        visited.add((row,col))
        area = 1

        for dr_row, dr_col in dir:
            new_row = row + dr_row
            new_col = col + dr_col
            area += dfs(new_row,new_col)
        return area



    for row in range(rows):
        for col in range(cols):
            if grid[row][col] == 1 and (row,col) not in visited:
                current_area = dfs(row,col)
                max_area = max(max_area,current_area)
    
    return max_area

grid = [
  [0,1,1,0,1],
  [1,0,1,0,1],
  [0,1,1,0,1],
  [0,1,0,0,1]
]

print(maxAreaOfIsland(grid))