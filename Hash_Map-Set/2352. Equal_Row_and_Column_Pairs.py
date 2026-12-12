from collections import Counter
class Solution(object):
    def equalPairs(self, grid):
        pair=0
        row_counter = Counter(tuple(grid[row]) for row in range(len(grid)))
            
        for j in range(len(grid)):
            col=tuple(grid[i][j] for i in range(len(grid)))
                
            pair=pair+row_counter[col]
        return pair
            
