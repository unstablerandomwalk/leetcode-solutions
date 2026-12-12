class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        result = [0]
        for i in gain:
            result.append(i+result[-1])
        return max(result)