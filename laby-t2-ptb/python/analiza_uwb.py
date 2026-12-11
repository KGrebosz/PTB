#!/usr/bin/env python3
"""T2, pkt 2.3-2.6: obliczenia i wykres. Uruchom z katalogu glownego repo:
python python/analiza_uwb.py
Wartosci Pk-Pk odczytane z pomiaru oscyloskopu TDS8200 (zdjecia w PTB_T2/UWB)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker

C = 299792458.0
L = lambda u0, u: 20*np.log10(u0/u)

# 2.3: U_odniesienia, U_z_materialem [mV], opoznienie [ns], grubosc [m].
l_styropian = 0.095
l_beton = 0.235
L_styropian = L(110.0598, 93.3454)
L_beton = L(162.8448, 120.6340)
# Dla styropianu 50 ps to granica odczytu, dla betonu 420 ps to odczyt.
n_max_styropian = 1 + C * 0.05e-9 / l_styropian
n_beton = 1 + C * 0.42e-9 / l_beton
print(f"2.3 styropian: L = {L_styropian:.2f} dB ({L_styropian/(l_styropian*100):.3f} dB/cm), "
      f"er do ok. {n_max_styropian**2:.2f}, v/c od ok. {1/n_max_styropian:.2f}")
print(f"2.3 beton: L = {L_beton:.2f} dB ({L_beton/(l_beton*100):.3f} dB/cm), "
      f"sqrt(er) = {n_beton:.3f}, er = {n_beton**2:.2f}, v = {C/n_beton:.3e} m/s = {1/n_beton:.3f} c")
# 2.4 dyfrakcja
u_bez = 212.0468
for k, u in {"plyta czesciowo": 247.3237, "plyta cala": 81.82251}.items():
    print(f"2.4 {k}: 20log(U/U0) = {-L(u_bez, u):+.2f} dB")
# 2.6 szczeliny
u_bez = 428.4508
for k, u in {"poziomo": 309.2084, "pionowo": 68.01885, "45 st.": 183.2752}.items():
    print(f"2.6 {k}: L = {L(u_bez, u):.2f} dB")
idealne_45 = 20 * np.log10(np.cos(np.pi / 4)**2)
pomiar_45 = -L(309.2084, 183.2752)
print(f"2.6 45 st. wzgledem poziomu: model {idealne_45:+.2f} dB, pomiar {pomiar_45:+.2f} dB")

# 2.5 amplituda od odleglosci
d = np.array([0.3, 0.6, 0.9, 1.2, 1.5, 1.8, 2.1])
U = np.array([554.5509, 377.5395, 278.5839, 241.7363, 195.7588, 170.0660, 141.5516])

def fit(d, U):
    x, y = np.log10(d), np.log10(U)
    p, cov = np.polyfit(x, y, 1, cov=True)
    r2 = 1 - np.sum((y-np.polyval(p, x))**2)/np.sum((y-y.mean())**2)
    return -p[0], np.sqrt(cov[0, 0]), r2, 10**p[1]

a, sa, r2, A = fit(d, U)
a2, sa2, r22, _ = fit(d[1:], U[1:])
print(f"2.5 alpha = {a:.4f} +/- {sa:.4f}, R2 = {r2:.4f}; bez 0,3 m: {a2:.4f} +/- {sa2:.4f}")

os.makedirs("wykresy", exist_ok=True)
dd = np.linspace(0.25, 2.3, 200)
plt.figure(figsize=(6.2, 4.0))
plt.loglog(d, U, "o", color="#1f5fa8", label="pomiar")
alpha_label = f"{a:.2f}".replace(".", "{,}")
plt.loglog(dd, A*dd**(-a), "-", color="#1f5fa8", label=rf"dopasowanie, $\alpha={alpha_label}$")
plt.loglog(dd, U[0]*(dd/d[0])**(-1), "--", color="#888888", label=r"model $\alpha=1$")
plt.xlabel("odległość d [m]"); plt.ylabel("amplituda Pk-Pk [mV]")
plt.xticks([0.3, 0.6, 0.9, 1.5, 2.1], ["0,3", "0,6", "0,9", "1,5", "2,1"])
plt.yticks([100, 200, 300, 500], ["100", "200", "300", "500"])
ax = plt.gca(); ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
plt.grid(True, which="both", alpha=0.3); plt.legend(frameon=False)
plt.tight_layout()
plt.savefig("wykresy/uwb_odleglosc.pdf", metadata={"CreationDate": None, "ModDate": None})
