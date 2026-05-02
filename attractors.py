import itertools
import networkx as nx
import matplotlib.pyplot as plt


def kaprekar_step(n):
    s = f"{n:04d}"
    desc = int("".join(sorted(s, reverse=True)))
    asc = int("".join(sorted(s)))
    return desc - asc


def to_params(n):
    s = f"{n:04d}"
    digits = sorted([int(d) for d in s], reverse=True)
    D1, D2, D3, D4 = digits
    a = D1 - D4
    b = D2 - D3
    return (a, b)


G = nx.DiGraph()
param_map = {}


for n in range(1000, 10000):
    if len(set(str(n))) == 1:  
        continue
    ab = to_params(n)
    nxt = kaprekar_step(n)
    ab_next = to_params(nxt)
    G.add_edge(ab, ab_next)


plt.figure(figsize=(10,10))

pos = nx.spring_layout(G, seed=42)  
nx.draw_networkx_edges(G, pos, arrows=True, alpha=0.5, width=0.7)
nx.draw_networkx_nodes(G, pos, node_size=200, node_color="#36A05D")


nx.draw_networkx_nodes(G, pos, nodelist=[(6,2)], node_size=600, 
                       node_color="red", node_shape="*")

plt.axis("off")
plt.show()
