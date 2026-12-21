class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ans = [0]*n
        stack = [] # pair (temp, idx)
        for idx,temp in enumerate(temperatures):
            while stack and temp>stack[-1][0]:
                top_temp, top_idx = stack.pop()
                ans[top_idx] = idx - top_idx
            stack.append((temp, idx))

        return ans