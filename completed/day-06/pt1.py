from collections import defaultdict, deque
from pprint import pprint
import networkx as nx
import matplotlib.pyplot as plt

with open("input.txt") as f:
    content = [x.strip() for x in f.readlines()]
    # content = [int(x) for x in f.readlines()]

graph = defaultdict(list)
for y, v1 in enumerate(content):
    id, rest = v1.split('-')
    graph[id] = rest.split(',')

# pprint(graph)

all_connections = defaultdict(set)

for node, rest in graph.items():
    for n2 in rest:
        all_connections[node].add(n2)
        all_connections.setdefault(n2, set()).add(node)

#pprint(all_connections)

G = nx.DiGraph()
edges = []
for node in all_connections:
    for n in all_connections[node]:
        edges.append((node, n))

G.add_edges_from(edges)

#nx.draw(G, with_labels=True, arrows=True, node_color="lightblue", node_size=1500, arrowsize=20)
#plt.show()

print(nx.center(G))