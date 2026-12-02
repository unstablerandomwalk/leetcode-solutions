class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        i = 0
        j = len(nums)//2
        a = []
        while j < len(nums):
            a.append(nums[i])
            a.append(nums[j])
            i+=1
            j+=1
        return a