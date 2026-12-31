"""Fourth catalogue: genuinely different object support structures and arrangements."""
from math import sin,cos,pi,tau
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,VITRE,PATE,FRUIT,melange
from architecture_publique_assets import wood_table,scenic_object
from architecture_publique_assets_v2 import _panel

FORMS={
 'navires_reliefs':('aile',3,4,0),'jetons_cabinets':('console',4,3,0),'enigmes_treillis':('trellis',3,4,1),'bouquets_lisses':('balcony',3,4,0),
 'lecture_double':('aile',2,3,1),'sculptures_deck':('canopy',3,3,0),'jardins_planches':('trellis',3,5,0),'puzzles_cabanes':('islands',3,3,1),
 'pierres_arbores':('canopy',4,4,1),'cartes_table_aile':('aile',3,2,2),'livres_jardin_console':('console',3,5,1),'theatre_boite':('balcony',2,3,1),
 'promenade_ponts':('aile',4,2,3),'motifs_octogonaux':('hex',4,4,0),'objets_roues':('hex',3,5,1),'images_soutiens':('trellis',4,3,2),
 'objets_compartiments':('console',4,4,2),'reunion_bancs':('islands',4,2,0),'vases_ceinture':('balcony',4,2,2),'memoire_cadres':('trellis',3,3,3),
 'clefs_raccords':('trellis',4,4,4),'jardin_niveaux':('canopy',4,3,2),'epices_demi_lune':('hex',3,4,2),'ombres_doubles':('balcony',2,4,3),
 'epices_tiroirs':('console',5,3,3),'couleurs_hexagones':('hex',5,3,3),'lecteurs_ilots':('islands',3,4,2),'atlas_bois_deck':('aile',4,3,4),
 'crochets_panneaux':('canopy',3,5,3),'nappes_etales':('balcony',3,5,4)}


