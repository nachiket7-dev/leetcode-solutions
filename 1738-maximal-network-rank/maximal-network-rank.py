class Solution:
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:
        adj = [set() for i in range(n)]
        maxi = float('-inf')
        deg = {}
        for u,v in roads:
            adj[u].add(v)
            adj[v].add(u)
            if u in deg:
                deg[u] += 1
            else:
                deg[u] = 1
            if v in deg:
                deg[v] += 1
            else:
                deg[v] = 1
        for i in range(n):
            if i not in deg:
                deg[i]=0
        for i in range(n):
            for j in range(i + 1,n):
                if j in adj[i]:
                    rank = deg[i] + deg[j] - 1
                else:
                    rank = deg[i] + deg[j]
                maxi = max(rank,maxi)
        return maxi