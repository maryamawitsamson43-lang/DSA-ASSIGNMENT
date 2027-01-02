class Solution(object):
    def nearestExit(self, maze, entrance):
        cells=deque([(entrance[0],entrance[1],0)])
        maze[entrance[0]][entrance[1]]="+"
        rowlen,collen=len(maze),len(maze[0])
        while cells:
            row,col,step=cells.popleft()
            check=[(row+1,col),(row,col+1),(row-1,col),(row,col-1)]
            for r,c in check:
                if (r>=0 and c>=0 and r<rowlen and c<collen and maze[r][c]=="."):
                    if(r==0 or c==0 or r==rowlen-1 or c==collen-1):
                        return step+1
                    cells.append((r,c,step+1))
                    maze[r][c]="+"
        return -1
