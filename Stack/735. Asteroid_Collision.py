class Solution(object):
    def asteroidCollision(self, asteroids):
        stack=[]
        for i in range(len( asteroids )):
            while(stack and asteroids[i]<0 and stack[-1]>0):
                if(abs(asteroids[i])>stack[-1]):
                    stack.pop()
                    continue
                elif(abs(asteroids[i])<stack[-1]):
                    break
                else:
                    stack.pop()
                    break
            else:
                stack.append(asteroids[i])
        return stack
