import matplotlib.pyplot as plt
import networkx as nx

# graph define kiya
graph = {
    '1': ['2', '3'],
    '2': ['4', '5'],
    '3': ['6', '7'],
    '4': [],
    '5': ['8', '9'],
    '6': ['10'],   # goal node
    '7': [],
    '8': [],
    '9': [],
    '10': []
}

visited = set()
traversal = []
goal = '10'

def dfs(node):
    if node not in visited:
        print("Visiting:", node)
        visited.add(node)
        traversal.append(node)

        if node == goal:
            print("Goal", goal, "found!")
            return True
        
        # check neighbours
        for n in graph[node]:
            if dfs(n):
                return True
    return False

# start node
dfs('1')

print("\nFinal Traversal Order:")
print(" → ".join(traversal))


# ------- visualization --------
G = nx.DiGraph()
for node in graph:
    for nb in graph[node]:
        G.add_edge(node, nb)

pos = nx.spring_layout(G)
plt.figure(figsize=(8,6))
nx.draw(G, pos, with_labels=True, node_color='lightgray', node_size=800, arrows=True)

# red edges for dfs path
for i in range(len(traversal)-1):
    nx.draw_networkx_edges(G, pos, edgelist=[(traversal[i], traversal[i+1])],
                           edge_color='red', width=2)

# orange visited nodes
nx.draw_networkx_nodes(G, pos, nodelist=traversal, node_color='orange', node_size=900)
# green goal node
nx.draw_networkx_nodes(G, pos, nodelist=[goal], node_color='green', node_size=1000)

plt.title("DFS Traversal (Goal = 10)")
plt.show()


# ------- modified tree --------
graph2 = {
    '1': ['2', '3'],
    '2': ['4', '5'],
    '3': ['6', '7'],
    '4': ['8', '11'],
    '5': ['9', '12'],
    '6': ['10', '13'],
    '7': [],
    '8': [],
    '9': [],
    '10': [],
    '11': [],
    '12': [],
    '13': []
}

visited2 = set()
path2 = []
goal2 = '13'

def dfs2(node):
    if node not in visited2:
        print("Visiting:", node)
        visited2.add(node)
        path2.append(node)

        if node == goal2:
            print("Goal", goal2, "found!")
            return True

        for n in graph2[node]:
            if dfs2(n):
                return True
    return False

dfs2('1')

print("\nModified DFS Path:")
print(" → ".join(path2))


# ------- visualization for modified --------
G2 = nx.DiGraph()
for node in graph2:
    for nb in graph2[node]:
        G2.add_edge(node, nb)

pos2 = nx.spring_layout(G2)
plt.figure(figsize=(8,6))
nx.draw(G2, pos2, with_labels=True, node_color='lightblue', node_size=800, arrows=True)

# purple path
nx.draw_networkx_edges(G2, pos2, edgelist=[(path2[i], path2[i+1]) for i in range(len(path2)-1)],
                       edge_color='purple', width=2)

# goal green
nx.draw_networkx_nodes(G2, pos2, nodelist=[goal2], node_color='green', node_size=1000)
plt.title("Modified DFS Traversal (Goal = 13)")
plt.show()
