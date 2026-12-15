from typing import List


def solve(board: List[List[str]]) -> None:
    if not board or not board[0]:
        return 
    
    cal = []
    rows = len(board)
    cols = len(board[0])
    border  = set([(0,c)for c in range(cols)] + [(r,0) for r in range (rows)]+[(rows-1,c) for c in range(cols)]+[(r,cols-1) for r in range(rows)])
    # print(border)
    
    def check(r, c):
            if 0 <= r < rows and 0 <= c <cols and border[r][c] == 'O':
                 return 
            if check (sr,sc-1) == None:
                 cal.append((sr,sc-1))
            check (sr-1,sc)
            check (sr,sc+1)
            check (sr+1,sc )

    
    
    
    
    
    for sr , sc in border:
        if board[sr][sc] == 'O':
            check (sr,sc)



             

board = [
  ["X","X","X","X"],
  ["X","O","O","X"],
  ["X","X","O","X"],
  ["X","O","X","X"]
]

solve(board)

# [ 
#   ["X","X","X","X"],
#   ["X","X","X","X"],
#   ["X","X","X","X"],
#   ["X","O","X","X"]
# ]