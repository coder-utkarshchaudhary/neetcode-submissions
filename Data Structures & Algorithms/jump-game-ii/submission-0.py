class Solution:
    def jump(self, nums: List[int]) -> int:
        ans = 0
        current_max_dist = 0
        farthest = 0
        for i in range(len(nums)-1):
            farthest = max(farthest, i+nums[i])
            if i==current_max_dist:
                ans+=1
                current_max_dist = farthest
        
        return ans