class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def checker(r,s,l):
            for pr, ps in l:
                if pr == r:
                    return False
                if ps == s:
                    return False
                if pr // 3 == r // 3 and ps // 3 == s // 3:
                    return False
            return True
        h = {}
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == ".":
                    continue
                if board[i][j] not in h:
                    h[board[i][j]] = [[i,j]]
                else:
                    if checker(i,j,h[board[i][j]]):
                        h[board[i][j]].append([i,j])
                    else:
                        return False
        return True
        