import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.cm as cm


eq_classes = {
    (9,7): [(1, 1), (9, 1), (9, 9)],
    (8,1): [(2, 0), (9, 0)],
    (8,6): [(2, 1), (8, 1), (9, 2), (9, 8)],
    (7,5): [(2, 2), (8, 2), (8, 8)],
    (7,2): [(3, 0), (8, 0)],
    (8,4): [(3, 1), (7, 1), (9, 3), (9, 7)],
    (6,4): [(3, 2), (7, 2), (8, 3), (8, 7)],
    (5,3): [(3, 3), (7, 3), (7, 7)],
    (6,3): [(4, 0), (7, 0)],
    (8,2): [(4, 1), (9, 4), (9, 6), (6, 1)],
    (6,2): [(4, 2), (8, 4), (8, 6)],
    (4,2): [(4, 3), (6, 3), (7, 4), (7, 6)],
    (3,1): [(4, 4), (6, 4), (6, 6)],
    (5,4): [(5, 0), (6, 0)],
    (8,0): [(5, 1), (9, 5)],
    (6,0): [(5, 2), (8, 5)],
    (4,0): [(5, 3), (7, 5)],
    (2,0): [(5, 4), (6, 5)]
}


G = nx.Graph()
top_nodes = []
counter = 0

for merged_node, children in eq_classes.items():
    for child in children:
        
        unique_top = f"top{counter}"
        top_nodes.append(unique_top)
        G.add_edge(unique_top, merged_node)
        counter += 1

bottom_nodes = list(eq_classes.keys())


pos = {}
x_spacing_top = 3.5
x_spacing_bottom = len(top_nodes) / len(bottom_nodes) * 3.5

for i, node in enumerate(top_nodes):
    pos[node] = (i * x_spacing_top, 1.0)

for j, node in enumerate(bottom_nodes):
    pos[node] = (j * x_spacing_bottom, 0.0)


top_color = "#36A05D"
cmap = cm.get_cmap("tab20", len(bottom_nodes))
bottom_colors = {node: cmap(i) for i, node in enumerate(bottom_nodes)}

node_colors = [top_color if node in top_nodes else bottom_colors[node] for node in G.nodes()]


plt.figure(figsize=(38, 10))
nx.draw_networkx_edges(G, pos, width=0.8, alpha=0.3, edge_color="gray")
nx.draw_networkx_nodes(G, pos, node_size=300, node_color=node_colors)

plt.title("Condensation of 54 Parameter Pairs into 19 First-Layer Equivalence Classes", fontsize=18, pad=30)
plt.axis("off")
plt.tight_layout()
plt.show()


print("Top nodes:", len(top_nodes))    
print("Bottom nodes:", len(bottom_nodes))  


