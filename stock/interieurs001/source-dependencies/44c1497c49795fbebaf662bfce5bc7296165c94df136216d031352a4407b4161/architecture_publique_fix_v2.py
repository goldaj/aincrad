"""Targeted prospective corrections for two wave2 held recipes; all earlier modules unchanged."""
import architecture_publique_batch as B
from architecture_publique_assets_v2 import hero2,_panel
from architecture_publique_assets import scenic_object,lit_simple
from maillage import BOIS,FER
import interieurs_001_batch_tronc as T1
import interieurs_001_batch_tronc_v2 as T2

def vestiaire(m,profile,index,w,de,col):
    n,mid,accent,cream,shadow=col;h=2.0
    for x in (-w*.45,w*.45):
        for z in (-de*.34,de*.34):m.poutre((x,-.011,z),(x,h-.04,z),.094,n,BOIS)
    m.taille_douce((0,.091,0),(w,.18,de*.92),mid,BOIS,coupe=.022)
    m.taille_douce((0,h-.05,0),(w,.10,de*.94),mid,BOIS,coupe=.025)
    for j in range(3):
        xx=(j-1)*w*.77/3;m.poutre((xx,.18,-de*.32),(xx,h-.08,-de*.32),.072,n,BOIS)
        for i in range(3):_panel(m,xx,.43+i*(h-.55)/3,-de*.18,w*.66/3,.28,col,i%3)
        # One physical bag on the base, not repeated at the same pose for every panel.
        scenic_object(m,'sacs',xx,.181,.05,index+j,col)
        m.poutre((xx,.18,-de*.32),(xx,h-.08,de*.22),.048,shadow,BOIS)

def construire(row,profile,index,correction):
    h,l,t=B.hero,B.lit_simple,B.T
    if correction=='vestiaire-double':B.hero=vestiaire;B.T=T1
    elif correction=='compact-single-bed':
        B.hero=hero2;B.T=T2
        B.lit_simple=lambda m,w,p,c,g:lit_simple(m,min(w,1.00),min(p,1.90),c,g)
    else:raise ValueError(correction)
    try:return B.construire(row,profile,index+30)
    finally:B.hero=h;B.lit_simple=l;B.T=t
lancer=B.lancer
