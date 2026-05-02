import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


def number_to_params(n):
    digits = [int(d) for d in f"{n:04d}"]
    digits.sort(reverse=True)
    D1, D2, D3, D4 = digits
    return (D1 - D4, D2 - D3)

def kaprekar_step(n):
    digits = sorted([int(d) for d in f"{n:04d}"], reverse=True)
    desc = int("".join(map(str, digits)))
    asc = int("".join(map(str, digits[::-1])))
    return desc - asc


def build_param_graph():
    transitions = {}
    for n in range(1000, 10000):
        if len(set(str(n))) == 1:
            continue
        ab = number_to_params(n)
        next_n = kaprekar_step(n)
        ab_next = number_to_params(next_n)
        transitions.setdefault(ab, set()).add(ab_next)
    return transitions

transitions = build_param_graph()
G = nx.DiGraph()
for ab, next_states in transitions.items():
    for ab_next in next_states:
        G.add_edge(ab, ab_next)


def compute_distances(G, target):
    distances = {node: float('inf') for node in G.nodes()}
    distances[target] = 0
    queue = deque([target])
    while queue:
        node = queue.popleft()
        for pred in G.predecessors(node):
            if distances[pred] > distances[node] + 1:
                distances[pred] = distances[node] + 1
                queue.append(pred)
    return distances

distances = compute_distances(G, (6, 2))

layers = {}
for node, dist in distances.items():
    layers.setdefault(dist, []).append(node)

pos = {}
for dist, nodes_in_layer in layers.items():
    n = len(nodes_in_layer)
    for i, node in enumerate(sorted(nodes_in_layer)):
        x = i - n/2
        y = dist  
        pos[node] = (x, y)


plt.figure(figsize=(16, 12))


node_colors = ["#36A05D" if node != (6,2) else "#7D584A" for node in G.nodes()]
nx.draw_networkx_nodes(G, pos, node_size=700, node_color=node_colors, edgecolors="black")


nx.draw_networkx_edges(
    G, pos,
    arrowstyle='-|>',
    arrowsize=20,
    width=1.5,
    edge_color='gray',
    alpha=0.8,
    connectionstyle='arc3,rad=0.2'  
)


nx.draw_networkx_labels(G, pos, font_size=8, font_weight="bold")

plt.title("Kaprekar Process (a,b) → Convergence to (6,2) (Upside-down Funnel)", fontsize=16)
plt.axis("off")
plt.show()

