class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        h = len(board[0])
        rows = [set() for _ in range(n)]
        cols = [set() for _ in range(n)]
        boxes = [set() for _ in range(n)]

        for r in range(n):
            for c in range(h):
                v = board[r][c]
                if v == ".":
                    continue
                b = (r//3) * 3 + c//3
                if v in boxes[b] or v in rows[r] or v in cols[c]:
                    return False
                else:
                    boxes[b].add(v)
                    rows[r].add(v)
                    cols[c].add(v)
        return True
    
              