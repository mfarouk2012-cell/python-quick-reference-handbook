import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(4, 1.45))
days = ["Mon", "Tue", "Wed"]
ax.barh(days, [2, 4, 6], color="#245B9C")
ax.set_xlabel("Orders")
fig.tight_layout()
with open("orders.png", "xb") as out:
    fig.savefig(out, format="png", dpi=450)
plt.close(fig)
