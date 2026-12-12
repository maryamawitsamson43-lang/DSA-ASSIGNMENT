class Solution(object):
    def uniqueOccurrences(self, arr):
        map_occ={}
        for i in range (len(arr)):
            map_occ[arr[i]]=map_occ.get(arr[i],0)+1
        occ = map_occ.values()
        return len(occ) == len(set(occ))
