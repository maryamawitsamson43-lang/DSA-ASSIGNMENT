class Solution(object):
    def predictPartyVictory(self, senate):
       r=deque()
       d=deque()
       for i in range(len(senate)):
        if(senate[i]=="R"):
            r.append(i)
        else:
            d.append(i)
       rl=len(r)
       dl=len(d)
       counter=len(senate)-1
       while r and  d:
        counter=counter+1
        df=d.popleft()
        rf=r.popleft()
        if rf<df:
            
            r.append(counter)
        else:
           
            d.append(counter)
       return "Radiant" if len(r)!=0 else "Dire"
 
