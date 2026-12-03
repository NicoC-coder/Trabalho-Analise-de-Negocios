import numpy as np
import polars as pl
import matplotlib.pyplot as plt
from itertools import combinations
from pathlib import Path

PASTA = Path("dados")
SAIDA = Path("saidas")
pl.Config.set_tbl_rows(40)
base = pl.read_parquet(SAIDA / "base_pares_validos.parquet")
res = pl.scan_parquet(PASTA / "RESULTADOS_2025.parquet")

def salvar(fig, nome):
    fig.tight_layout(); fig.savefig(SAIDA / nome, dpi=150); plt.close(fig)

def milhar(v):
    return f"{v:,}".replace(",", ".")

# ===== FIGURA 1: funil de populações =====
f = res.select(pl.len().alias("total"),
               pl.col("NU_NOTA_AV1").is_not_null().sum().alias("corrigidas"),
               pl.col("NU_NOTA_AV3").is_not_null().sum().alias("av3"),
               pl.col("NU_NOTA_AV4").is_not_null().sum().alias("av4")).collect().row(0)
rot = ["Base completa", "Redação corrigida", "Pares válidos (AV1 e AV2)", "Com 3º corretor (AV3)", "Com AV4"]
val = [f[0], f[1], base.height, f[2], f[3]]
fig, ax = plt.subplots(figsize=(9, 4))
ax.barh(rot[::-1], val[::-1])
for i, v in enumerate(val[::-1]):
    ax.text(v, i, " " + milhar(v), va="center")
ax.set_xlim(0, max(val) * 1.2); ax.set_title("Funil de populações")
salvar(fig, "fig1_funil.png")

# ===== FIGURA 2: competências (kappa x divergência absoluta x variância) =====
h2 = pl.read_csv(SAIDA / "h2_kappa_competencias.csv")
nomes = [f"C{j}" for j in range(1, 6)]
dp, ge2 = [], []
for j in range(1, 6):
    x = base[f"NU_NOTA_COMP{j}_AV1"].to_numpy() / 40
    y = base[f"NU_NOTA_COMP{j}_AV2"].to_numpy() / 40
    dp.append(x.std()); ge2.append((np.abs(x - y) >= 2).mean() * 100)
fig, axs = plt.subplots(1, 3, figsize=(12, 3.8))
axs[0].bar(nomes, h2["kappa_pond"].to_numpy()); axs[0].set_title("Kappa ponderado")
axs[1].bar(nomes, ge2); axs[1].set_title("% com diferença ≥ 2 níveis")
axs[2].bar(nomes, dp); axs[2].set_title("Desvio-padrão da nota (níveis)")
salvar(fig, "fig2_competencias.png")

# ===== FIGURA 3: matrizes de concordância C1 x C5 =====
fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, j in zip(axs, (1, 5)):
    x = (base[f"NU_NOTA_COMP{j}_AV1"].to_numpy() / 40).round().astype(int)
    y = (base[f"NU_NOTA_COMP{j}_AV2"].to_numpy() / 40).round().astype(int)
    conf = np.bincount(x * 6 + y, minlength=36).reshape(6, 6) / len(x) * 100
    ax.imshow(conf, origin="lower")
    for a_ in range(6):
        for b_ in range(6):
            ax.text(b_, a_, f"{conf[a_, b_]:.1f}", ha="center", va="center", fontsize=7,
                    color="black" if conf[a_, b_] > conf.max() / 2 else "white")
    ax.set_xlabel("AV2 (nível)"); ax.set_ylabel("AV1 (nível)")
    ax.set_title(f"Competência {j} (% do total)")
salvar(fig, "fig3_matrizes_C1_C5.png")

# ===== FIGURA 4: regra de discrepância por faixa de nota =====
h3 = pl.read_csv(SAIDA / "h3_faixas.csv").sort("faixa")
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(["0–199", "200–399", "400–599", "600–799", "800–1000"], h3["pct_regra"].to_numpy())
ax.axhline(base["regra_discrep"].mean() * 100, ls="--", color="red", label="média geral")
ax.set_ylabel("% que aciona a regra"); ax.set_xlabel("Média AV1/AV2"); ax.legend()
salvar(fig, "fig4_regra_por_faixa.png")

# ===== FIGURA 5: UFs com IC de Wilson =====
uf = pl.read_csv(SAIDA / "h6_uf.csv").sort("pct")
p = uf["pct"].to_numpy(); lo = uf["ic_inf"].to_numpy(); hi = uf["ic_sup"].to_numpy()
fig, ax = plt.subplots(figsize=(7, 7))
yy = np.arange(len(p))
ax.errorbar(p, yy, xerr=[p - lo, hi - p], fmt="o", capsize=2)
ax.set_yticks(yy); ax.set_yticklabels(uf["SG_UF_PROVA"].to_list())
ax.axvline(base["regra_discrep"].mean() * 100, ls="--", color="red")
ax.set_xlabel("% de pares que acionam a regra (IC 95%)")
salvar(fig, "fig5_uf.png")

