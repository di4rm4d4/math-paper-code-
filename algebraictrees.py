import networkx as nx
import matplotlib.pyplot as plt


expressions = {
    "expr1": "(a + b) * c",
    "expr2": "d + (a + b)",
    "expr3": "(a + b) * (d + e)"
}


def parse_expr(expr, node_id=0):
    import re
    expr = expr.replace(" ", "")
    tree = {}
    if "(" in expr:
        
        inner = re.search(r'\(([^()]+)\)', expr)
        if inner:
            subtree_str = inner.group(1)
            subtree, node_id = parse_expr(subtree_str, node_id)
            tree[f"node{node_id}"] = subtree
            node_id += 1
            
            expr = expr.replace(f"({subtree_str})", f"node{node_id-1}")
            remaining_tree, node_id = parse_expr(expr, node_id)
            tree.update(remaining_tree)
    else:
        parts = re.split(r'(\+|\-|\*|/)', expr)
        for i, part in enumerate(parts):
            if part.strip():
                tree[f"node{node_id}"] = part
                node_id += 1
    return tree, node_id


G = nx.DiGraph()


node_labels = {}
node_counter = 0

def add_tree_to_graph(tree, parent=None):
    global node_counter
    for node, content in tree.items():
        node_labels[node] = content if isinstance(content, str) else ""
        G.add_node(node)
        if parent:
            G.add_edge(parent, node)
        if isinstance(content, dict):
            add_tree_to_graph(content, node)


for expr in expressions.values():
    tree, _ = parse_expr(expr)
    add_tree_to_graph(tree)


plt.figure(figsize=(12, 8))
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, labels=node_labels, node_size=1500, node_color='#36A05D', font_size=10)
plt.title("Interconnected Algebraic Trees")
plt.show()
