import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns



k_map_raw = {
    (1, 0): (9, 0), (9, 0): (7, 0), (7, 0): (6, 3), (6, 3): (4, 2), (4, 2): (6, 2),
    (1, 1): (9, 7), (9, 7): (8, 4), (8, 4): (6, 2),
    (2, 0): (8, 1), (8, 1): (8, 6), (8, 6): (6, 2),
    (2, 1): (8, 6),
    (2, 2): (7, 5), (7, 5): (4, 0), (4, 0): (6, 3),
    (3, 0): (7, 2), (7, 2): (6, 4), (6, 4): (3, 1), (3, 1): (8, 4),
    (3, 1): (8, 4),
    (3, 2): (6, 4),
    (3, 3): (5, 3), (5, 3): (4, 0),
    (4, 1): (8, 2), (8, 2): (7, 5),
    (4, 3): (4, 2),
    (4, 4): (3, 1),
    (5, 0): (5, 4), (5, 4): (2, 0),
    (5, 1): (8, 0), (8, 0): (7, 2),
    (5, 2): (6, 0), (6, 0): (5, 4),
    (5, 3): (4, 0),
    (5, 5): (1, 1),
    (6, 1): (8, 2),
    (6, 5): (2, 0),
    (6, 6): (3, 1),
    (7, 1): (8, 4),
    (7, 3): (5, 3),
    (7, 4): (4, 2),
    (7, 6): (4, 2),
    (7, 7): (5, 3),
    (8, 3): (6, 4),
    (8, 5): (6, 0),
    (8, 7): (6, 4),
    (8, 8): (7, 5),
    (9, 1): (9, 7),
    (9, 2): (8, 6),
    (9, 3): (8, 4),
    (9, 4): (8, 2),
    (9, 5): (8, 0),
    (9, 6): (8, 2),
    (9, 8): (8, 6),
    (9, 9): (9, 7)
}



unique_outputs = sorted(list(set(k_map_raw.values())))
output_to_index = {output: i for i, output in enumerate(unique_outputs)}


A_MAX, B_MAX = 9, 9
A_MIN, B_MIN = 1, 0


data_matrix = np.full((A_MAX - A_MIN + 1, B_MAX - B_MIN + 1), np.nan)
label_matrix = np.full((A_MAX - A_MIN + 1, B_MAX - B_MIN + 1), '', dtype=object)


for (a, b), output in k_map_raw.items():
    if A_MIN <= a <= A_MAX and B_MIN <= b <= B_MAX:
        
        a_index = a - A_MIN
      
        b_index = b - B_MIN

        
        data_matrix[a_index, b_index] = output_to_index[output]
        
        label_matrix[a_index, b_index] = str(output)


df_heatmap = pd.DataFrame(
    data_matrix,
    index=list(range(A_MIN, A_MAX + 1)), 
    columns=list(range(B_MIN, B_MAX + 1)) 
)


plt.figure(figsize=(12, 9))


annotations = np.array(label_matrix)


ax = sns.heatmap(
    df_heatmap,
    annot=annotations,
    fmt='s', 
    cmap="Spectral", 
    cbar=True,
    linewidths=0.5,
    linecolor='gray',
    square=True,
    cbar_kws={'label': 'Output State Index (Color Key)'}
)


ax.set_title('K(a, b) Output States: Demonstration of Horizontal Symmetry $K(a, b) = K(a, 10-b)$', fontsize=16, pad=20)
ax.set_xlabel('b (Second Component)', fontsize=14)
ax.set_ylabel('a (First Component)', fontsize=14)


plt.axvline(x=5, color='black', linestyle='--', linewidth=2, label='Axis of Symmetry (b=5)')


cbar = ax.collections[0].colorbar
cbar.set_ticks(np.arange(len(unique_outputs)) + 0.5)
cbar.set_ticklabels([str(output) for output in unique_outputs])

plt.tight_layout()
plt.show()

print("\n--- Summary of Horizontal Symmetry: K(a, b) = K(a, 10-b) ---")
print("Observe the symmetry across the dashed line (b=5).")
print("For a fixed 'a', the colors and labels for b=1 match b=9, b=2 match b=8, etc.")