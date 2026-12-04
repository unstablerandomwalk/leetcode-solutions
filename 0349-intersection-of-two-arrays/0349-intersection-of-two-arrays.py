from collections import Counter
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        d = Counter(nums1) & Counter(nums2)
        return list(d.keys())
        