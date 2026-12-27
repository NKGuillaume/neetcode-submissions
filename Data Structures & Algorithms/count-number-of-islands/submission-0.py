class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ans=0
        for i in range(len(grid)):
            for n in range(len(grid[i])):
                if grid[i][n] == "1":
                    print(i)
                    print(n)
                    ans += 1
                    grid[i][n] = "0"
                    self.sur(grid, i, n)
            
        return ans

    def sur(self , grid, i , n ):
        r=i
        c=n

        if  r+1 <= len(grid)-1 and grid[r+1][c] == "1":
            grid[r+1][c] = "0"
            self.sur( grid, r+1, c)
            print( "down")

        if r-1 >= 0 and grid[ r-1][c] == "1":
            grid[r-1][c] = "0"
            self.sur( grid, r-1, c)
            print("up")
            
        if c-1 >= 0  and grid [r][c-1] == "1":
            grid[i][c-1] = "0"
            self.sur( grid, r, c-1)
            print("right")

        if c+1 <= len(grid[r]) -1  and grid[ r][c+1] == "1":
            grid[r][c+1] = "0"
            self.sur(grid, r , c+1)
            print("left")
