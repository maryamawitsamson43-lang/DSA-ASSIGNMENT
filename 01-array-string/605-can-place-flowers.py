class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        if len(flowerbed) == 1:
            if flowerbed[0] == 0:
                return n <= 1
            else:
                return n == 0
        if n == 0:
                        return True
        i=0

        while i<len(flowerbed):
            if (flowerbed[i]==0):
                left=(i==0 or flowerbed[i-1]==0)
                right=(i==len(flowerbed)-1 or flowerbed[i+1]==0)
                if(left and right):
                    flowerbed[i]=1
                    n=n-1
                    if n == 0:
                        return True
                    i=i+2
                    continue
            i=i+1
        return False

        
        
            
