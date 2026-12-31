"""Wave 2 public life catalogue. Reuse earlier placement without altering V1."""
import architecture_publique_batch as B
import interieurs_001_batch_tronc as T1
from architecture_publique_assets_v2 import hero2

def construire(row,profile,index,extension=False):
    oldhero,oldtronc=B.hero,B.T
    if extension:
        import interieurs_001_batch_tronc_v2 as T2
        B.T=T2
    else:B.T=T1
    B.hero=hero2
    try:return B.construire(row,profile,index+30)
    finally:B.hero=oldhero;B.T=oldtronc

lancer=B.lancer
