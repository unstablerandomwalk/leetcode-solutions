class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        D = {}
        for x,y in enumerate(numbers):
            if target - y in D:
                return [D[target-y]+1, x+1]
            D[y] = x
        