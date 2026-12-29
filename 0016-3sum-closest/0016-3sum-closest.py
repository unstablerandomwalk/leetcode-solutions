class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        best = float('-inf')
        prev = None
        for i in range(len(nums)):
            x = nums[i]
            if x == prev:
                continue
            else:
                l,r = i+1, len(nums) - 1
                while l < r:
                    s = x + nums[l] + nums[r]
                    if s == target:
                        return target
                    if abs(best-target) > abs(s-target):
                        best = s
                    if s > target:
                        r-=1
                    elif s < target:
                        l += 1
            prev = x
        return best
                    