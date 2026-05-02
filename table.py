import matplotlib.pyplot as plt
import math


all_params = [
    (1,0),(1,1),
    (2,0),(2,1),(2,2),
    (3,0),(3,1),(3,2),(3,3),
    (4,0),(4,1),(4,2),(4,3),(4,4),
    (5,0),(5,1),(5,2),(5,3),(5,4),(5,5),
    (6,0),(6,1),(6,2),(6,3),(6,4),(6,5),(6,6),
    (7,0),(7,1),(7,2),(7,3),(7,4),(7,5),(7,6),(7,7),
    (8,0),(8,1),(8,2),(8,3),(8,4),(8,5),(8,6),(8,7),(8,8),
    (9,0),(9,1),(9,2),(9,3),(9,4),(9,5),(9,6),(9,7),(9,8),(9,9)
]


cols = 5  
rows = math.ceil(len(all_params)/cols)
table_data = []

for r in range(rows):
    row_data = []
    for c in range(cols):
        idx = r*cols + c
        if idx < len(all_params):
            row_data.append(all_params[idx])
        else:
            row_data.append("")  
    table_data.append(row_data)


cell_colors = []
for r in range(rows):
    row_colors = []
    for c in range(cols):
        cell = table_data[r][c]
        if cell == (6,2):
            row_colors.append("#7D584A")  
        elif cell != "":
            row_colors.append("#36A05D")  
        else:
            row_colors.append("white")   
    cell_colors.append(row_colors)


fig, ax = plt.subplots(figsize=(6, 12))  
ax.axis("off")

tbl = ax.table(
    cellText=table_data,
    cellColours=cell_colors,
    cellLoc="center",
    loc="center"
)


tbl.auto_set_font_size(False)
tbl.set_fontsize(12)
tbl.scale(1.2, 2)  

plt.title("Kaprekar (a,b) Parameters Table", fontsize=16)
plt.show()

