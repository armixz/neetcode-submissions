class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score_board = []
        for o in operations:
            if o == "C":
                score_board.pop()
            elif o == "D":
                score_board.append(score_board[-1] * 2)
            elif o == "+":
                score_board.append(score_board[-1] + score_board[-2]) 
            else:
                score_board.append(int(o))
        
        score = 0
        for s in score_board:
            score = score + s
        return score
