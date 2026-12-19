class Solution:
    def maxArea(self, heights: List[int]) -> int:
        def area(left, right):
            return (right-left)*(min(heights[left], heights[right]))
        
        n = len(heights)
        left, right = 0, n-1
        ans = 0
        while left<right:
            ans = max(ans, area(left, right))
            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1
            
        return ans