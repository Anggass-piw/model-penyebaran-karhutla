"""Faktor angin dan kemiringan lereng untuk penyebaran api."""
import numpy as np


def neighbor_factors(wind_u, wind_v, dx=30.0, dy=30.0):
    """Bobot arah 8-neighbor (dy, dx) berdasarkan proyeksi vektor angin."""
    offsets = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    speed = float(np.hypot(wind_u, wind_v))
    factors = {}
    for di, dj in offsets:
        norm = np.hypot(di * dy, dj * dx)
        align = (di * dy * wind_v + dj * dx * wind_u) / (norm * speed + 1e-9)
        factors[(di, dj)] = float(np.exp(0.9 * align * min(speed, 12) / 6.0) / norm)
    return factors


def slope_factor(elevation, i, j, di, dj, dx=30.0, dy=30.0):
    """Semakin menanjak ke arah neighbor, semakin cepat api menjalar."""
    ny, nx = elevation.shape
    ni, nj = i + di, j + dj
    if not (0 <= ni < ny and 0 <= nj < nx):
        return 0.0
    rise = elevation[ni, nj] - elevation[i, j]
    run = np.hypot(di * dy, dj * dx)
    return float(np.exp(1.2 * np.clip(rise / run, -1.0, 1.0)))


def spread_probability(fuel, wind_mult, slope_mult, base=0.42):
    return float(np.clip(base * (0.35 + 0.9 * fuel) * wind_mult * slope_mult, 0, 0.98))
