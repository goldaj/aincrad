"""Sixth wave, new staged supports and top-floor living arrangement."""
import architecture_publique_batch as B
import interieurs_001_batch_tronc as T1
from architecture_publique_assets_v6 import hero6
from architecture_publique_assets import lit_simple
from architecture_publique_layout_top_v2 import _construire
from architecture_publique_batch_v3 import TroncDecor

def construire(row,profile,index,extension=False,dividers=True):
    oldhero,oldtronc=B.hero,B.T
    if extension:
        import interieurs_001_batch_tronc_v2 as T2
        t=T2
    else:t=T1
    T=TroncDecor(t,index+11) if dividers and profile[12] in ('galerie','atelier','cabinet')else t
    B.T=T;B.hero=hero6
    try:
        if int(row['storeys'])==3:return _construire(row,profile,index+150,2,T,hero6,lit_simple)
        return B.construire(row,profile,index+150)
    finally:B.hero=oldhero;B.T=oldtronc
lancer=B.lancer
