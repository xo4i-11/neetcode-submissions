class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if len(board) == 0 and len(board[0]) == 0:
            return True
        
        rows =defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)
        
        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue

                if (board[r][c] in rows[r] or
                   board[r][c] in cols[c] or
                   board[r][c] in squares[(r//3, c//3)]):
                   return False
            
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r//3,c//3)].add(board[r][c])

        return True



"""
problem:
- 9x9 board
- row must contain 1-9
- col must contain 1-9
- each 3x3 sub box must contain 1-9

clarification:
- if the board is empty => true

approach:
- since we need to track the duplication in row, col, square => use set. we also combine using hashmap such that:
    + key = the number of row, col or square
    + val = a set 

- we create a hashmap for rows, cols, squares to track the seen elem in each row, col, square
"""