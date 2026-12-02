class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        count = 0
        for i in nums:
            a = str(i)
            if len(a) % 2 == 0:
                count += 1
        return count