# ===== DIAGNÓSTICO 1: os 152 casos =====
cand = base.filter((pl.col("dif_total").abs() > 100) & (pl.col("dif_comp_max") <= 80))
print("\nregra só pelo total, por sentido da diferença e presença de AV3:")
print(cand.group_by([(pl.col("dif_total") < 0).alias("av1_menor_que_av2"), "tem_av3"])
          .len().sort(["av1_menor_que_av2", "tem_av3"]))

# ===== base com as 3 correções válidas =====
cols = (["NU_SEQUENCIAL", "NU_NOTA_REDACAO", "TP_STATUS_REDACAO_AV4"]
        + [f"NU_NOTA_AV{k}" for k in (1, 2, 3, 4)]
        + [f"TP_STATUS_REDACAO_AV{k}" for k in (1, 2, 3)]
        + [f"NU_NOTA_COMP{i}_AV{k}" for k in (1, 2, 3) for i in range(1, 6)])
r3 = res.select(cols).filter(pl.col("NU_NOTA_AV3").is_not_null()).collect()
v = r3.filter((pl.col("TP_STATUS_REDACAO_AV1") == 1) & (pl.col("TP_STATUS_REDACAO_AV2") == 1)
              & (pl.col("TP_STATUS_REDACAO_AV3") == 1))

def regra(x, y):
    return ((pl.col(f"NU_NOTA_AV{x}") - pl.col(f"NU_NOTA_AV{y}")).abs() > 100) | (
        pl.max_horizontal(*[(pl.col(f"NU_NOTA_COMP{i}_AV{x}") - pl.col(f"NU_NOTA_COMP{i}_AV{y}")).abs()
                            for i in range(1, 6)]) > 80)

# ===== DIAGNÓSTICO 2: o que aciona o AV4 =====
t = v.with_columns(regra(3, 1).alias("diverge_av1"), regra(3, 2).alias("diverge_av2"),
                   pl.col("NU_NOTA_AV4").is_not_null().alias("tem_av4"))
print("\nAV4 x divergência do AV3 com AV1 / AV2:")
print(t.group_by(["diverge_av1", "diverge_av2", "tem_av4"]).len()
       .sort(["diverge_av1", "diverge_av2", "tem_av4"]))

# ===== DIAGNÓSTICO 3: falhas da regra de nota final com AV3 (sem AV4) =====
v7 = v.filter(pl.col("NU_NOTA_AV4").is_null())
a, b, c, fin = (v7[x].to_numpy() for x in ["NU_NOTA_AV1", "NU_NOTA_AV2", "NU_NOTA_AV3", "NU_NOTA_REDACAO"])
est = (c + np.where(np.abs(c - a) <= np.abs(c - b), a, b)) / 2
falha = np.abs(est - fin) >= 0.5
emp = np.abs(c - a) == np.abs(c - b)
print(f"\nfalhas: {falha.sum()} de {len(fin)} ({falha.mean() * 100:.2f}%)")
print("  empates (AV3 equidistante):", emp.sum(), "| falhas nesses empates:", (falha & emp).sum())
print("  empates com AV1 == AV2:", (emp & (a == b)).sum())
print("  erro médio (estimado - final) nas falhas:", round(float((est - fin)[falha].mean()), 1))

# ===== DIAGNÓSTICO 4: nota final quando há AV4 =====
v4 = v.filter(pl.col("NU_NOTA_AV4").is_not_null() & (pl.col("TP_STATUS_REDACAO_AV4") == 1))
A = np.vstack([v4[f"NU_NOTA_AV{k}"].to_numpy() for k in (1, 2, 3, 4)])
f4 = v4["NU_NOTA_REDACAO"].to_numpy(); n4 = A.shape[1]; ar = np.arange(n4)
pares = list(combinations(range(4), 2))
dist = np.vstack([np.abs(A[i] - A[j]) for i, j in pares])
medias = np.vstack([(A[i] + A[j]) / 2 for i, j in pares])
cand4 = {
    "apenas AV4": A[3],
    "média AV3 e AV4": (A[2] + A[3]) / 2,
    "média das 2 notas mais próximas (de 4)": medias[dist.argmin(axis=0), ar],
    "média AV4 e a mais próxima das outras 3": (A[3] + A[:3][np.abs(A[:3] - A[3]).argmin(axis=0), ar]) / 2,
    "média das 4": A.mean(axis=0),
}
print(f"\nnota final com AV4 (n = {n4})")
for nome, x in cand4.items():
    print(f"  {nome}: {(np.abs(x - f4) < 0.5).mean() * 100:.2f}%")