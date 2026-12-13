class Solution:
    def climbStairs(self, n: int) -> int:
        if n<=2:
            return n

        second_last, last = 1, 2
        for i in range(3, n+1):
            ways = second_last + last
            second_last = last
            last = ways

        return last 