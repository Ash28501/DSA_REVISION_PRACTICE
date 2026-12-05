from collections import deque


def bfs_am(grid,start):
    row,col = len(grid),len(grid[0])
    sr,sc = start

    visited = set([(start)])
    queue = deque([(sr,sc,0)])
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    while queue:
        r,c,d = queue.popleft()

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if 0<=nr<row and 0<=nc<col:
                if (nr,nc) not in visited and grid[nr][nc]==0:
                    visited.add((nr,nc))
                    queue.append((nr,nc,d+1))


    return visited


grid= [[0,0,1,0],
       [0,1,0,0],
       [0,0,0,1],
       [1,0,0,0]]  

print(bfs_am(grid,(0,0)))