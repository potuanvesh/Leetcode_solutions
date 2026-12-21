class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        n = len(rooms)
        visited = [False] * n

        self.dfs(visited, rooms, 0)

        for i in range(n):
            if not visited[i]:
                return False

        return True

    def dfs(self, visited, rooms, node):
        if visited[node]:
            return

        visited[node] = True

        for neighbour in rooms[node]:
            if not visited[neighbour]:
                self.dfs(visited, rooms, neighbour)