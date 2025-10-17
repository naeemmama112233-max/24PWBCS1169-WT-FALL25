# BFS Algorithm (Modified Version)
# Student: Apna Naam Yahan Likho

import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# BFS function -> finds shortest path from start to goal
def bfs_search(graph, start, goal):
    visited = set()             # yahan store hoga konsa node visit ho chuka hai
    queue = deque([[start]])    # queue me path list rakhi ja rahi hai

    while queue:                # jab tak queue empty na ho
        path = queue.popleft()  # first path nikala
        current = path[-1]      # us path ka last node liya

        # check if goal mil gaya
        if current == goal:
            return path

        # agar current node pehle visit nahi hua
        if current not in visited:
            for nbr in graph[current]:       # uske neighbours traverse karo
                new_path = list(path)        # purane path ki copy banayi
                new_path.append(nbr)         # neighbour add kiya
                queue.append(new_path)       # updated path ko queue me daal diya
            visited.add(current)             # current ko visited mark kar diya

    return None   # agar goal na mile to None return karo


# Graph define kiya (Adjacency list) → Nodes 1 se 12
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [8],
    5: [9],
    6: [10],
    7: [11, 12],   # goal = 12
    8: [],
    9: [],
    10: [],
    11: [],
    12: []
}

# BFS run karna
start_node = 1
goal_node = 12
path = bfs_search(graph, start_node, goal_node)

print(f"Shortest path from {start_node} to {goal_node}: {path}")

# --- Visualization Part ---
G = nx.Graph(graph)
pos = nx.spring_layout(G, seed=15)   # layout fix kiya taake har run me same aaye

# base graph draw
nx.draw(G, pos, with_labels=True, node_color="#a3c9f7",
        node_size=750, font_size=11, font_weight="bold")

# agar path mila to highlight karo
if path:
    edges_in_path = [(path[i], path[i+1]) for i in range(len(path)-1)]
    nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="#ffcc66", node_size=850)
    nx.draw_networkx_edges(G, pos, edgelist=edges_in_path, edge_color="red", width=3)

plt.title("Breadth-First Search (BFS) → Path from 1 to 12")
plt.show()
