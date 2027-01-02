class Solution(object):
    def orangesRotting(self, grid):
        fresh=0
        rotten=[]
        minutes=0
        rows,cols=len(grid),len(grid[0])
        for  row in range(rows):
            for col in range(cols):
                if(grid[row][col]==1):
                    fresh+=1
                elif(grid[row][col]==2):
                    rotten.append((row,col))
        while rotten and fresh!=0:
            minutes+=1
            curr=[]
            for ro,co in rotten:
                check=[(ro+1,co),(ro,co+1),(ro-1,co),(ro,co-1)]
                for r,c in check:
                    if(r>=0 and c>=0 and  r<rows and c< cols and grid[r][c]==1):
                        fresh-=1
                        grid[r][c]=2
                        curr.append((r,c))
                        if(fresh==0):
                            return minutes
            rotten=curr
        if(fresh==0 ):
            return minutes
        else:
            return -1
                
