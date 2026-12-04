class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        d = {}
        def adder(n):
            sum = 0
            for i in range(n):
                sum+=i
            return sum
        for i in range(len(nums)):
            d[nums[i]] = d.get(nums[i], 0) + 1
        sum = 0
        for i in d.values():
            sum += adder(i)
        return sum