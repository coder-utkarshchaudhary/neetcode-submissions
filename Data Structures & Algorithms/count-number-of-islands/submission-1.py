class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n, m = len(grid), len(grid[0])
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        def dfs(x,y):
            if x<0 or x>=n or y<0 or y>=m or grid[x][y]=="0" or grid[x][y]=="#":
                return
            grid[x][y]="#"
            for dx,dy in dirs:
                nx,ny = x+dx,y+dy
                dfs(nx,ny)
        
        if not grid:
            return 0
        
        count = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j]=="1":
                    dfs(i,j)
                    count+=1
        
        return count