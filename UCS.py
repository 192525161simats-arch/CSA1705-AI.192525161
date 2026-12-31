
import heapq

def ucs(graph, start, goal):
    priority_queue = [(0, start, [start])]
    visited = set()

    while priority_queue:
        cost, node, path = heapq.heappop(priority_queue)

        if node == goal:
            print("Path:", " -> ".join(path))
            print("Total Cost:", cost)
            return

        if node not in visited:
            visited.add(node)

            for neighbour, weight in graph[node]:
                if neighbour not in visited:
                    heapq.heappush(
                        priority_queue,
                        (cost + weight, neighbour, path + [neighbour])
                    )

    print("Goal not found")

# Weighted Graph
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 4)],
    'E': [('G', 2)],
    'F': [('G', 1)],
    'G': []
}

start = 'A'
goal = 'G'

print("Uniform Cost Search:")
ucs(graph, start, goal)
