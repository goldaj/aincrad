"""Opt-in Logette adapter, six real facade variants. Wide straight stairs only.
Narrow shells are explicitly refused until a genuine folded stair and route is qualified.
No external shell modifications. V1/V2 Cite/Rue tronc modules remain unchanged.
"""
import math,re
from interieurs_001_batch_tronc import MaisonSpec as _Spec,Interieur,libre_station,emprise_libre,station_proche,poser_auto,chemin
import interieurs_001_batch_tronc as T
import interieurs_001_batch_tronc_v2 as V

class MaisonSpec(_Spec):
    @classmethod
    def from_row(cls,r):
        n=lambda k:float(r[k]);s=cls(r['origin'],int(r['entrance_id']),r['model'],n('sx'),n('sy'),n('sz'),n('shell_width'),n('shell_depth'),n('ground_storey_height'),n('upper_storey_height'),int(r['storeys']),n('door_width'),n('door_height'),n('door_local_x'),(n('threshold_x'),n('threshold_z')),(n('outward_x'),n('outward_z')))
        if not re.fullmatch(r'Logette[0-5]',s.model):raise ValueError('Explicit Logette model required')
        i=int(s.model[-1]); expected=3 if i in (0,2,3,4) else 2
        if s.count!=expected or not all(math.isfinite(x)and x>0 for x in [s.w,s.d,s.sx,s.sy,s.sz,s.ground,s.upper,s.dw,s.dh])or abs(sum(x*x for x in s.dehors)-1)>1e-4:raise ValueError('Invalid Logette dimensions')
        source_door=(-3.007,0,3.007)[(1,0,2,1,1,2)[i]]*s.sx
        if abs(source_door-s.door_x)>1e-5:raise ValueError('Logette door local position mismatch')
        return s


def __getattr__(name):return getattr(T,name)


def configurer_coque(s,seed,colors,bois,layout='atelier'):
    # V2 permits only explicit 32° bound and true treads/landing constraints.
    return V.configurer_coque(s,seed,colors,bois,layout)


def fenetres_logette(level,side):
    # Exact exterior bati_logettes.atelier facade columns and positions.
    v=int(T.MODEL[-1]);door=(1,0,2,1,1,2)[v];scale=T.SX if side%2==0 else T.SZ;cols=(-3.007,0.,3.007)if side%2==0 else (-1.566,1.566)
    width=1.235*scale;h=1.59*T.SY;y=2.013*T.SY if level==0 else (2.31+level*3.287)*T.SY-T.LEVELS[level];result=[]
    for i,c in enumerate(cols):
        u=-c*scale if side%2==0 else c*scale
        if side==0 and level==0 and i==door:
            if abs(u-T.CX)>1e-5:raise ValueError('Logette door mismatch')
            result.append(T.huis(u,T.DW,T.DH,ferme=True,modele='PorteLocale',couleur=T.BOIS_FENETRE));continue
        result.append(T.BaieLocale(u,width,y,h,'depoli',f'Logette{level}{side}{i}',T.BOIS_FENETRE))
    return result


def coque_batch(d,*args,**kwargs):
    orig=T.fenetres_batch;T.fenetres_batch=fenetres_logette
    try:return V.coque_batch(d,*args,**kwargs)
    finally:T.fenetres_batch=orig
