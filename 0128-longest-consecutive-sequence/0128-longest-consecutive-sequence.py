class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        temp = 0
        for i in s:
            length = 1
            if i-1 in s:
                continue
            while i + length in s:
                length += 1
            temp = max(temp, length)
        return temp
