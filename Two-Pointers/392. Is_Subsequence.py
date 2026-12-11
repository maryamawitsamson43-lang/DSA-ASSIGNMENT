class Solution(object):
    def isSubsequence(self, s, t):
        
        j=0
        if(len(s)==0):
            return True
        for i in range(len(t)):
            if(j<len(s) and t[i]==s[j] ):
                j=j+1
        if(j==len(s)):
            return True
        else:
            return False
