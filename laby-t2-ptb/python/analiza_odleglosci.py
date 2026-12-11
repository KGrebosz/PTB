"""Dopasuj model propagacji do danych z punktu 1.2 B.

Uruchom: python python/analiza_odleglosci.py [plik.csv]
Format CSV (UTF-8): nagłówek d_m,p_dbm, przecinek jako separator kolumn
i kropka dziesiętna. Każdy wiersz odpowiada jednemu pomiarowi.
"""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import NullFormatter
from scipy.stats import linregress


ROOT = Path(__file__).resolve().parents[1]
D0_M = 1.0
N_FREE_SPACE = 2.0


def load_measurements(path: Path):
    with path.open(encoding="utf-8-sig") as source:
        if source.readline().strip() != "d_m,p_dbm":
            raise ValueError("Oczekiwany nagłówek CSV: d_m,p_dbm.")
        values = np.loadtxt(source, delimiter=",", ndmin=2)

    if values.shape[1] != 2 or len(values) < 3 or not np.isfinite(values).all():
        raise ValueError("Podaj co najmniej trzy pomiary z dwiema skończonymi wartościami.")
    distance, power = values[np.argsort(values[:, 0])].T
    if np.any(distance <= 0) or np.ptp(distance) == 0:
        raise ValueError("Odległości muszą być dodatnie, w tym co najmniej dwie różne.")
    if np.ptp(power) == 0:
        raise ValueError("Przy stałej mocy współczynnik R^2 jest nieokreślony.")
    return distance, power


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="?", default=ROOT / "karta" / "odleglosc.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "wykresy" / "moc_odleglosc.pdf")
    args = parser.parse_args()
    try:
        distance, power = load_measurements(args.csv)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Brak poprawnych danych 1.2 B ({args.csv}): {error}\n")

    log_distance = np.log10(distance / D0_M)
    fit = linregress(log_distance, power)
    n = -fit.slope / 10
    r_squared = fit.rvalue**2
    fitted_power = fit.intercept + fit.slope * log_distance
    # Dopasowanie tylko wyrazu wolnego przy nachyleniu -20 dB/dekadę.
    free_slope = -10 * N_FREE_SPACE
    free_intercept = np.mean(power - free_slope * log_distance)

    print(f"a = {fit.slope:.4f} dB/dekadę, P0 = {fit.intercept:.4f} dBm")
    print(f"n = {n:.4f}, R^2 = {r_squared:.4f}, P0 dla n=2 = {free_intercept:.4f} dBm")
    print("d [m] | pomiar [dBm] | model [dBm] | reszta [dB]")
    for d, measured, fitted in zip(distance, power, fitted_power):
        print(f"{d:g} | {measured:g} | {fitted:.3f} | {measured - fitted:+.3f}")

    grid = np.geomspace(distance.min(), distance.max(), 200)
    log_grid = np.log10(grid / D0_M)
    plt.switch_backend("Agg")
    fig, ax = plt.subplots(figsize=(6.3, 3.5), layout="constrained")
    ax.plot(grid, fit.intercept + fit.slope * log_grid, label="Model dopasowany")
    ax.plot(grid, free_intercept + free_slope * log_grid, "--", label="Wolna przestrzeń (n = 2)")
    ax.scatter(distance, power, color="black", label="Pomiary", zorder=3)
    ax.set(xscale="log", xlabel="Odległość [m] (skala logarytmiczna)",
           ylabel="Moc odbierana [dBm]")
    tick_distance = np.unique(distance)
    ax.set_xticks(tick_distance, labels=[f"{d:g}".replace(".", ",") for d in tick_distance])
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.grid(alpha=0.25)
    ax.legend()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


if __name__ == "__main__":
    main()
