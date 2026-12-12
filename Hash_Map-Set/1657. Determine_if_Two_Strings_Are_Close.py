class Solution(object):
    def closeStrings(self, word1, word2):
        if(len(word1)!=len(word2)):
            return False
        len1={}
        len2={}
        for i in range(len(word1)):
            len1[word1[i]]=len1.get(word1[i],0)+1
            len2[word2[i]]=len2.get(word2[i],0)+1
        if set(len1.keys()) != set(len2.keys()):
            return False
        
        
        fof1 = {}
        fof2 = {}
        
        for f in len1.values():
            fof1[f] = fof1.get(f, 0) + 1
        
        for f in len2.values():
            fof2[f] = fof2.get(f, 0) + 1
        
        
        return fof1 == fof2
