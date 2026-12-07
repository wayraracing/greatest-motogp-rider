"""Multi-criteria index of the greatest premier-class rider (Agostini, Rossi, Marquez).
Reproduces every figure in the paper. Usage: python code/goat_index.py
Data closed on 2026-12-03 (see the paper's references)."""
import numpy as np

P = ["Agostini", "Rossi", "Marquez"]

# C1: race-by-race duels vs regular teammate (Table A1). Year: (teammate, won, lost)
duels_marquez = {2013: ("Pedrosa", 10, 7), 2014: ("Pedrosa", 15, 2), 2015: ("Pedrosa", 9, 6),
    2016: ("Pedrosa", 13, 2), 2017: ("Pedrosa", 13, 4), 2018: ("Pedrosa", 13, 3), 2019: ("Lorenzo", 10, 4),
    # 2020 excluded: Marquez started a single race
    2021: ("P. Espargaro", 10, 3), 2022: ("P. Espargaro", 9, 2), 2023: ("Mir", 8, 2),
    2024: ("A. Marquez", 15, 4), 2025: ("Bagnaia", 14, 3), 2026: ("Bagnaia", 13, 2)}
duels_rossi = {2002: ("Ukawa", 13, 2), 2003: ("Hayden", 16, 0), 2004: ("Checa", 13, 2),
    2005: ("Edwards", 15, 2), 2006: ("Edwards", 12, 5), 2007: ("Edwards", 14, 4), 2008: ("Lorenzo", 14, 3),
    2009: ("Lorenzo", 12, 5), 2010: ("Lorenzo", 3, 11), 2011: ("Hayden", 10, 6), 2012: ("Hayden", 10, 6),
    2013: ("Lorenzo", 2, 15), 2014: ("Lorenzo", 10, 8), 2015: ("Lorenzo", 8, 10), 2016: ("Lorenzo", 9, 8),
    2017: ("Vinales", 6, 11), 2018: ("Vinales", 11, 7), 2019: ("Vinales", 7, 11), 2020: ("Vinales", 4, 8),
    2021: ("Morbidelli", 4, 4)}
# Agostini: season finished ahead (1) or behind (0) his regular 500cc teammate in the standings
seasons_agostini = {1965: ("Hailwood", 0), 1970: ("Bergamonti", 1), 1971: ("Pagani", 1),
    1972: ("Pagani", 1), 1973: ("Read", 0), 1974: ("Lansivuori", 0), 1975: ("Kanaya", 1)}

def ratio(d): return sum(v[1] for v in d.values()) / sum(v[1] + v[2] for v in d.values())
h2h = {"Agostini": np.mean([v[1] for v in seasons_agostini.values()]),
       "Rossi": ratio(duels_rossi), "Marquez": ratio(duels_marquez)}
# C2: premier-class wins / starts
wins = {"Agostini": 68, "Rossi": 89, "Marquez": 80}
starts = {"Agostini": 130, "Rossi": 372, "Marquez": 226}
# C3: distinct race winners in each premier-class title year (Table A2)
winners_by_year = {"Agostini": {1966: 4, 1967: 2, 1968: 1, 1969: 3, 1970: 2, 1971: 4, 1972: 3, 1975: 5},
             "Rossi": {2001: 4, 2002: 4, 2003: 4, 2004: 4, 2005: 5, 2008: 4, 2009: 5},
             "Marquez": {2013: 4, 2014: 4, 2016: 9, 2017: 5, 2018: 5, 2019: 5, 2025: 7, 2026: 8}}
winners = {p: list(winners_by_year[p].values()) for p in P}
# C4 and C5
titles = {"Agostini": 15, "Rossi": 9, "Marquez": 10}
gp_wins = {"Agostini": 122, "Rossi": 115, "Marquez": 106}
seasons = {"Agostini": 13, "Rossi": 22, "Marquez": 13}
span = {"Agostini": 9, "Rossi": 8, "Marquez": 13}
W0 = np.array([.35, .25, .15, .15, .10])

