"""PTB T2, punkty 1.1 C i 1.1 D – analiza przebiegów |S21| z analizatora (tryb CW).

Uruchom z dowolnego katalogu:  python python/analiza_vna.py
Wyniki trafiają do katalogu wykresy/.
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import optimize, stats

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "PTB_T2" / "VNA"
OUT = ROOT / "wykresy"

# nazwa pliku -> (punkt karty, częstotliwość, warunki)
SERIES = {
    "1_1_C_LOS":      ("C", "3,5 GHz", "LOS"),
    "1_1_C_NLOS":     ("C", "3,5 GHz", "NLOS"),
    "1_1_D_LOS":      ("D", "3,5 GHz", "LOS"),
    "1_1_D_NLOS":     ("D", "3,5 GHz", "NLOS"),
    "1_1_D_868_LOS":  ("D", "868 MHz", "LOS"),
    "1_1_D_868_NLOS": ("D", "868 MHz", "NLOS"),
}
# (tytuł wykresu, plik LOS, plik NLOS, nazwa pliku z wykresem)
GROUPS = [
    ("1.1 C: ruch obiektów wokół anten, 3,5 GHz", "1_1_C_LOS", "1_1_C_NLOS", "1_1_C"),
    ("1.1 D: ruch anteny odbiorczej, 3,5 GHz", "1_1_D_LOS", "1_1_D_NLOS", "1_1_D"),
    ("1.1 D: ruch anteny odbiorczej, 868 MHz", "1_1_D_868_LOS", "1_1_D_868_NLOS", "1_1_D_868"),
]
OKNO = 251  # okno średniej kroczącej [próbki], ok. 1,5 s

COLOR = {"LOS": "#257de0", "NLOS": "#f47230"}
plt.rcParams.update({
    "font.family": "serif", "font.size": 9, "axes.titlesize": 9,
    "axes.spines.top": False, "axes.spines.right": False,
    "grid.color": "#dddddd", "legend.frameon": False,
})


def wczytaj(path):
    """Plik z VNA: 3 linie nagłówka, kolumny trigger / mag / ang oddzielone tabulatorem."""
    a = np.loadtxt(path, comments="#", skiprows=3, usecols=(0, 1, 2))
    return a[:, 1]  # moduł |S21| w skali liniowej


def wykres_przebiegu(tytul, mag_los, mag_nlos, nazwa):
    fig, axes = plt.subplots(2, 1, figsize=(7.0, 4.4), sharex=True, layout="constrained")
    for ax, mag, war in zip(axes, (mag_los, mag_nlos), ("LOS", "NLOS")):
        n = np.arange(1, len(mag) + 1)
        poziom = 20 * np.log10(mag)
        srednia = 10 * np.log10(np.convolve(mag ** 2, np.ones(OKNO) / OKNO, mode="same"))
        h = OKNO // 2
        ax.plot(n, poziom, color=COLOR[war], lw=0.6, label=r"$|S_{21}|$")
        ax.plot(n[h:-h], srednia[h:-h], color="#222222", lw=1.2, label="średnia krocząca")
        ax.set_ylabel(r"$|S_{21}|$ [dB]")
        ax.set_title(war, loc="left", fontweight="bold")
        ax.grid(True)
    axes[0].legend(loc="lower right", ncol=2, fontsize=8)
    axes[1].set_xlabel("Numer próbki (5001 próbek w ok. 30 s)")
    axes[1].set_xlim(1, len(mag_los))
    fig.suptitle(tytul, fontsize=9)
    fig.savefig(OUT / f"{nazwa}_trace.pdf")
    plt.close(fig)


def dopasuj(mag):
    """Normalizacja do RMS i dopasowanie rozkładów Rayleigha i Rice'a."""
    r = mag / np.sqrt(np.mean(mag ** 2))
    _, sigma_ray = stats.rayleigh.fit(r, floc=0)
    # Dokładniejsze kryterium zbieżności stabilizuje zaokrąglenie K.
    b, _, sigma_rice = stats.rice.fit(r, floc=0, optimizer=optymalizuj_rice)
    K = b ** 2 / 2                                 # K = nu^2 / (2 sigma^2)
    return r, sigma_ray, b, sigma_rice, K


