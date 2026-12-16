"""Crops of Simulink printouts and the control table for the report."""
import csv
import pymupdf
from pomiary import LOG,OUT,load,spec,table,np


def diagrams():
    for k, rect in [(2,(506,385,1098,538)),(5,(7,414,500,531))]:
        with pymupdf.open(LOG/f'diagram{k}.pdf') as src:
            page=src[0]
            clip=pymupdf.Rect(rect)*(page.rect.width/(1100 if k==2 else 1200))
            with pymupdf.open() as dst:
                p=dst.new_page(width=clip.width,height=clip.height)
                p.insert_image(p.rect,pixmap=page.get_pixmap(clip=clip,dpi=450))
                dst.save(OUT/f'zad{k}/tor.pdf',garbage=4,deflate=True)


def controls():
    with (OUT/'zad3/control.csv').open() as fp:
        rows=list(csv.DictReader(fp))
    assert len(rows)==16
    with (OUT/'zad3/control.tex').open('w',encoding='utf8') as fp:
        for a,b in zip(rows[:8],rows[8:]):
            assert a['gain']==b['gain']
            cells=[f"{float(a['gain']):.1f}"]
            for row in [a,b]:
                cells.extend([f"{float(row['sir_dB']):.3f}",f"{float(row['BER']):.4f}",
                              f"{float(row['FER']):.4f}",row['lost']])
            print(' & '.join('$'+s.replace('.','{,}')+'$' for s in cells)+r' \\',file=fp)
    d=load('walsh')
    assert np.allclose(d['c'].ravel('F')[:8],[1,-1]*4)
    f,p=spec(d['x'],300)
    peaks=[]
    for sign in (-1,1):
        ids=np.where((sign*f>100)&(sign*f<200))[0]
        peaks.append(f[ids[p[ids].argmax()]])
    print('Walsh peaks',peaks)
    table(1,'walsh','index length chips_per_frame left_kHz right_kHz',[[7,8,len(d['c']),*peaks]])


if __name__=='__main__':
    diagrams()
    controls()
