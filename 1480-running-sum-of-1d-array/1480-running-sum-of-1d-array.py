class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        ans = []
        temp = 0
        for i in nums:
            temp += i
            ans.append(temp)
        return ans