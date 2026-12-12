class Solution(object):
    def largestAltitude(self, gain):
       max_gain=0
       s=0
       for i ,value in enumerate(gain):
        s=s+value
        max_gain=max(s,max_gain)
       return max_gain 
