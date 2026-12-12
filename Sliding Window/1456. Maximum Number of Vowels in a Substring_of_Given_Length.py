class Solution(object):
    def maxVowels(self, s, k):
        left=0
        right=0
        count=0
        max_count=0
        vow= set(["a", "e", "i", "o", "u"])
        while right<len(s):
            if(s[right] in vow):
                count=count+1
            if(right-left+1==k):
                max_count=max(count,max_count)
                if(s[left] in vow):
                    count=count-1
                left=left+1
            right=right+1
        return max_count
