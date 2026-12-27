class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        answer=0
        
        for i in range (len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1:
                    grid[i][j]=0

                    temp = self.sur(grid, i , j )
                    answer= max(answer ,temp)
        return answer
    def sur( self, grid, i, j):
        r=i
        c=j
        temp =1
        if r-1  >= 0 and grid[r-1][c] == 1:
            grid[r-1][c] =0
            temp += self.sur(grid, r-1 , c )
        if r+1 <= len(grid) -1 and grid[r+1][c] == 1:
            grid[r+1][c] = 0
            temp += self.sur(grid, r+1 , c)
        if c-1  >= 0 and grid[r][c-1] == 1:
            grid[r][c-1] =0
            temp += self.sur(grid, r , c-1 )

        if c+1 <= len(grid[0])-1  and grid[r][c+1] == 1:
            grid[r][c+1] =0
            temp += self.sur(grid, r , c+1)
        return temp


