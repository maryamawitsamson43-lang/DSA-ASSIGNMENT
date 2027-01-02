class Solution(object):
    def findKthLargest(self, nums, k):
        k=len(nums)-k
        def quickSelect(l,h):
            
            less=l
            equal=l
            greater=h
            pivot = nums[random.randint(l, h)]
            # pivot=nums[h]
            while greater>=equal:
                while greater>=equal and nums[equal]<pivot:
                    nums[equal],nums[less]=nums[less],nums[equal]
                    less+=1
                    equal+=1
                while greater>=equal and nums[equal]>pivot:
                    nums[equal],nums[greater]=nums[greater],nums[equal]
                    greater-=1
                while greater>=equal and nums[equal]==pivot:
                    equal+=1
            if(k>greater):
                return quickSelect(greater+1,h)
            elif(k<less):
                return quickSelect(l,less-1)
            else:
                return nums[k]
        return quickSelect(0,len(nums)-1)
