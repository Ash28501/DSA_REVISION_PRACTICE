def dfs_iterative(grid,start):
    row = len(grid)
    col = len(grid[0])
    visited = set([start])

    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    def dfs(r,c):
        for dr , dc in directions:
            nr =r+dr
            nc =c+dc

            if 0<=nr<row and 0<=nc<col:
                if (nr,nc) not in visited and grid[nr][nc]==0:
                    visited.add((nr,nc))
                    dfs(nr,nc)
    
    dfs(start[0],start[1])

    return visited

grid= [[0,0,1,0],
       [0,1,0,0],
       [0,0,0,1],
       [1,0,0,0]] 

print(dfs_iterative(grid,(0,0)))
            
    