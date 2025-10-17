import matplotlib.pyplot as plt
import networkx as nx

# pehla graph
graph = {
    '1': ['2', '3'],
    '2': ['4', '5'],
    '3': ['6', '7'],
    '4': [],
    '5': ['8', '9'],
    '6': ['10'],  # goal node
    '7': [],
    '8': [],
    '9': [],
    '10': []
}

visited = set()
order = []
goal = '10'

def dfs(node):
    if node not in visited:
        print("Now visiting:", node)
        visited.add(node)
        order.append(node)

        if node == goal:
            print("Goal", goal, "reached!")
            return True

        for neighbor in graph[node]:
            if dfs(neighbor):
                return True
    return False

# start dfs
dfs('1')

print("\nDFS Traversal Order:")
print(" → ".join(order))

# -------- Visualization --------
G = nx.DiGraph()
for n in graph:
    for nb in graph[n]:
        G.add_edge(n, nb)

pos = nx.spring_layout(G)
plt.figure(figsize=(8,6))
nx.draw(G, pos, with_labels=True, node_color='lightgray', node_size=800, arrows=True)

# red path edges
edges = [(order[i], order[i+1]) for i in range(len(order)-1)]
nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color='red', width=2)
nx.draw_networkx_nodes(G, pos, nodelist=order, node_color='orange', node_size=900)
nx.draw_networkx_nodes(G, pos, nodelist=[goal], node_color='green', node_size=1000)

plt.title("DFS Traversal (Goal Node = 10)")
plt.show()


# ====== Modified Graph (Working Version) ======
graph2 = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': ['H', 'I'],
    'E': ['J', 'K'],
    'F': [],
    'G': [],
    'H': [],
    'I': [],
    'J': [],
    'K': []
}

visited2 = set()
path2 = []
goal2 = 'K'

def dfs2(node):
    if node not in visited2:
        print("Visiting:", node)
        visited2.add(node)
        path2.append(node)

        if node == goal2:
            print("Goal", goal2, "found successfully!")
            return True

        for nb in graph2[node]:
            if dfs2(nb):
                return True
    return False

# run dfs on modified graph
dfs2('A')

print("\nModified Tree DFS Path:")
print(" → ".join(path2))

# -------- Visualization for modified --------
G2 = nx.DiGraph()
for n in graph2:
    for nb in graph2[n]:
        G2.add_edge(n, nb)

pos2 = nx.spring_layout(G2)
plt.figure(figsize=(8,6))
nx.draw(G2, pos2, with_labels=True, node_color='lightblue', node_size=800, arrows=True)

edges2 = [(path2[i], path2[i+1]) for i in range(len(path2)-1)]
nx.draw_networkx_edges(G2, pos2, edgelist=edges2, edge_color='purple', width=2)
nx.draw_networkx_nodes(G2, pos2, nodelist=path2, node_color='orange', node_size=900)
nx.draw_networkx_nodes(G2, pos2, nodelist=[goal2], node_color='green', node_size=1000)

plt.title("Modified DFS Traversal (Goal Node = K)")
plt.show()
