class Solution(object):
    def letterCombinations(self, digits):
        if not digits:
            return []
        phone = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz"
                    }
        ans=[]
        def helper(index,cur):
            if(index==len(digits)):
                ans.append("".join(cur))
                return
            value=phone[digits[index]]
            for i in range(len(value)):
                cur.append(value[i])
                helper(index+1,cur)
                cur.pop()
        helper(0,[])
        return ans
        
