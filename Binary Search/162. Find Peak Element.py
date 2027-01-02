class Solution(object):
    def findPeakElement(self, nums):
        
        
        n=len(nums)-1
        if(len(nums)==1):
            return 0
        if(nums[0]>nums[1]):
            return 0
        if(nums[n]>nums[n-1]):
            return n
        l=1
        h=len(nums)-2
        while(l<=h):
            mid=(l+h)//2
            if(nums[mid]>nums[mid-1] and nums[mid]>nums[mid+1]):
                return mid
            elif(nums[mid]>nums[mid-1]):
                l=mid+1
                
            elif( nums[mid]>nums[mid+1]  ):
                h=mid-1
            else:
                h=mid-1
