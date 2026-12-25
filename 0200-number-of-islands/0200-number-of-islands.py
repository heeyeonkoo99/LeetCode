class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m,n=len(grid),len(grid[0])
        visited=[[False]*n for _ in range(m)]
        cnt=0
        d=[[-1,0],[0,-1],[0,1],[1,0]]
        def dfs(i,j):
            if i<0 or j<0 or i>=m or j>=n:
                return False
            if visited[i][j]:
                return 
            if grid[i][j]=="0":
                return
            visited[i][j]=True
            for dx,dy in d:
                nx,ny=i+dx,j+dy
                dfs(nx,ny)

        
        for i in range(m):
            for j in range(n):
                if not visited[i][j] and grid[i][j]=="1":
                    dfs(i,j)
                    cnt+=1
        return cnt