def optymalizuj_rice(funkcja, start, args, disp):
    return optimize.fmin(funkcja, start, args=args, disp=disp, xtol=1e-10, ftol=1e-10)


def odleglosci_ks(dopasowanie):
    """Odległości dystrybuant empirycznej i dopasowanych, bez wartości p."""
    r, sigma_ray, b, sigma_rice, _ = dopasowanie
    d_ray = stats.ks_1samp(r, stats.rayleigh(0, sigma_ray).cdf).statistic
    d_rice = stats.ks_1samp(r, stats.rice(b, 0, sigma_rice).cdf).statistic
    return d_ray, d_rice


def wykres_histogramow(wyniki):
    fig, axes = plt.subplots(3, 2, figsize=(7.0, 7.6), sharex=True, layout="constrained")
    x = np.linspace(0, 3.2, 400)
    for wiersz, (_, a, b_, _) in enumerate(GROUPS):
        for kol, nazwa in enumerate((a, b_)):
            r, s_ray, b, s_rice, K = wyniki[nazwa]
            pkt, f, war = SERIES[nazwa]
            ax = axes[wiersz, kol]
            ax.hist(r, bins=60, range=(0, 3.2), density=True, color=COLOR[war],
                    alpha=0.55, edgecolor="white", linewidth=0.4, label="pomiar")
            ax.plot(x, stats.rayleigh.pdf(x, 0, s_ray), color="#555555", ls="--", lw=1.6,
                    label="Rayleigh")
            ax.plot(x, stats.rice.pdf(x, b, 0, s_rice), color="#111111", lw=1.4,
                    label=f"Rice, K = {K:.2f}")
            ax.set_title(f"{f}, punkt {pkt}, {war}", loc="left")
            ax.legend(fontsize=7)
            ax.grid(True)
            if kol == 0:
                ax.set_ylabel("gęstość")
    for ax in axes[-1]:
        ax.set_xlabel(r"$r=|S_{21}|/|S_{21}|_{\mathrm{RMS}}$")
    fig.savefig(OUT / "1_1_CD_histogramy.pdf")
    plt.close(fig)


def liczba(v, d=1):
    return f"{v:.{d}f}".replace(".", "{,}").replace("-", "$-$")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    dane = {n: wczytaj(DATA / f"{n}.csv") for n in SERIES}

    for tytul, a, b_, nazwa in GROUPS:
        wykres_przebiegu(tytul, dane[a], dane[b_], nazwa)

    wyniki = {n: dopasuj(m) for n, m in dane.items()}
    wykres_histogramow(wyniki)

    wiersze = []
    print(f"{'seria':16s}{'średnia':>9s}{'odch.':>7s}{'min':>8s}{'max':>8s}{'zakres':>8s}"
          f"{'K':>8s}{'D_Ray':>8s}{'D_Rice':>8s}")
    for n, mag in dane.items():
        L = 20 * np.log10(mag)
        sr = 10 * np.log10(np.mean(mag ** 2))      # średnia moc w dB
        K = wyniki[n][4]
        d_ray, d_rice = odleglosci_ks(wyniki[n])
        pkt, f, war = SERIES[n]
        print(f"{n:16s}{sr:9.1f}{L.std():7.1f}{L.min():8.1f}{L.max():8.1f}{L.max() - L.min():8.1f}"
              f"{K:8.3f}{d_ray:8.3f}{d_rice:8.3f}")
        wiersze.append(f"{pkt} & {f} & {war} & {liczba(sr)} & {liczba(L.std())} & {liczba(L.min())} & "
                       f"{liczba(L.max())} & {liczba(L.max() - L.min())} & {liczba(K, 3)} & "
                       f"{liczba(d_ray, 3)} & {liczba(d_rice, 3)} \\\\")
    (OUT / "tab_wyniki.tex").write_text("\n".join(wiersze) + "\n", encoding="utf-8")
