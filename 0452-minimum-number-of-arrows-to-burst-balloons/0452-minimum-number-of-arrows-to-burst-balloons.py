from operator import itemgetter
class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key = itemgetter(1))
        arrows = 0
        last = float('-inf')
        for bottom, top in points:
            if bottom > last:
                arrows+=1
                last = top
        return arrows