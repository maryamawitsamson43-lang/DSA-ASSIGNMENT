class Solution(object):
    def maxArea(self, height):
       area=0
       l=0
       r=len(height)-1
       while r>l:
        area=max(area,(r-l)*min(height[l],height[r]))
        if height[l] < height[r]:
        
              l=l+1
        else:
              r -= 1
        
       return area
