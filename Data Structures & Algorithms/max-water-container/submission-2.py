class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        leftMax, rightMax = 0, n-1
        area = 0
        while leftMax < rightMax:
            area = max(area, min(heights[rightMax], heights[leftMax])*(rightMax-leftMax))
            if heights[leftMax] > heights[rightMax]:
                rightMax-=1
            else:
                leftMax+=1
        
        return area