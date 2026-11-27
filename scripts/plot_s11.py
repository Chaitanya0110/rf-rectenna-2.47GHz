"""Plot S11 of the HFSS-extracted antenna model.

Reads ltspice/antenna.snb (binary S-parameter data exported from HFSS for
LTspice: 16-byte header, then N records of <freq, Re(S11), Im(S11)> as
little-endian float64) and writes docs/images/s11.png.

Usage (from the repository root):  python scripts/plot_s11.py
Requires: numpy, matplotlib
"""
import struct
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SNB = ROOT / "ltspice" / "antenna.snb"
OUT = ROOT / "docs" / "images" / "s11.png"


def load_snb(path):
    raw = path.read_bytes()
    n = struct.unpack("<i", raw[4:8])[0]
    rows = [struct.unpack("<ddd", raw[16 + 24 * i: 40 + 24 * i]) for i in range(n)]
    a = np.array(rows)
    return a[:, 0], a[:, 1] + 1j * a[:, 2]


def main():
    f, s11 = load_snb(SNB)
    db = 20 * np.log10(np.abs(s11))
    i = int(db.argmin())
    below = np.where(db < -10)[0]
    f_lo, f_hi = f[below.min()], f[below.max()]

    print(f"Points: {len(f)}  ({f[0]/1e9:.2f}-{f[-1]/1e9:.2f} GHz)")
    print(f"Min S11 : {db[i]:.1f} dB at {f[i]/1e9:.3f} GHz")
    print(f"-10 dB BW: {f_lo/1e9:.3f}-{f_hi/1e9:.3f} GHz ({(f_hi-f_lo)/1e6:.0f} MHz)")

    fig, ax = plt.subplots(figsize=(7, 4), dpi=150)
    ax.plot(f / 1e9, db, lw=2, color="#1f5fbf")
    ax.axhline(-10, ls="--", lw=1, color="gray")
    ax.axvspan(f_lo / 1e9, f_hi / 1e9, color="#1f5fbf", alpha=0.12,
               label=f"-10 dB BW: {(f_hi-f_lo)/1e6:.0f} MHz")
    ax.plot(f[i] / 1e9, db[i], "o", color="crimson")
    ax.annotate(f"{db[i]:.1f} dB @ {f[i]/1e9:.2f} GHz", (f[i] / 1e9, db[i]),
                textcoords="offset points", xytext=(12, 4), color="crimson")
    ax.set_xlabel("Frequency (GHz)")
    ax.set_ylabel("|S11| (dB)")
    ax.set_title("Patch antenna return loss (HFSS)")
    ax.grid(alpha=0.3)
    ax.legend(loc="lower right")
    fig.tight_layout()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT)
    print("Saved", OUT)


if __name__ == "__main__":
    main()
