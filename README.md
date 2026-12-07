# Who Is the Greatest MotoGP Rider of All Time?

**A Quantitative Assessment of Agostini, Rossi and Márquez**

Wayra Racing · December 2026 · [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24914969.svg)](https://doi.org/10.5281/zenodo.24914969)

This repository contains the paper and the code behind it. The study compares Giacomo Agostini, Valentino Rossi and Marc Márquez with a five-criteria index built on official premier-class results up to the end of the 2026 season.

| Criterion | Weight |
|---|---|
| C1 Performance against the teammate | 35% |
| C2 Dominance (win rate) | 25% |
| C3 Championship competitiveness | 15% |
| C4 Honours | 15% |
| C5 Longevity | 10% |

**Result:** Márquez 8.64, Agostini 7.99, Rossi 6.92 (out of 10).

Across 100,000 Monte Carlo weight vectors drawn from a flat Dirichlet distribution, Márquez finishes first in 70.4% of cases, Agostini in 29.6% and Rossi in 7 cases.

## Contents

- `paper/Greatest_MotoGP_Rider_Wayra_Racing.pdf`: the full paper.
- `code/goat_index.py`: reproduces every figure in the paper (Tables 2 and 3, both breakeven thresholds, the Monte Carlo simulations and the sprint scenario).
- `code/output.txt`: the expected output.

## Run it

```bash
pip install -r requirements.txt
python code/goat_index.py
```

The simulation uses a fixed seed (20261203), so every run gives exactly the numbers in `code/output.txt`.

## Cite

> Wayra Racing (2026). *Who Is the Greatest MotoGP Rider of All Time? A Quantitative Assessment of Agostini, Rossi and Márquez*. Zenodo. https://doi.org/10.5281/zenodo.24914969

## License

The paper is © 2026 Wayra Racing, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The code is released under the MIT License (see `LICENSE`).

More from Wayra: [wayraracing.com](https://www.wayraracing.com/resources)
