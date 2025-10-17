# BFS Algorithm ka code
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# BFS function banaya
def bfs(graph, start, goal):
    visited = set()              # yaha visited nodes save honge
    queue = deque([[start]])     # queue me path rakhenge

    while queue:                 # jab tak queue khali na ho
        path = queue.popleft()   # ek path nikala
        node = path[-1]          # last node liya

        if node == goal:         # agar goal mil gaya
            return path          # path return kar do

        if node not in visited:  # agar node pehle visit nahi hua
            for neighbor in graph[node]:     # uske neighbours dekho
                new_path = list(path)        # purane path ki copy
                new_path.append(neighbor)    # neighbour add kiya
                queue.append(new_path)       # queue me dalo
            visited.add(node)                # node ko visited mark karo

    return None   # agar goal na mila


# Graph banaya (Adjacency list) → 1 se 12 tak nodes
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [8],
    5: [9],
    6: [10],
    7: [11, 12],   # Goal = 12
    8: [],
    9: [],
    10: [],
    11: [],
    12: []
}

# BFS run kiya
start_node = 1
goal_node = 12
path = bfs(graph, start_node, goal_node)

print("Shortest Path from", start_node, "to", goal_node, ":", path)

# Graph draw karna
G = nx.Graph(graph)
pos = nx.spring_layout(G, seed=42)  # fixed layout for clean graph

nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=800, font_size=12, font_weight="bold")

if path:   # agar path mila to usko highlight karo
    edges_in_path = [(path[i], path[i+1]) for i in range(len(path)-1)]
    nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="orange", node_size=900)
    nx.draw_networkx_edges(G, pos, edgelist=edges_in_path, edge_color="red", width=3)

plt.title("BFS Traversal and Shortest Path (1 → 12)")
plt.show()
