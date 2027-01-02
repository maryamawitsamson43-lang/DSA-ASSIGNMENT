class Solution(object):
    def minReorder(self, n, connections):
        neighbors = [[] for i in range(n)]
        connection = set()
        for u, v in connections:
            neighbors[u].append(v)
            neighbors[v].append(u)
            connection.add((u, v))

        vis = {0}
        def dfs(city):
            rev = 0
            for neighbor in neighbors[city]:
                if neighbor not in vis:
                    vis.add(neighbor)

                    if (neighbor, city) not in connection:
                        rev += 1

                    rev += dfs(neighbor)

            return rev

        return dfs(0)
