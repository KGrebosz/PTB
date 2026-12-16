"""PTB T5: obliczenia SF, SIR i wykresy BER/FER z karty pomiarowej."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'wykresy'
COLS = ('gain', 'sir_db', 'ber80', 'ber200', 'fer80', 'fer200')


def pl(x):
    return f'{x:g}'.replace('.', '{,}')


def main():
    with (ROOT / 'karta' / 'ber_fer.csv').open(encoding='utf-8', newline='') as f:
        rows = sorted(csv.DictReader(f), key=lambda r: float(r['sir_db']))
    a = np.array([[float(r[c]) for c in COLS] for r in rows])
    if not np.isfinite(a).all() or np.any((a[:, 2:] < 0) | (a[:, 2:] > 1)):
        raise ValueError('Niepoprawne dane BER/FER')
    sir = 10 ** (a[:, 1] / 10)
    OUT.mkdir(exist_ok=True)
    # Wiersze tabeli bez powielania danych w main.tex.
    lines = []
    for i, r in enumerate(rows):
        cells = []
        for c in COLS:
            val = r[c].replace('.', '{,}')
            star = '^*' if c in r['uwagi'].split(';') else ''
            cells.append('$' + val + star + '$')
        row = ' & '.join(cells)
        if i < len(rows) - 1:
            row += ' ' + chr(92) * 2
        lines.append(row)
    (OUT / 'tab_ber_fer.tex').write_text('\n'.join(lines), encoding='utf-8')
    # Szerokości listków głównych: odczyty graficzne, nie pomiar B99.
    b = np.array([[40, 200], [40, 600], [40, 800]])
    sf = b[:, 1] / b[:, 0]
    gp = 10 * np.log10(sf)
    dg = 10 * np.log10(200 / 80)
    print('Bk, Br [kHz], SF, Gp [dB]:')
    for (bk, br), s, g in zip(b, sf, gp):
        print(f'{bk}, {br}, {s:g}, {g:.4f}')
    print(f'Różnica Gp: {dg:.4f} dB')
    print('SIR [dB] -> SIR:')
    for db, v in zip(a[:, 1], sir):
        print(f'{db:g} -> {v:.6f}')
    macros = {'sfA': pl(sf[0]), 'sfB': pl(sf[1]), 'sfC': pl(sf[2]),
              'gpB': pl(round(gp[1], 2)), 'deltaGp': pl(round(dg, 2)),
              'sirExample': f'{10**(-7.964/10):.3f}'.replace('.', '{,}')}
    (OUT / 'obliczenia.tex').write_text(''.join('\\newcommand{\\' + k + '}{' + v + '}\n' for k, v in macros.items()), encoding='utf-8')
    plt.rcParams.update({'pdf.use14corefonts': True, 'font.family': 'sans-serif',
                         'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False})
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.7), layout='constrained')
    for ax, label, cols, ticks in zip(axes, ('BER', 'FER'), ((2, 3), (4, 5)),
                                      ((.01, .02, .05, .1, .2), (.001, .01, .1))):
        for col, rate, marker in zip(cols, (80, 200), ('o', 's')):
            y = np.where(a[:, col] > 0, a[:, col], np.nan)
            ax.loglog(sir, y, marker=marker, markersize=3, label=f'{rate} kb/s')
        ax.set(xlabel='SIR (stosunek mocy)', ylabel=label, xlim=(.095, .36))
        ax.xaxis.set_major_locator(FixedLocator([.1, .15, .2, .3]))
        ax.yaxis.set_major_locator(FixedLocator(ticks))
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_formatter(FuncFormatter(lambda x, _: f'{x:g}'.replace('.', ',')))
            axis.set_minor_locator(NullLocator())
        ax.grid(alpha=.25)
        ax.legend(loc='lower left', fontsize=7)
    fig.savefig(OUT / 'ber_fer.pdf', metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)


if __name__ == '__main__':
    main()
 + val + star + '
    # Szerokości listków głównych: odczyty graficzne, nie pomiar B99.
    b = np.array([[40, 200], [40, 600], [40, 800]])
    sf = b[:, 1] / b[:, 0]
    gp = 10 * np.log10(sf)
    dg = 10 * np.log10(200 / 80)
    print('Bk, Br [kHz], SF, Gp [dB]:')
    for (bk, br), s, g in zip(b, sf, gp):
        print(f'{bk}, {br}, {s:g}, {g:.4f}')
    print(f'Różnica Gp: {dg:.4f} dB')
    print('SIR [dB] -> SIR:')
    for db, v in zip(a[:, 1], sir):
        print(f'{db:g} -> {v:.6f}')
    macros = {'sfA': pl(sf[0]), 'sfB': pl(sf[1]), 'sfC': pl(sf[2]),
              'gpB': pl(round(gp[1], 2)), 'deltaGp': pl(round(dg, 2)),
              'sirExample': f'{10**(-7.964/10):.3f}'.replace('.', '{,}')}
    (OUT / 'obliczenia.tex').write_text(''.join('\\newcommand{\\' + k + '}{' + v + '}\n' for k, v in macros.items()), encoding='utf-8')
    plt.rcParams.update({'pdf.use14corefonts': True, 'font.family': 'sans-serif',
                         'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False})
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.7), layout='constrained')
    for ax, label, cols, ticks in zip(axes, ('BER', 'FER'), ((2, 3), (4, 5)),
                                      ((.01, .02, .05, .1, .2), (.001, .01, .1))):
        for col, rate, marker in zip(cols, (80, 200), ('o', 's')):
            y = np.where(a[:, col] > 0, a[:, col], np.nan)
            ax.loglog(sir, y, marker=marker, markersize=3, label=f'{rate} kb/s')
        ax.set(xlabel='SIR (stosunek mocy)', ylabel=label, xlim=(.095, .36))
        ax.xaxis.set_major_locator(FixedLocator([.1, .15, .2, .3]))
        ax.yaxis.set_major_locator(FixedLocator(ticks))
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_formatter(FuncFormatter(lambda x, _: f'{x:g}'.replace('.', ',')))
            axis.set_minor_locator(NullLocator())
        ax.grid(alpha=.25)
        ax.legend(loc='lower left', fontsize=7)
    fig.savefig(OUT / 'ber_fer.pdf', metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)


if __name__ == '__main__':
    main()
)
        row = ' & '.join(cells)
        if i < len(rows) - 1:
            row += r' \\'
        lines.append(row)
    (OUT / 'tab_ber_fer.tex').write_text('\n'.join(lines), encoding='utf-8')
    # Szerokości listków głównych: odczyty graficzne, nie pomiar B99.
    b = np.array([[40, 200], [40, 600], [40, 800]])
    sf = b[:, 1] / b[:, 0]
    gp = 10 * np.log10(sf)
    dg = 10 * np.log10(200 / 80)
    print('Bk, Br [kHz], SF, Gp [dB]:')
    for (bk, br), s, g in zip(b, sf, gp):
        print(f'{bk}, {br}, {s:g}, {g:.4f}')
    print(f'Różnica Gp: {dg:.4f} dB')
    print('SIR [dB] -> SIR:')
    for db, v in zip(a[:, 1], sir):
        print(f'{db:g} -> {v:.6f}')
    macros = {'sfA': pl(sf[0]), 'sfB': pl(sf[1]), 'sfC': pl(sf[2]),
              'gpB': pl(round(gp[1], 2)), 'deltaGp': pl(round(dg, 2)),
              'sirExample': f'{10**(-7.964/10):.3f}'.replace('.', '{,}')}
    (OUT / 'obliczenia.tex').write_text(''.join('\\newcommand{\\' + k + '}{' + v + '}\n' for k, v in macros.items()), encoding='utf-8')
    plt.rcParams.update({'pdf.use14corefonts': True, 'font.family': 'sans-serif',
                         'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False})
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.7), layout='constrained')
    for ax, label, cols, ticks in zip(axes, ('BER', 'FER'), ((2, 3), (4, 5)),
                                      ((.01, .02, .05, .1, .2), (.001, .01, .1))):
        for col, rate, marker in zip(cols, (80, 200), ('o', 's')):
            y = np.where(a[:, col] > 0, a[:, col], np.nan)
            ax.loglog(sir, y, marker=marker, markersize=3, label=f'{rate} kb/s')
        ax.set(xlabel='SIR (stosunek mocy)', ylabel=label, xlim=(.095, .36))
        ax.xaxis.set_major_locator(FixedLocator([.1, .15, .2, .3]))
        ax.yaxis.set_major_locator(FixedLocator(ticks))
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_formatter(FuncFormatter(lambda x, _: f'{x:g}'.replace('.', ',')))
            axis.set_minor_locator(NullLocator())
        ax.grid(alpha=.25)
        ax.legend(loc='lower left', fontsize=7)
    fig.savefig(OUT / 'ber_fer.pdf', metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)


if __name__ == '__main__':
    main()
