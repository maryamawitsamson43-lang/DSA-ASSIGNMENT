class Solution(object):
    def moveZeroes(self, nums):
        write=0
        read=0
        while read<len(nums):
            if(nums[read]!=0):
                nums[write]=nums[read]
                write=write+1
            read=read+1
        while write<len(nums):
                nums[write]=0
                write=write+1
        return nums
