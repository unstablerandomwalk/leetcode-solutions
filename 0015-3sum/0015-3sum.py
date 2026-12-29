class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        prev = None
        for i in range(len(nums)):
            x = nums[i]
            if x == prev:
                continue
            elif x > 0:
                break
            else:
                l,r = i+1, len(nums)-1
                while l<r:
                    s = x + nums[l] + nums[r]
                    if s == 0:
                        res.append([x,nums[l], nums[r]])
                        while l < r and nums[l] == nums[l+1]:
                            l+=1
                        l+=1
                    elif s < 0:
                        l += 1
                    else:
                        r-=1
            prev = x
        return res