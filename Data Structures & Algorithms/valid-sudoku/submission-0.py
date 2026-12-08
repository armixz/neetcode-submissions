class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            seen = set()
            for col in range(9):
                number = board[row][col]
                if number != '.':
                    if number not in seen:
                        seen.add(number)
                    else:
                        return False
        
        for col in range(9):
            seen = set()
            for row in range(9):
                number = board[row][col]
                if number != '.':
                    if number not in seen:
                        seen.add(number)
                    else:
                        return False
        
        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                seen = set()
                for r in range(3):
                    for c in range(3):                        
                        number = board[box_r + r][box_c + c]
                        if number != '.':
                            if number not in seen:
                                seen.add(number)
                            else:
                                return False

        return True