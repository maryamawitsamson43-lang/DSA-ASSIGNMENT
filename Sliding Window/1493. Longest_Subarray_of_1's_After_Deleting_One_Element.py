class Solution(object):
    def longestSubarray(self, nums):
        left = 0
        zeros = 0
        best = 0

        for right, value in enumerate(nums):
            if value == 0:
                zeros += 1

            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1

            # Window length minus one deleted element
            best = max(best, right - left)

        return best
