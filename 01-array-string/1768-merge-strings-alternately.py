class Solution(object):
    def mergeAlternately(self, word1, word2):
        len_word1=len(word1)
        len_word2=len(word2)
        out=""
        
        for i in range(max(len_word1,len_word2)):
            if(i<len_word1):
                out=out+word1[i]
            if(i<len_word2):
                out=out+word2[i]
        return out


       



        
