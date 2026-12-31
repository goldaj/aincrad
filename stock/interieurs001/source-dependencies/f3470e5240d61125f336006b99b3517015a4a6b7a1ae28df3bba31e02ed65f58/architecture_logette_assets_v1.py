"""Compact craft furniture for the original Logette family, separate from city civic stock."""
from math import sin,cos,pi,tau
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,VITRE,PATE,FRUIT,melange
from architecture_publique_assets import wood_table,scenic_object
from architecture_publique_assets_v2 import _panel

FORMS={'pochettes_carnet': ['work', 3, 4, 0], 'rideaux_attaches': ['rack', 4, 3, 1], 'cuilleres': ['work', 4, 3, 2], 'paniers_repas': ['tier', 3, 4, 3], 'marque_pages': ['rack', 3, 5, 4], 'coupelles_encre': ['tier', 4, 3, 0], 'galons_coussin': ['work', 3, 5, 1], 'boites_souvenirs': ['cabinet', 4, 3, 2], 'caches_pots': ['tier', 3, 5, 3], 'croquis_tissu': ['work', 2, 5, 4], 'rondelles': ['cabinet', 5, 3, 0], 'etuis_boussole': ['work', 4, 4, 1], 'paniers_plantes': ['rack', 4, 4, 2], 'broches_etoffe': ['cabinet', 4, 4, 3], 'coupelles_table': ['tier', 5, 3, 4], 'rubans_livres': ['rack', 5, 3, 0], 'mini_fenetres': ['work', 3, 3, 1], 'etiquettes_pots': ['cabinet', 3, 5, 2], 'tissus_voyage': ['rack', 3, 4, 3], 'porte_lanternes': ['tier', 3, 3, 4], 'coffrets_jeu': ['work', 3, 4, 0], 'bouquets_argile': ['tier', 4, 4, 1], 'cahiers_motifs': ['cabinet', 3, 4, 2], 'bols_serviettes': ['rack', 4, 5, 3], 'figurines_motifs': ['work', 5, 3, 4], 'galets_etui': ['cabinet', 5, 4, 0], 'cadres_cartes': ['rack', 5, 4, 1], 'fruits_seches': ['tier', 5, 4, 2], 'garnitures_chaises': ['work', 4, 5, 3], 'scenes_bois': ['cabinet', 4, 5, 4]}

def hero_logette(m,profile,index,w,de,col):
 fam,nx,nz,var=FORMS[profile[3]];what=profile[4];second=profile[6];n,mid,accent,cream,shadow=col
 if fam=='rack':
  h=1.65+.08*var
  for x in (-w*.43,w*.43):
   m.taille_douce((x,.065,0),(.13,.13,de*.79),mid,BOIS,coupe=.016);m.poutre((x,.09,-de*.28),(x,h,-de*.28),.08,n,BOIS)
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.77/nx
   for j in range(nz):
    yy=.23+j*(h-.2)/nz;mw=w*.65/nx
    m.poutre((x,yy,-de*.28),(x,yy,de*.18),.043,n,BOIS)
    m.taille_douce((x,yy+.045,0),(mw,.09,de*.76),mid,BOIS,coupe=.012)
    if (i+j+var)%3==0:_panel(m,x,yy+.16,-de*.17,mw*.82,.20,col,(j+var)%3)
    else:scenic_object(m,what,x,yy+.09,0,index+i+j,col)
  m.taille_douce((0,h-.05,-de*.13),(w,.10,de*.44),accent,BOIS,coupe=.012);return
 if fam=='cabinet':
  h=1.45+.07*var
  for x in (-w*.44,w*.44):m.poutre((x,-.01,-de*.24),(x,h,-de*.24),.09,n,BOIS)
  m.taille_douce((0,.085,0),(w,.17,de*.80),mid,BOIS,coupe=.021)
  for j in range(nz):
   y=.23+j*(h-.23)/nz;ww=w*.88;dd=de*(.8-.08*(j%2));m.taille_douce((0,y,0),(ww,.082,dd),mid,BOIS,coupe=.016)
   for i in range(nx):
    x=(i-(nx-1)/2)*ww*.80/nx
    if (i+j+var)%3==0:
     m.taille_douce((x,y+.10,0),(ww*.61/nx,.12,dd*.75),accent,BOIS,coupe=.014);m.fut((x,y+.10,dd*.39),(x,y+.10,dd*.46),.018,.024,mid,LAITON,8)
    else:scenic_object(m,what,x,y+.040,0,index+i+j,col)
  m.taille_douce((0,h-.045,0),(w,.09,de*.85),shadow,BOIS,coupe=.016);return
 if fam=='tier':
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.74/nx;mw=w*.65/nx;y=.45+.16*((j+var)%3);z=(j%2-.5)*de*.21
   for s in (-1,1):m.poutre((x+s*mw*.32,-.01,z),(x+s*mw*.32,y,z),.096,n,BOIS)
   m.taille_douce((x,y,z),(mw,.10,de*.71),mid,BOIS,coupe=.023)
   for i in range(nz):scenic_object(m,what,x,y+.049,z+(i-(nz-1)/2)*de*.58/nz,index+i+j,col)
  return
 h=.78+var*.025;wood_table(m,w,de,h,col,index,'table')
 for i in range(nx):
  x=(i-(nx-1)/2)*w*.78/nx;mw=w*.73/nx;ht=.044+.019*((i+var)%3);m.taille_douce((x,h+ht/2,0),(mw,ht,de*.76),shadow if i%2 else mid,BOIS,coupe=.016)
  for j in range(nz):scenic_object(m,what if (i+j)%3 else second,x,h+ht,(j-(nz-1)/2)*de*.61/nz,index+i+j,col)
