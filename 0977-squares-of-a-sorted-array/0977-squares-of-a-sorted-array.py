class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        squares = [x**2 for x in nums]
        return sorted(squares)