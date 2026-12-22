class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort(key=lambda x: x[0])
        heap = [] # (end, room_id)
        cnt = [0]*n

        for i in range(n):
            heapq.heappush(heap, (0, i))

        for s, e in meetings:
            while heap and heap[0][0] < s:
                end, idx = heapq.heappop(heap)
                heapq.heappush(heap, (s, idx))
            
            start, idx = heapq.heappop(heap)
            heapq.heappush(heap, (start+(e-s), idx))
            cnt[idx]+=1

        return cnt.index(max(cnt))