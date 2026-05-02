import networkx as nx
import matplotlib.pyplot as plt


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


plt.figure(figsize=(14, 12))
pos = nx.spring_layout(G, seed=42, k=0.9)


nx.draw_networkx_nodes(G, pos, node_size=600, node_color="skyblue", edgecolors="black")
nx.draw_networkx_labels(G, pos, font_size=8, font_weight="bold")


nx.draw_networkx_edges(G, pos, arrowstyle="->", arrowsize=10, edge_color="gray")


nx.draw_networkx_nodes(G, pos, nodelist=[(6, 2)], node_color="orange", node_size=900, edgecolors="black")

plt.title("Kaprekar Process in (a, b) Parameters → Convergence to (6, 2)", fontsize=14)
plt.axis("off")
plt.show()
