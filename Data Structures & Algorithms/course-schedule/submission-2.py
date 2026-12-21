class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        for a,b in prerequisites:
            graph[b].append(a)
        
        visited = [0]*(numCourses)
        def dfs(node):
            if visited[node] == 1:
                return False
            if visited[node] == 2:
                return True

            visited[node]=1
            for neigh in graph[node]:
                if not dfs(neigh):
                    return False
            
            visited[node]=2
            return True
        
        return all(dfs(node) for node in range(numCourses))