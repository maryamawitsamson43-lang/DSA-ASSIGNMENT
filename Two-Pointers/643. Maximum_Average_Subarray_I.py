class Solution(object):
    def findMaxAverage(self, nums, k):
        s = sum(nums[:k])
        best = s
        for i in range(k, len(nums)):
            s += nums[i] - nums[i-k]
            best = max(best, s)
        return best / float(k)