def hero4(m,profile,index,w,de,col):
 typ=profile[3];what=profile[4];second=profile[6];n,mid,accent,cream,shadow=col;family,nx,nz,var=FORMS[typ]
 if family=='trellis':
  h=1.84+var*.065;back=-de*.27
  for x in (-w*.43,w*.43):
   m.taille_douce((x,.065,0),(.18,.13,de*.84),mid,BOIS,coupe=.022);m.poutre((x,.10,back),(x,h,back),.11,n,BOIS)
  for i in range(nx):
   xx=(i-(nx-1)/2)*w*.77/nx
   m.poutre((xx,.19,back),(xx+(i%2-.5)*.045,h-.1,back),.045,shadow,BOIS)
  for j in range(nz):
   y=.26+j*(h-.32)/nz;m.poutre((-w*.43,y,back),(w*.43,y,back),.052,n,BOIS)
   for i in range(nx):
    xx=(i-(nx-1)/2)*w*.74/nx
    # Alternating apertures produce visibly different grids and true support frames.
    if (i+j+var)%3==0: _panel(m,xx,y+.12,back+.04,w*.62/nx,.22,col,(i+j)%3)
    else:
     m.taille_douce((xx,y+.05,back+.19),(w*.62/nx,.10,de*.49),mid,BOIS,coupe=.013)
     scenic_object(m,what,xx,y+.099,back+.19,index+i+j,col)
  return
 if family=='console':
  h=1.78+.07*var
  for x in (-w*.44,w*.44):
   m.taille_douce((x,.08,0),(.14,.16,de*.8),mid,BOIS,coupe=.018);m.poutre((x,.09,-de*.34),(x,h,-de*.34),.085,n,BOIS)
  m.taille_douce((0,.17,0),(w,.18,de*.84),mid,BOIS,coupe=.022)
  for j in range(nz):
   y=.41+j*(h-.51)/nz;dd=de*(.87-.12*(j%2));m.taille_douce((0,y,-.04),(w*.92,.09,dd),mid,BOIS,coupe=.02)
   for i in range(nx):
    x=(i-(nx-1)/2)*w*.79/nx
    if (i+j+var)%2:scenic_object(m,what,x,y+.044,-.035,index+i+j,col)
    else:
     m.taille_douce((x,y+.12,-.05),(w*.61/nx,.15,dd*.76),accent,BOIS,coupe=.014)
     m.fut((x,y+.12,dd*.34),(x,y+.12,dd*.44),.022,.025,mid,LAITON,8)
  return
 if family=='canopy':
  h=1.66+.10*var
  # Four-sided open cabinet with staggered beam and roof, not a flat shelf.
  for x in (-w*.44,w*.44):
   for z in (-de*.31,de*.31):m.poutre((x,-.01,z),(x,h,z),.086,n,BOIS)
  m.taille_douce((0,h-.05,0),(w,.10,de*.9),mid,BOIS,coupe=.026)
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.75/nx;y=.34+.18*((i+var)%3)
   m.taille_douce((x,y/2,0),(w*.59/nx,y,de*.72),shadow,BOIS,coupe=.024);m.taille_douce((x,y,0),(w*.65/nx,.075,de*.76),mid,BOIS,coupe=.018)
   for j in range(nz):scenic_object(m,what,x,y+.037,(j-(nz-1)/2)*de*.63/nz,index+i+j,col)
  for j in range(var%3+1):
   z=(j-var%3/2)*de*.22;m.poutre((-w*.43,h-.24,z),(w*.43,h-.24,z),.055,accent,BOIS)
  return
 if family=='balcony':
  # Low platform and tall rear railing with attached upper platform, mini stage/shelves.
  h=1.72+.05*var
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.82/nx;ww=w*.78/nx;y=.30+.12*(j%2)
   m.taille_douce((x,y/2,.10),(ww,y,de*.69),mid,BOIS,coupe=.024)
   for s in (-1,1):m.poutre((x+s*ww*.43,y,-de*.26),(x+s*ww*.43,h,-de*.26),.072,n,BOIS)
   m.taille_douce((x,h-.08,-de*.20),(ww,.16,de*.34),mid,BOIS,coupe=.018)
   for i in range(nz):
    y2=y+.06+i*(h-y-.25)/nz;_panel(m,x,y2,-de*.23,ww*.75,.18,col,(i+var)%3)
   scenic_object(m,what,x,y,.10,index+j,col)
  return
 if family=='hex':
  r=min(w,de)*.45;hh=.83
  tour(m,(0,0,0),[(0,r*.58),(.07,r*.58),(.14,r*.25),(hh-.18,r*.25),(hh-.10,r*.37),(hh-.04,r*.64)],n,BOIS,6+2*var,boucher=True)
  for j in range(nx):
   a=tau*j/nx; x=r*.54*cos(a);z=r*.54*sin(a)
   with m.repere(x,0,z,a):
    m.taille_douce((0,hh,0),(r*.74,.105,r*.72),mid,BOIS,coupe=.03)
    for i in range(nz):scenic_object(m,what,(i-(nz-1)/2)*r*.58/nz,hh+.052,0,index+i+j,col)
  m.fut((0,hh-.04,0),(0,hh+.12,0),r*.19,r*.15,shadow,BOIS,8);scenic_object(m,second,0,hh+.12,0,index,col);return
 if family=='islands':
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.76/nx;ww=w*.68/nx;hh=.72+.055*((i+var)%3);z=(i%2-.5)*de*.19
   for s in (-1,1):m.taille_douce((x+s*ww*.31,hh/2,z),(.11,hh,de*.5),n,BOIS,coupe=.025)
   m.taille_douce((x,hh,z),(ww,.13,de*.69),mid,BOIS,coupe=.028)
   for j in range(nz):scenic_object(m,what,x,hh+.064,z+(j-(nz-1)/2)*de*.52/nz,index+i+j,col)
  return
 # Asymmetrical wing tables, with a height step and a side rail/drawers.
 hh=.78+.03*var;wood_table(m,w,de,hh,col,index,'table')
 for i in range(nx):
  x=(i-(nx-1)/2)*w*.82/nx;ww=w*.75/nx;zz=(i-(nx-1)/2)*de*.11;ht=.056+.039*((i+var)%3)
  m.taille_douce((x,hh+ht/2,zz),(ww,ht,de*.58),shadow if i%2 else mid,BOIS,coupe=.02)
  m.taille_douce((x,hh+ht+.04,zz-de*.27),(ww,.08,.07),accent,BOIS,coupe=.012)
  for j in range(nz):scenic_object(m,what,x,hh+ht,zz+(j-(nz-1)/2)*de*.47/nz,index+i+j,col)
