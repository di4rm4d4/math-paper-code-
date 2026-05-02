import matplotlib.pyplot as plt


params = set()

for D1 in range(9, -1, -1):
    for D2 in range(D1, -1, -1):
        for D3 in range(D2, -1, -1):
            for D4 in range(D3, -1, -1):
                a = D1 - D4
                b = D2 - D3
                if a == 0 and b == 0:  
                    continue
                params.add((a, b))

params = sorted(params)



plt.figure(figsize=(8,8))


for a, b in params:
    plt.scatter(a, b, color="#36A05D", s=200, edgecolor="black", zorder=2)


plt.scatter(6, 2, color="red", s=300, marker="*", zorder=5)


for a, b in params:
    plt.text(a, b, f"({a},{b})", color="white",
             ha='center', va='center', fontsize=9, fontweight='bold', zorder=3)

plt.axis('equal')
plt.axis('off')
plt.show()
