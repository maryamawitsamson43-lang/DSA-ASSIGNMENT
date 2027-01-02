class Solution(object):
    def canVisitAllRooms(self, rooms):
        seen=set()
        seen.add(0)
        def dfs(index):
            for i in rooms[index]:
                if(i in seen):
                    continue
                seen.add(i)
                dfs(i)
        dfs(0)
        return len(seen)==len(rooms)
