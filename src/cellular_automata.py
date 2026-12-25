"""Cellular automata penyebaran kebakaran hutan/lahan."""
import json
import numpy as np
from pathlib import Path
from wind_slope_factor import neighbor_factors, slope_factor, spread_probability

ROOT = Path(__file__).resolve().parents[1]
UNBURNED, BURNING, BURNT = 0, 1, 2
OFFSETS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def load_scenario():
    d = np.load(ROOT / "data/terrain_wind.npz")
    ign = json.loads((ROOT / "configs/ignition_points.json").read_text())
    return d["elevation"], d["wind_u"], d["wind_v"], d["fuel"], ign["points"]


def simulate(steps=40, seed=0, base=0.42):
    elevation, wind_u, wind_v, fuel, points = load_scenario()
    rng = np.random.default_rng(seed)
    ny, nx = elevation.shape
    state = np.zeros((ny, nx), dtype=np.int8)
    for r, c in points:
        state[r, c] = BURNING
    wind = neighbor_factors(float(wind_u.mean()), float(wind_v.mean()))
    history = []
    for _ in range(steps):
        burning = np.argwhere(state == BURNING)
        new = []
        for i, j in burning:
            for di, dj in OFFSETS:
                ni, nj = i + di, j + dj
                if not (0 <= ni < ny and 0 <= nj < nx) or state[ni, nj] != UNBURNED:
                    continue
                p = spread_probability(fuel[ni, nj], wind[(di, dj)],
                                       slope_factor(elevation, i, j, di, dj), base)
                if rng.random() < p:
                    new.append((ni, nj))
        state[state == BURNING] = BURNT
        for i, j in new:
            state[i, j] = BURNING
        history.append(int((state > 0).sum()))
        if not new:
            break
    return state, np.array(history)


if __name__ == "__main__":
    state, hist = simulate(40)
    cell_ha = (30 * 30) / 10000.0
    print("luas terbakar (ha):", round(hist[-1] * cell_ha, 1), "| langkah:", len(hist))
