"""Independent checks for Simulink counters, reference bits and code products."""
from pomiary import load, table, spec, save, OUT, np, plt
import csv


def fourth():
    fig,ax=plt.subplots(2,2,figsize=(6.55,4.2),layout='constrained',
                        gridspec_kw={'width_ratios':[1.8,1]})
    summary=[]
    for i,n in enumerate([0,2]):
        d=load(f'four{n}')
        tx=d['tx'][:,0]
        assert np.all(d['tx']==tx[:,None])
        rx=d['rx']
        # Reproduce the MATLAB Function. No search based on payload errors.
        lag=np.array([np.argmax(abs(np.correlate(r,tx[:26],'full')))-25 for r in rx.T])
        good=(lag>=0)&(lag+676<len(tx))
        errors=np.array([np.count_nonzero(r[l+26:l+676]!=tx[26:676]) if v else -1
                         for l,r,v in zip(lag,rx.T,good)])
        assert np.all(np.cumsum(np.maximum(errors,0))==d['ber'][1])
        assert np.all(np.cumsum(~good)==d['lost'][1])
        assert np.all(good.cumsum()*650==d['ber'][2])
        # Two receiver hits per source frame. Keep first hit after startup.
        assert 2*d['tx'].shape[1]==rx.shape[1]
        control=rx[28:678,2::2]!=tx[26:676,None]
        table(4,f'frames{n}','window lag_bits valid errors_if_valid',
              zip(range(len(lag)),lag,good.astype(int),errors))
        a,b=d['c1'][:,0],d['c2'][:,0]
        rho=np.mean(a*np.roll(b,n))/np.sqrt(np.mean(a*a)*np.mean(b*b))
        walsh=np.mean((a+1)*np.roll(b+1,n))/4
        summary.append([n,walsh,rho,len(lag),sum(~good),int(d['ber'][1,-1]),int(d['ber'][2,-1]),
                        d['ber'][0,-1],control.sum(),control.size,control.mean()])
        for name,label in [('before','Przed mnożeniem'),('after','Po mnożeniu')]:
            f,p=spec(d[name][:,2:12],400,5)
            ax[i,0].plot(f,p,lw=.6,label=label)
        ax[i,0].set(xlim=(-550,550),ylim=(-60,4),ylabel=f'd = {n}   [dB]')
        iq=d['iq'][14:339,2:22].ravel()
        ax[i,1].scatter(iq.real,iq.imag,s=.3,alpha=.55)
        ax[i,1].axhline(0,color='0.35',lw=.6)
        ax[i,1].axvline(0,color='0.35',lw=.6)
        ax[i,1].set(xlim=(-2.7,2.7),ylim=(-2.7,2.7),aspect='equal',ylabel='Q')
    ax[0,0].legend(fontsize=7,loc='lower center')
    ax[0,0].set_title('Widma względne')
    ax[0,1].set_title('Próbki przed decyzją')
    ax[1,0].set_xlabel('Częstotliwość [kHz]')
    ax[1,1].set_xlabel('I')
    save(fig,4,'users')
    table(4,'ber','delay walsh_rho effective_rho windows rejected errors bits BER fixed_errors fixed_bits fixed_BER',summary)
    print(summary)


def third():
    with (OUT/'zad3/control.csv').open() as fp:
        rows=list(csv.DictReader(fp))
    assert len(rows)==16
    for row in rows:
        r={k:float(v) for k,v in row.items()}
        assert np.isclose(r['errors']/r['bits'],r['BER'])
        assert np.isclose(r['lost']/r['frames'],r['FER'])
        assert np.isclose(r['signal_dB']-r['interference_dB'],r['sir_dB'])
        assert r['bits']==650*(r['frames']-r['lost'])


if __name__=='__main__':
    fourth()
    third()
