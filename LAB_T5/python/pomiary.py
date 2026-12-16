"""Vector figures from Simulink logs. Frequencies in kHz, PSD relative to peak."""
from pathlib import Path
import csv
import numpy as np
from scipy.io import loadmat
from scipy.signal import welch
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / '.lokalne'
OUT = ROOT / 'wyniki'
plt.rcParams.update({'font.size': 9, 'pdf.fonttype': 42, 'axes.spines.top': False,
                     'axes.spines.right': False, 'axes.grid': True, 'grid.alpha': .22,
                     'axes.prop_cycle': plt.cycler(color=['#075d78','#b54a16','#347c48','#764991'])})


def load(name):
    return loadmat(LOG / (name + '.mat'), squeeze_me=True, struct_as_record=False)


def save(fig, task, name):
    fmt = FuncFormatter(lambda x, _: f'{x:g}'.replace('.', ','))
    for ax in fig.axes:
        ax.xaxis.set_major_formatter(fmt)
        ax.yaxis.set_major_formatter(fmt)
    fig.savefig(OUT / f'zad{task}' / (name + '.pdf'), metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)


def table(task, name, headers, rows):
    with (OUT / f'zad{task}' / (name + '.csv')).open('w',newline='',encoding='utf8') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(headers.split())
        w.writerows(rows)


def spec(x, rc, hold=3):
    f, p = welch(np.repeat(x.ravel('F'),hold), fs=rc*hold, nperseg=4096,
                 window='hann', return_onesided=False, detrend=False)
    return np.fft.fftshift(f), 10*np.log10(np.maximum(np.fft.fftshift(p)/p.max(),1e-12))


def minima(f,p,r):
    result=[]
    for sign in (-1,1):
        ids=np.where(abs(f-sign*r)<.15*r)[0]
        result.append(f[ids[p[ids].argmin()]])
    return result


def first():
    fig,ax=plt.subplots(4,2,figsize=(6.55,5.25),layout='constrained')
    comp,bx=plt.subplots(2,2,figsize=(6.55,3.8),sharex=True,sharey=True,layout='constrained')
    rows=[]
    for k,(rc,rs) in enumerate([(100,20),(300,20),(300,30),(300,60)]):
        d=load(f'one{rc}_{rs}')
        a,q,c,u,x=[d[key].ravel('F') for key in ('a','q','c','u','x')]
        assert np.allclose(x,c*u) and np.allclose(u,np.repeat(q,rc//rs))
        assert np.isclose(np.diff(d['t'])[0]*rs*1000,1024)
        if not k:
            table(1,'samples','index symbol_I symbol_Q chip DSSS_I DSSS_Q',
                  zip(np.repeat(a,5)[:100],u.real[:100],u.imag[:100],c[:100],x.real[:100],x.imag[:100]))
            for i,(v,y,label) in enumerate([(np.repeat(a,5),a,'Indeks'),(u,q,'QPSK'),(c,c,'Gold'),(x,x,'DSSS')]):
                for part,l,ls in [(y.real,'I','-'),(y.imag,'Q','--')] if np.iscomplexobj(y) else [(y,'','-')]:
                    n=10 if i<2 else 50
                    ax[i,0].step(np.arange(n+1)*500/n,part[:n+1],ls,where='post',lw=1,label=l)
                ax[i,0].set(xlim=(0,500),ylabel=label)
                if i==1: ax[i,0].legend(ncol=2,loc='upper right',fontsize=7)
                f,p=spec(v,rc)
                ax[i,1].plot(f,p,lw=.6)
                ax[i,1].set(xlim=(-150,150),ylim=(-70,3))
        b=bx.flat[k]
        row=[rc,rs,rc//rs,len(a),d['t'][1]]
        for v,r,label in [(u,rs,'QPSK'),(x,rc,'DSSS')]:
            f,p=spec(v,rc)
            b.plot(f,p,lw=.65,label=label)
            row.extend(minima(f,p,r))
        b.set(title=f'{chr(65+k)}     {rc} kczip/s, {rs} kBd',xlim=(-360,360),ylim=(-55,3))
        rows.append(row)
    ax[0,0].set_title('Przebieg w czasie')
    ax[0,1].set_title('Gęstość mocy względem maksimum [dB]')
    ax[3,0].set_xlabel('Czas [µs]')
    ax[3,1].set_xlabel('Częstotliwość [kHz]')
    bx[0,0].legend(fontsize=7)
    comp.supxlabel('Częstotliwość [kHz]',fontsize=9)
    comp.supylabel('Względna gęstość mocy [dB]',fontsize=9)
    save(fig,1,'signals'); save(comp,1,'rates')
    table(1,'rates','Rc_kchip_s Rs_kBd SF symbols frame_s QPSK_left_kHz QPSK_right_kHz DSSS_left_kHz DSSS_right_kHz',rows)


def second():
    fig,ax=plt.subplots(2,2,figsize=(6.55,3.65),sharex=True,sharey=True,layout='constrained')
    rows=[]
    for b,n in zip(ax.flat,[0,1,2,5]):
        d=load(f'two{n}')
        c=d['c'].ravel('F')
        assert np.all(c[63:]==c[:-63])
        rho=np.mean(c[:63]*np.roll(c[:63],n))
        rows.append([n,n*2.5,rho,np.mean(abs(d['z'].ravel('F')[1:])**2)])
        for key,label in [('x','Wejście'),('y','Po mnożeniu')]:
            f,p=spec(d[key],400,5)
            b.plot(f,p,lw=.65,label=label)
        b.set(title=f'd = {n}',xlim=(-550,550),ylim=(-55,4))
    ax[0,0].legend(fontsize=7)
    fig.supxlabel('Częstotliwość [kHz]',fontsize=9)
    fig.supylabel('Względna gęstość mocy [dB]',fontsize=9)
    save(fig,2,'delay')
    table(2,'delay','chips delay_us correlation mean_square_after_integrator',rows)


if __name__=='__main__':
    first()
    second()
