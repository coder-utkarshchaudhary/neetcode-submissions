class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        stack = [intervals[0]]
        n = len(intervals)
        for i in range(1, n):
            top_s, top_e = stack.pop()
            curr_s, curr_e = intervals[i]
            if curr_s <= top_e:
                stack.append([top_s, max(curr_e, top_e)])
            else:
                stack.append([top_s, top_e])
                stack.append(intervals[i])
        
        return stack