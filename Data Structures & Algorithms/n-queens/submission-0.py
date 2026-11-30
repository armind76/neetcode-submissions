class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [["."]*n for i in range(n)]
        col = set()
        posDiag = set()
        negDiag = set()
        def dfs(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            for i in range(n):

                if i not in col:
                    if r+i not in posDiag:
                        if r-i not in negDiag:

                            col.add(i)
                            posDiag.add(r+i)
                            negDiag.add(r-i)
                            board[r][i] = "Q"
                        
                            dfs(r+1)
                            col.remove(i)
                            posDiag.remove(r+i)
                            negDiag.remove(r-i)
                            board[r][i] = "."

        dfs(0)
        
        return res