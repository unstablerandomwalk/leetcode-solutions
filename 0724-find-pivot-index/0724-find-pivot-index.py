class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        for p in range(len(nums)):
            if left == total - left - nums[p]:
                return p
            left += nums[p]
        return -1