def norm(d):
    m = max(d.values()); return np.array([10*d[p]/m for p in P])

def scores(h=h2h, st=starts):
    c1 = norm(h)
    c2 = norm({p: wins[p]/st[p] for p in P})
    c3 = norm({p: np.mean(winners[p]) for p in P})
    c4 = (norm(titles) + norm(gp_wins))/2
    c5 = (norm(seasons) + norm(span))/2
    return np.vstack([c1, c2, c3, c4, c5]).T   # rows = riders, columns = criteria

def index(S, w): return S @ (w/np.sum(w))

def show(name, v):
    print(f"{name:34s}" + "  ".join(f"{p} {x:5.2f}" for p, x in zip(P, v)) + f"   -> {P[int(np.argmax(v))]}")

S = scores()
print("C1 duels:", {p: round(100*float(h2h[p]), 1) for p in P})
print("C1 duels (won/total):", {"Rossi": (sum(v[1] for v in duels_rossi.values()), sum(v[1]+v[2] for v in duels_rossi.values())), "Marquez": (sum(v[1] for v in duels_marquez.values()), sum(v[1]+v[2] for v in duels_marquez.values()))})
print("C3 mean distinct winners:", {p: round(float(np.mean(winners[p])), 3) for p in P})
print("\nTable 2 (scores 0-10)")
for k, c in enumerate(["C1", "C2", "C3", "C4", "C5"]): show(c, S[:, k])
show("INDEX", index(S, W0))

print("\nTable 3 (scenarios)")
show("Equal weights", index(S, np.ones(5)))
for k in range(5):
    w = W0.copy(); w[k] = 0; show(f"Without C{k+1}", index(S, w))
show("Agostini with 119 starts", index(scores(st={**starts, "Agostini": 119}), W0))
for x in (.70, .80): show(f"Agostini duels = {x:.0%}", index(scores(h={**h2h, "Agostini": x}), W0))

# breakeven weight for dominance (the other weights are rescaled proportionally)
lo, hi = .25, 1.0
for _ in range(60):
    wd = (lo+hi)/2; w = W0.copy(); w[1] = 0; w = w/w.sum()*(1-wd); w[1] = wd
    v = index(S, w); lo, hi = (wd, hi) if v[2] > v[0] else (lo, wd)
print(f"\nDominance weight at which Agostini ties Marquez: {wd:.3f}")
# breakeven for Agostini's teammate ratio
lo, hi = .5714, 1.0
for _ in range(60):
    x = (lo+hi)/2; v = index(scores(h={**h2h, "Agostini": x}), W0); lo, hi = (x, hi) if v[2] > v[0] else (lo, x)
print(f"Agostini teammate ratio at which he ties Marquez: {x:.3f}")

# Monte Carlo
rng = np.random.default_rng(20261203)
N = 100_000
for label, alpha in (("flat Dirichlet Dir(1,...,1)", np.ones(5)), ("near base weights Dir(20*w0)", 20*W0)):
    w = rng.dirichlet(alpha, N)
    best = np.argmax(w @ S.T, axis=1)
    print(f"Monte Carlo {label}: " + ", ".join(f"{p} {np.sum(best == i)} ({100*np.mean(best == i):.2f}%)" for i, p in enumerate(P)))

# Rossi is not impossible: he wins with weight concentrated on honours and longevity
show("Only C4 40% and C5 60%", index(S, np.array([0, 0, 0, .40, .60])))

# Sprints: without Marquez's 2026 title (titles, title span and title-year winners change)
_t, _s, _wn = dict(titles), dict(span), dict(winners)
titles["Marquez"] = 9; span["Marquez"] = 12; winners["Marquez"] = winners["Marquez"][:-1]  # without 2026
S_ns = scores(); v_ns = index(S_ns, W0); v_base = index(S, W0)
titles.update(_t); span.update(_s); winners.update(_wn)
print()
show("Without the 2026 title", v_ns)
show("Weighted (p = 2/3)", 2/3*v_base + 1/3*v_ns)
