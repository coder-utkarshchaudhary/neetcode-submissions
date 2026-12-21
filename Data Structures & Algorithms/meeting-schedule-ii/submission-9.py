"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        max_end_time = max(intervals, key=lambda x: x.end).end
        bitmask = [0]*(max_end_time)
        cnt = 0
        for interval in intervals:
            start, end = interval.start, interval.end
            for i in range(start, end):
                bitmask[i]+=1
        
        return max(bitmask)