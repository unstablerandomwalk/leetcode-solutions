from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        if len(nums) < 3:
            return list(set(nums))
        cnt = Counter(nums)
        return [c for c,v in cnt.items() if v > len(nums)//3]