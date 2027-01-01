"""Prospective lamp attachment to compensate measured underside offsets.
Add only solid central collar, no light, route, or collider mutation."""
from maillage import FER
from mobilier_interieur import FER_NOIR

def lamp_post(m):
    m.fut((0,.709,0),(0,.744,0),.025,.025,FER_NOIR,FER,10,cap=True)

def decorate_lamp_support(d):
    lot=d.lot('Suspensions','Lumières');out=[]
    for px,y,pz,*_ in d.plan['lumieres']:
        # Existing light is at suspension haut-.239, cap top light_y+.720.
        with lot.repere(px,y,pz):lamp_post(lot)
        out.append({'light_xyz':[px,y,pz],'bottom_offset_m':.709,'top_offset_m':.744,'radius_m':.025,'cap_overlap_m':.011})
    return out
