"""Third wave: fresh hero types, extra partitions/reading alcoves on eligible actual shells."""
import architecture_publique_batch as B
import interieurs_001_batch_tronc as T1
from architecture_publique_assets_v3 import hero3
from charpente_logis import mur
from math import pi

class TroncDecor:
    def __init__(self,t,index):self.t=t;self.index=index
    def __getattr__(self,k):return getattr(self.t,k)
    def coque_batch(self,d,*a,**kw):
        self.t.coque_batch(d,*a,**kw)
        # Distinct half-height dividers, not compulsory full partitions. Only real feasible rectangles,
        # leave protected arrivals and stair landings; route must still be found by the unmodified solver.
        for lev,y in enumerate(self.t.LEVELS):
            if (self.index+lev)%3==0:continue
            ww=min(2.40,max(1.55,self.t.W*.15));ang=0 if (self.index+lev)%2 else pi/2
            x=self.t.CX+(-1 if (self.index+lev)%2 else 1)*self.t.W*.25;z=-self.t.D*.50
            protected=[(0.,-1.6,0.)]
            for i,(p,q,zz,w) in enumerate(self.t.VOLS):
                sig=1 if q>p else -1;protected.extend([(p-.72*sig,zz,self.t.LEVELS[i]),(q+.72*sig,zz,self.t.LEVELS[i+1])])
            w,dep=(ww,.22) if ang==0 else (.22,ww)
            if self.t.emprise_libre(d,x,z,y,w,dep,1.37,margin=.15,protected=protected):
                mur(d,x,z,ww,1.35+.08*(self.index%3),y=y,a=ang,ep=.19,ton=a[0][lev%len(a[0])],bois=a[1],lambris=.67,cloison=True,lisse=True)

def construire(row,profile,index,extension=False,dividers=True):
    oldhero,oldtronc=B.hero,B.T
    if extension:
        import interieurs_001_batch_tronc_v2 as T2
        t=T2
    else:t=T1
    B.T=TroncDecor(t,index) if dividers else t;B.hero=hero3
    try:return B.construire(row,profile,index+60)
    finally:B.hero=oldhero;B.T=oldtronc
lancer=B.lancer
