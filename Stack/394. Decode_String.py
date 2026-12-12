class Solution(object):
    def decodeString(self, s):
        stack = []
        
        for i in range(len(s)):
            k=""
            if(s[i]!="]"):
                stack.append(s[i])
            else:
                while(stack and stack[-1]!="["):
                    k=stack.pop()+k
                stack.pop()
                n=""
                while stack and stack[-1].isdigit():
                    n=stack.pop()+n
                stack.append(int(n)*k)
        return "".join(stack)
