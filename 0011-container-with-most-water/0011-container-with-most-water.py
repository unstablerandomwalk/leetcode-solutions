class Solution:
    def maxArea(self, height: List[int]) -> int:
        max_area = 0
        l,r = 0,len(height)-1
        while l<r:
            h = height[l] if height[l] < height[r] else height[r]
            area = h * (r-l)
            if area > max_area:
                max_area = area
            if height[l]>height[r]:
                r-=1
            else:
                l+=1
        return max_area

