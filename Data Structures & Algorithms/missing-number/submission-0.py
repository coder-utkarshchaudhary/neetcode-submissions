class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        _sum = sum(nums)
        n = len(nums)
        return n*(n+1)//2 - _sum