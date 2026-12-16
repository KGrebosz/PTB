"""Compare synthetic IQ trials with the actual payload and ASCII converter."""
from pomiary import np, plt, load, save, table

def decode(bits):
    return bits.reshape(-1,7) @ (2**np.arange(6,-1,-1))

def check(df,v):
    d=load(f'data{df}_{v}')
    ref=d['ref'].astype(int)
    ok=d['v103_3'].astype(bool)
    assert np.allclose(np.diff(d['time']),.20328)
    rows=[]
    errors=[]
    for j,t in enumerate(d['time']):
        lag=int(d['v103_2'][j])
        err=phase=ascii_errors=''
        if ok[j]:
            bits=d['v165_1'][j].astype(int)
            chars=d['v184_1'][j].astype(int)
            assert np.array_equal(decode(bits),chars)
            err=np.count_nonzero(bits!=ref)
            ascii_errors=np.count_nonzero(chars!=decode(ref))
            assert (err==0)==(ascii_errors==0)
            phase=d['v193_1'][j]
            errors.append(err)
        rows.append([t,lag,int(ok[j]),phase,err,ascii_errors])
    table(5,f'frames_{df}_{v}','time_s lag_symbols valid phase_rad bit_errors ascii_errors',rows)
    summary=[df,v,len(ok),len(errors),errors.count(0),sum(errors),700*len(errors)]
    print(summary, [r[1:] for r in rows if r[2]][:2],flush=True)
    if df==37:
        before=d['stage48']
        after=before if v==3 else d['stage47']
        for ax,x in zip(axes[v-1],[before,after,d['stage56']]):
            x=x[10000:170000:7] if ax!=axes[v-1,2] else x[1000:17000]
            ax.scatter(x.real,x.imag,s=.6,alpha=.32,rasterized=True,color='#075d78')
            ax.set_aspect('equal')
            ax.axhline(0,color='gray',lw=.45)
            ax.axvline(0,color='gray',lw=.45)
            lim=2 if ax!=axes[v-1,2] else 14
            ax.set(xlim=(-lim,lim),ylim=(-lim,lim))
    return summary

if __name__=='__main__':
    fig,axes=plt.subplots(3,3,figsize=(6.3,5.25),layout='constrained')
    results=[check(df,v) for df in [0,37,350] for v in [1,2,3]]
    table(5,'offline','offset_Hz variant windows valid exact errors bits',results)
    for ax,title in zip(axes[0],['Po synchronizacji czasu','Za torem nośnej','Po skupieniu']):
        ax.set_title(title,fontsize=9)
    for ax,title in zip(axes[:,0],['Pełny tor','Bez korekcji zgrubnej','Bez pętli nośnej']):
        ax.set_ylabel(title)
    for ax in axes[-1]: ax.set_xlabel('I')
    plt.rcParams['savefig.dpi']=350
    save(fig,5,'receiver')
