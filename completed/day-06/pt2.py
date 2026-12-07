import math
from collections import defaultdict, deque
from itertools import product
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

G = nx.Graph()
edges = []
for node in graph:
    for n in graph[node]:
        edges.append((node, n))

G.add_edges_from(edges)

#nx.draw(G, with_labels=True, arrows=True, node_color="lightblue", node_size=1500, arrowsize=20)
#plt.show()

#print(nx.center(G))

corners = []
for n,d in G.degree:
    if d == 2:
        corners.append(n)

corner_distances = {}
for c in corners:
    corner_distances[c] = nx.single_source_shortest_path_length(G, c)

#pprint(corner_distances)

known = {
    '1': (47, 30),
    '2': (29, 59),
    '3': (56, 35),
}

N = math.isqrt(len(G))
for a, b in product(corners, repeat=2):
    #print(a, b)
    if not a in corner_distances or not b in corner_distances[a] or corner_distances[a][b] > N - 1:
        continue

    pos = {}
    for v in G:
        pos[v] = ((corner_distances[a][v] + corner_distances[b][v] - N + 1) // 2,
                  (corner_distances[a][v] - corner_distances[b][v] + N - 1) // 2)

    offset = (known['1'][0] - pos['1'][0], known['1'][1] - pos['1'][1])

    if all( (pos[v][0] + offset[0], pos[v][1] + offset[1]) == z for v, z in known.items()):
        break

print(pos['2026'][0] + offset[0])
print(pos['2026'][1] + offset[1])

pos = nx.nx_agraph.graphviz_layout(G)
nx.draw_networkx(
    G,
    pos,
    font_size=8,
    node_color=["green" if node in ['1', '2', '3', '2026'] else "grey" for node in G],
)
plt.show()
