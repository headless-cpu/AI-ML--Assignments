#  Q20(a): A* Search from A to G :-

import heapq                      # heapq gives us a priority queue (always pops the smallest item)

# 1.  Graph as a dictionary:
#    node -> list of (neighbour, edge cost)
graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 3), ('E', 2)],
    'C': [('F', 3)],
    'D': [],
    'E': [('G', 4)],
    'F': [('H', 2)],
    'G': [],
    'H': [],
}

# Heuristic h(n): estimated cost from node n to the goal :-
h = {'A': 7, 'B': 5, 'C': 5, 'D': 6, 'E': 3, 'F': 2, 'G': 0, 'H': 0}


def a_star(graph, h, start, goal):
    # Open list (priority queue). Each entry is (f, g, node, path).
    # f = g + h decides the order, so that the node with the MINIMUM f is always popped first.
    open_list = [(h[start], 0, start, [start])]   # start node: g = 0, so f = h(start)

    # g_cost remembers the cheapest cost g(n) found so far to reach each node
    g_cost = {start: 0}

    while open_list:                               # keeps searching while the nodes remain
        f, g, node, path = heapq.heappop(open_list)   # 5. picks node with the minimum f(n)
        print(f"Expanding {node}: g={g}, h={h[node]}, f={f}")

        if node == goal:                           # 6. stop when the goal is selected
            return path, g                         # path found and its total cost

        for neighbour, cost in graph[node]:        # looks at every neighbour of this node
            new_g = g + cost                       # 2. g(n): cost from start via this node
            # Only keep this route if it is cheaper than any route found before
            if neighbour not in g_cost or new_g < g_cost[neighbour]:
                g_cost[neighbour] = new_g
                new_f = new_g + h[neighbour]       # 3,4. f(n) = g(n) + h(n)
                heapq.heappush(open_list, (new_f, new_g, neighbour, path + [neighbour]))

    return None, float('inf')                      # no path exists


# Run A* from A to G
path, total_cost = a_star(graph, h, 'A', 'G')

print("Final path from A to G:", " -> ".join(path))   # 7. final path
print("Total path cost:", total_cost)                  # 8. total costs


#The total cost of the path from A to G is 8, and the final path is A -> B -> E -> G.