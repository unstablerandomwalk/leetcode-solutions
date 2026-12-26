class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        switches = [0] * 100
        for i in bulbs:
            switches[i-1] = (switches[i-1]+1)%2
        ans = []
        for i in range(len(switches)):
            if switches[i] == 1:
                ans.append(i+1)
        return ans