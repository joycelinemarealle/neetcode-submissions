class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rows = collections.defaultdict(set)
        cols= collections.defaultdict(set)
        squares = collections.defaultdict(set)
        

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue

                if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[r//3,c//3]: return False

                #add to partocular row[r],col[c] three set
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                squares[r//3,c//3].add(board[r][c])
        return True



        
       

        #for every row check every column every cell and see if not duplicate. check in rows set, cols set and squares set
        #if it is not valid return False
        #if not in set then add it to rows, cols, squares
        #squares (r[]//3, c[]//3) rows[r] cols[c]