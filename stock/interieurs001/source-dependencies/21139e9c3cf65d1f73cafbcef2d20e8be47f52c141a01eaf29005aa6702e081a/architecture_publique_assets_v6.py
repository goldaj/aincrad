"""Sixth catalogue: diagonally arranged work decks, nested displays, and support frames."""
from math import sin,cos,pi,tau
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,VITRE,PATE,FRUIT,melange
from architecture_publique_assets import wood_table,scenic_object
from architecture_publique_assets_v2 import _panel

FORMS={'relais_cartables': ['display', 3, 4, 0], 'botanique_album': ['deck', 3, 5, 1], 'bois_jeu': ['trapeze', 4, 3, 2], 'lanternes_salon': ['columns', 3, 4, 3], 'boites_atelier': ['comb', 5, 3, 4], 'cartes_figuratives': ['trapeze', 3, 4, 0], 'plats_voyage': ['deck', 4, 3, 1], 'contes_rue': ['canopy', 3, 3, 2], 'plumes_cabinet': ['comb', 4, 4, 3], 'itineraire_desk': ['trapeze', 3, 5, 4], 'toits_display': ['display', 4, 3, 0], 'noeuds_jeu': ['comb', 3, 5, 1], 'papiers_atelier': ['deck', 4, 4, 2], 'galets_gradin': ['columns', 4, 3, 3], 'petits_plats': ['display', 3, 4, 4], 'jardin_motifs': ['canopy', 4, 3, 0], 'cordons_collection': ['comb', 4, 5, 1], 'reve_cahiers': ['trapeze', 4, 4, 2], 'etuis_cercle': ['display', 5, 3, 3], 'jeux_preparation': ['deck', 3, 5, 4], 'lecture_petits_groupes': ['canopy', 2, 5, 0], 'lanternes_table': ['columns', 5, 3, 1], 'cartes_recits': ['canopy', 3, 5, 2], 'cuivre_motifs': ['comb', 5, 4, 3], 'mini_jardins': ['deck', 5, 3, 4], 'vases_collection': ['columns', 3, 5, 0], 'recits_village': ['canopy', 4, 4, 1], 'dessin_soir': ['trapeze', 5, 3, 2], 'coffrets_voyage': ['display', 4, 5, 3], 'formes_amis': ['deck', 5, 4, 4]}

def hero6(m,profile,index,w,de,col):
 fam,nx,nz,var=FORMS[profile[3]];what=profile[4];second=profile[6];n,mid,accent,cream,shadow=col
 if fam=='display':
  # A sequence of independent stepped frames with two-sided end cap supports.
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.83/nx;mw=w*.75/nx;height=1.28+.18*((i+var)%3);z=(i%2-.5)*de*.21
   for s in (-1,1):
    m.taille_douce((x+s*mw*.39,.075,z),(.13,.15,de*.63),mid,BOIS,coupe=.012);m.poutre((x+s*mw*.39,.10,z-de*.18),(x+s*mw*.39,height,z-de*.18),.07,n,BOIS)
   for j in range(nz):
    yy=.20+j*(height-.15)/nz;m.taille_douce((x,yy,z),(mw,.075,de*.60),mid,BOIS,coupe=.017);scenic_object(m,what,x,yy+.037,z,index+i+j,col)
   m.poutre((x-mw*.38,.10,z-de*.18),(x+mw*.38,height,z-de*.18),.047,shadow,BOIS)
  return
 if fam=='comb':
  h=1.64+.07*var
  for x in (-w*.45,w*.45):m.poutre((x,-.01,-de*.24),(x,h,-de*.24),.10,n,BOIS)
  m.taille_douce((0,.085,0),(w,.17,de*.78),mid,BOIS,coupe=.024);m.taille_douce((0,h-.06,-de*.13),(w,.12,de*.40),mid,BOIS,coupe=.016)
  for i in range(nx):
   xx=(i-(nx-1)/2)*w*.79/nx;m.poutre((xx,.17,-de*.24),(xx,h-.12,-de*.24),.059,n,BOIS)
   for j in range(nz):
    y=.28+j*(h-.26)/nz
    if (i+j+var)%3==0:_panel(m,xx,y,-de*.17,w*.70/nx,.19,col,(j+var)%3)
    else:
     m.poutre((xx,y,-de*.24),(xx,y,de*.17),.045,mid,BOIS);m.taille_douce((xx,y+.05,.03),(w*.63/nx,.10,de*.51),mid,BOIS,coupe=.013);scenic_object(m,what,xx,y+.099,.03,index+i+j,col)
  return
 if fam=='canopy':
  h=1.7+.05*var
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.80/nx;mw=w*.73/nx
   m.taille_douce((x,.15,0),(mw,.30,de*.73),mid,BOIS,coupe=.023)
   for s in (-1,1):m.poutre((x+s*mw*.43,.30,-de*.27),(x+s*mw*.43,h,-de*.27),.075,n,BOIS)
   m.taille_douce((x,h-.06,-de*.14),(mw,.12,de*.47),accent,BOIS,coupe=.016)
   for i in range(nz):
    z=(i-(nz-1)/2)*de*.61/nz;scenic_object(m,what,x,.299,z,index+i+j,col)
   _panel(m,x,1.04,-de*.21,mw*.82,.83,col,j%4)
  return
 if fam=='columns':
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.78/nx;r=min(w*.36/nx,de*.28);h=.54+.14*((j+var)%nz);z=(j%2-.5)*de*.28
   tour(m,(x,0,z),[(0,r),(.07,r*.97),(.13,r*.62),(h-.11,r*.69),(h-.06,r*.92),(h,r*.89)],mid,BOIS,7+j%3*2,boucher=True,nuance=.025)
   # Distinct rim profile and inset tray top.
   tour(m,(x,h-.003,z),[(0,r*.88),(.035,r*.89),(.04,r*.77),(.003,r*.70)],accent,BOIS,12,boucher=False)
   scenic_object(m,what,x,h+.003,z,index+j,col)
  return
 h=.78+.027*var
 if fam=='trapeze':
  for s in (-1,1):
   x=s*w*.29;ww=w*.42;z=s*.07*de
   with m.repere(x,0,z,s*(.14+.025*var)):
    wood_table(m,ww,de*.79,h,col,index+s,'table')
    for i in range(nz):scenic_object(m,what,0,h,(i-(nz-1)/2)*de*.60/nz,index+i,col)
  return
 wood_table(m,w,de,h,col,index,'table')
 # Stepped asymmetric decks separated by small gutters; each physical object grounded on tray.
 for i in range(nx):
  x=(i-(nx-1)/2)*w*.79/nx;mw=w*.73/nx;z=(i%2-.5)*de*.16;ht=.045+.027*((i+var)%3)
  m.taille_douce((x,h+ht/2,z),(mw,ht,de*.70),shadow,BOIS,coupe=.017)
  for j in range(nz):scenic_object(m,what if (i+j+var)%4 else second,x,h+ht,z+(j-(nz-1)/2)*de*.60/nz,index+i+j,col)
