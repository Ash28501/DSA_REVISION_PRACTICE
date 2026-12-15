from typing import List
from collections import deque

def pacificAtlantic( heights: List[List[int]]) -> List[List[int]]:
    if not heights or not heights[0]:
        return []
    
    rows = len(heights)
    cols = len(heights[0])
  
  
    def check(start ):
        
        queue = deque(start)
        visited = set(start)
        direction = [(0,-1),(-1,0),(0,1),(1,0)]
        ans= []

        while queue:
            r , c = queue.popleft()
            for dr ,dc in direction:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr,nc) not in visited and heights[nr][nc] >= heights[r][c]:
                    
                    visited.add((nr,nc))
                    queue.append((nr,nc))

                

        return visited
    
    pac_start = [(0,c) for c in range(cols)]+[(r,0) for r in range(rows)]
    atl_start = [(rows-1,c) for c in range(cols)] +[(r,cols-1) for r in range(rows)]


    pac = check(pac_start)
    atl = check(atl_start)

    return  [[r,c] for r,c in pac & atl]
    








heights = [
  [4,2,7,3,4],
  [7,4,6,4,7],
  [6,3,5,3,6]
]

print(pacificAtlantic(heights))

# Output: [[0,2],[0,4],[1,0],[1,1],[1,2],[1,3],[1,4],[2,0]]
  