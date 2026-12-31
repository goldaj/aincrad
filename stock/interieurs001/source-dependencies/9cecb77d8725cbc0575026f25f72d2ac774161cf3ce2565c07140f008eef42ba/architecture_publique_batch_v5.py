"""Wave5 civil life and community roles; reuse shared exact placement and top-floor layout."""
import architecture_publique_batch as B
import interieurs_001_batch_tronc as T1
from architecture_publique_assets_v5 import hero5
from architecture_publique_assets import lit_simple
from architecture_publique_layout_top_v2 import _construire
from architecture_publique_batch_v3 import TroncDecor

def construire(row,profile,index,extension=False,dividers=True):
    oldhero,oldtronc=B.hero,B.T
    if extension:
        import interieurs_001_batch_tronc_v2 as T2
        t=T2
    else:t=T1
    # Public living halls are more often open, remaining lofts use a real half-height division if space admits.
    T=TroncDecor(t,index+7) if dividers and profile[12] in ('galerie','atelier','cabinet') else t
    B.T=T;B.hero=hero5
    try:
        if int(row['storeys'])==3:return _construire(row,profile,index+120,2,T,hero5,lit_simple)
        return B.construire(row,profile,index+120)
    finally:B.hero=oldhero;B.T=oldtronc
lancer=B.lancer
