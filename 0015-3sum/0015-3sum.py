class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        used = set()
        for i in range(len(nums)):
            if nums[i] not in used:
                x = nums[i]
                inner_used = set()
                h = {}
                for j in range(i+1, len(nums)):
                    if - (x+nums[j]) in h and nums[j] not in inner_used:
                        res.append([x,-(x+nums[j]), nums[j]])
                        inner_used.add(nums[j])
                    else:
                        h[nums[j]] = j
                used.add(x)
        return res