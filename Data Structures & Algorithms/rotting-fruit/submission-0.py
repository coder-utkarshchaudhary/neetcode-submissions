class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        rotten = []
        n, m = len(grid), len(grid[0])
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    fresh+=1
                elif grid[i][j]==2:
                    rotten.append((i,j))
        
        dirs = [(0,1), (0,-1), (1,0), (-1,0)]
        cnt = 0
        while rotten and fresh:
            for _ in range(len(rotten)):
                i,j = rotten.pop(0)
                for dx, dy in dirs:
                    nx, ny = i+dx, j+dy
                    if nx>=0 and nx<n and ny>=0 and ny<m and grid[nx][ny]==1 and grid[nx][ny]:
                        grid[nx][ny]=2
                        fresh-=1
                        rotten.append((nx,ny))
            cnt+=1
        
        return cnt if fresh==0 else -1