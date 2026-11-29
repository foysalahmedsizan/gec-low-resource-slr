"""Year x method counts of the 44 included studies, period proportions,
Pearson chi-square with permutation p-value, Cramer's V, Fisher exact test
(all studies and without Bengali), and Fig. 3 (GEC_trends_counts.pdf). Counts follow the study codes in included_studies.csv
(N statistical/n-gram, D deep learning, T transformer, M hybrid and other)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency, fisher_exact

years = list(range(2016, 2026))
counts = {
    "Statistical / n-gram": [1, 1, 1, 2, 3, 3, 0, 1, 1, 0],
    "Deep learning":        [0, 0, 3, 1, 1, 2, 1, 2, 3, 0],
    "Transformer":          [0, 0, 0, 0, 0, 0, 0, 1, 4, 2],
    "Hybrid and other":     [0, 1, 2, 1, 2, 3, 0, 1, 0, 1],
}
rows = np.array(list(counts.values()))
assert rows.sum() == 44
periods = [(2016, 2019), (2020, 2022), (2023, 2025)]
idx = [(years.index(a), years.index(b) + 1) for a, b in periods]
tab = np.array([[r[a:b].sum() for a, b in idx] for r in rows])
chi, p_asym, dof, exp = chi2_contingency(tab, correction=False)
n = tab.sum()
V = np.sqrt(chi / (n * (min(tab.shape) - 1)))
rng = np.random.default_rng(2026)
meth = np.repeat(np.arange(4), tab.sum(1))
per = np.concatenate([np.repeat(np.arange(3), tab[i]) for i in range(4)])
B, hits = 100_000, 0
for _ in range(B):
    t = np.zeros((4, 3))
    np.add.at(t, (meth, rng.permutation(per)), 1)
    hits += chi2_contingency(t, correction=False)[0] >= chi - 1e-9
p_perm = (hits + 1) / (B + 1)
trans = rows[2]
pre, post = sum(trans[:7]), sum(trans[7:])
_, p_fisher = fisher_exact([[pre, rows[:, :7].sum() - pre], [post, rows[:, 7:].sum() - post]])
print(tab, "\nmax expected", exp.max().round(2))
print(f"chi2={chi:.2f} df={dof} p_perm={p_perm:.3f} V={V:.2f} fisher_p={p_fisher:.4f}")

# Same Fisher test without the Bengali studies (Section 4.1.6); Bengali counts per year from included_studies.csv
beng_all = np.array([0, 1, 2, 2, 1, 3, 0, 2, 2, 1])
beng_trans = np.array([0, 0, 0, 0, 0, 0, 0, 1, 2, 1])
nb_all, nb_trans = rows.sum(0) - beng_all, trans - beng_trans
nb_pre, nb_post = nb_trans[:7].sum(), nb_trans[7:].sum()
_, p_nb = fisher_exact([[nb_pre, nb_all[:7].sum() - nb_pre], [nb_post, nb_all[7:].sum() - nb_post]])
print(f"without Bengali: transformers {nb_pre} of {nb_all[:7].sum()} (2016-2022) vs "
      f"{nb_post} of {nb_all[7:].sum()} (2023-2025), fisher_p={p_nb:.3f}")

plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = ["Times New Roman", "DejaVu Serif"]
fig, ax = plt.subplots(figsize=(6.3, 3.4))
colors = ["#4C72B0", "#DD8452", "#55A868", "#8C8C8C"]
bottom = np.zeros(len(years))
for (name, c), col in zip(counts.items(), colors):
    c = np.array(c)
    bars = ax.bar(years, c, bottom=bottom, color=col, label=name, edgecolor="white", width=0.7)
    for x, v, b in zip(years, c, bottom):
        if v:
            ax.text(x, b + v / 2, str(v), ha="center", va="center", fontsize=9, color="white", fontweight="bold")
    bottom += c
for x, t in zip(years, bottom):
    ax.text(x, t + 0.15, f"n={int(t)}", ha="center", va="bottom", fontsize=9)
ax.set_xticks(years)
ax.tick_params(labelsize=9)
ax.set_xlabel("Publication year", fontsize=10)
ax.set_ylabel("Number of studies", fontsize=10)
ax.set_ylim(0, 9.5)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(fontsize=9, frameon=False, ncol=4, loc="lower center", bbox_to_anchor=(0.5, 1.0), handlelength=1.2, columnspacing=1.0)
fig.tight_layout()
fig.savefig("GEC_trends_counts.pdf")
fig.savefig("GEC_trends_counts.png", dpi=600)
