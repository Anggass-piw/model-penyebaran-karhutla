"""Visualisasi hasil simulasi kebakaran."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cellular_automata import simulate, load_scenario

ROOT = Path(__file__).resolve().parents[1]


def visualize(state, out=ROOT / "fire_spread.png"):
    elevation, _, _, _, _ = load_scenario()
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    im = axes[0].imshow(state, cmap="viridis", origin="lower")
    axes[0].set_title("Status sel (0=belum terbakar, 1=terbakar, 2=habis)")
    plt.colorbar(im, ax=axes[0], fraction=0.046)
    axes[1].imshow(elevation, cmap="terrain", origin="lower")
    axes[1].contour(state == 2, levels=[0.5], colors="red", linewidths=0.8)
    axes[1].set_title("Area terbakar di atas topografi")
    for ax in axes:
        ax.set_xlabel("kolom"); ax.set_ylabel("baris")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out


if __name__ == "__main__":
    state, hist = simulate(40)
    print("luas terbakar (ha):", round(hist[-1] * 0.09, 1))
    print("gambar:", visualize(state))
