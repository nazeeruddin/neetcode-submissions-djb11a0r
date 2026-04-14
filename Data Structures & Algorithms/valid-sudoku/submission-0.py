class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowhash = defaultdict(list)
        colhash = defaultdict(list)
        squarehash = defaultdict(list)
        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if (board[r][c] in rowhash[r] or
                    board[r][c] in colhash[c] or
                    board[r][c] in squarehash[(r//3,c//3)]):
                    return False
                colhash[c].append(board[r][c])
                rowhash[r].append(board[r][c])
                squarehash[(r // 3, c // 3)].append(board[r][c])

        return True
        