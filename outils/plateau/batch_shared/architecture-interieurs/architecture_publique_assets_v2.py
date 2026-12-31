"""Second catalogue: new silhouettes for community life, study and storefront usage."""
from math import sin,cos,pi,tau
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,VITRE,PATE,FRUIT,melange
from architecture_publique_assets import wood_table,scenic_object,jar,book,open_leaf

# Explicit independent structural choices per role (not color-only variants).
FORMES={
 'gradin_pots':('tier',3,4,0),'table_rouleaux':('double',2,2,1),'jardin_table':('trough',3,3,2),'planche_aquarelle':('inclined',2,4,3),
 'albums_bureau':('inclined',3,3,0),'papier_suspendu':('hanging',2,5,0),'fournee_paniers':('tier',3,5,1),'labyrinthe_table':('inlay',3,3,0),
 'bols_etagere':('rack',4,3,0),'duo_scene':('stage',2,3,1),'calligraphie_travail':('inclined',2,3,1),'depot_livrets':('drawer',4,2,0),
 'epices_doseurs':('rack',4,4,1),'pain_ronde':('ring',3,4,0),'album_rayons':('rack',3,5,2),'fruit_trays':('tier',2,5,2),
 'empreintes_table':('inlay',4,4,1),'vestiaire_veille':('hanging',3,3,1),'pupitre_duo':('double',2,4,2),'table_figures':('inlay',5,4,2),
 'ferrures_panneau':('hanging',3,5,2),'carte_pliante':('inclined',3,2,2),'fruit_suspendu':('hanging',2,4,3),'carafes_vitrine':('rack',2,4,3),
 'relief_steles':('tier',4,3,3),'cabinet_memoire':('drawer',3,3,1),'rubans_metier':('hanging',4,3,4),'boucles_presentoir':('inclined',4,3,4),
 'pain_tresse':('trough',2,4,3),'cadrans_vertical':('ring',2,3,1)}


def _panel(m,x,y,z,w,h,col,pattern):
 n,mid,accent,cream,shadow=col;m.taille_douce((x,y,z),(w,h,.09),n,BOIS,coupe=.019)
 m.taille_douce((x,y,z+.046),(w*.89,h*.88,.04),cream,ÉTOFFE,coupe=.012)
 for i in range(pattern+3):
  a=-w*.32+i*w*.64/(pattern+2);m.courbe([(x+a,y-h*.31,z+.068),(x+a*.8,y+h*.06,z+.068),(x+a*.75,y+h*.30,z+.068)],.007,accent,BOIS,5)


def hero2(m,profile,index,w,de,col):
 typ=profile[3];what=profile[4];second=profile[6];n,mid,accent,cream,shadow=col
 family,nx,nz,variant=FORMES[typ];count=nx*nz
 if family in ('rack','drawer','hanging'):
  h=1.92+variant*.08
  # Width, bay and reinforcement varied structurally (rectangular/staggered hanging/diagonal/compartment).
  for x in (-w*.45,w*.45):
   for z in (-de*.34,de*.34):m.poutre((x,-.011,z),(x,h-.04,z),.086+variant*.008,n,BOIS)
  m.taille_douce((0,.091,0),(w,.18,de*.92),mid,BOIS,coupe=.022)
  m.taille_douce((0,h-.05,0),(w,.10,de*.94),mid,BOIS,coupe=.025)
  if family=='hanging':
   for j in range(nx):
    xx=(j-(nx-1)/2)*w*.77/nx
    # Each role uses physically framed hanging supports rather than identical shelving.
    m.poutre((xx,.18,-de*.32),(xx,h-.08,-de*.32),.072,n,BOIS)
    for i in range(nz):
     yy=.43+i*(h-.55)/nz
     if variant in (0,3):
      m.poutre((xx,yy+.23,-de*.30),(xx,yy+.23,.07),.045,mid,BOIS)
      m.poutre((xx,yy+.23,.07),(xx,yy+.07,.07),.025,n,FER)
      m.taille_douce((xx,yy,.07),(w*.59/nx,.13,de*.55),mid,BOIS,coupe=.018)
      scenic_object(m,what,xx,yy+.065,.07,index+i+j,col)
     elif variant==1:
      _panel(m,xx,yy,-de*.18,w*.66/nx,.28,col,i%3)
      if i%2==0:scenic_object(m,what,xx,.181,.05,index+j,col)
     elif variant==2:
      m.taille_douce((xx,yy,-de*.27),(w*.60/nx,.28,.10),shadow,BOIS,coupe=.015)
      scenic_object(m,what,xx,yy+.14,-de*.16,index+i+j,col)
     else:
      for q in range(3):m.courbe([(xx+(q-1)*.06,yy+.14,-de*.15),(xx+(q-1)*.06+.018,yy,.03),(xx+(q-1)*.06,yy-.12,0)],.017,accent,ÉTOFFE,8)
    m.poutre((xx,.18,-de*.32),(xx,h-.08,de*.22),.048,shadow,BOIS)
  elif family=='drawer':
   for j in range(nz):
    yy=.18+(j+.5)*(h-.28)/nz
    for i in range(nx):
     xx=(i-(nx-1)/2)*w*.84/nx;mw=w*.83/nx;mh=(h-.28)/nz
     m.taille_douce((xx,yy,-de*.08),(mw-.008,mh-.012,de*.72),shadow if (i+j)%2 else mid,BOIS,coupe=.012)
     m.taille_douce((xx,yy,de*.3),(mw*.90,mh*.82,.065),accent,BOIS,coupe=.017)
     m.fut((xx,yy,de*.336),(xx,yy,de*.397),.022,.028,mid,LAITON,8)
   for i in range(nx):scenic_object(m,what,(i-(nx-1)/2)*w*.70/nx,h,.02,index+i,col)
  else:
   for j in range(nz):
    yy=.23+j*(h-.35)/nz;m.taille_douce((0,yy,0),(w*.94,.082,de*.88),mid,BOIS,coupe=.018)
    for i in range(nx):
     xx=(i-(nx-1)/2)*w*.75/nx;scenic_object(m,what,xx,yy+.040,-de*.10,index+i+j,col)
     if variant==2 and j%2==0:m.taille_douce((xx+w*.39/nx,yy+.18,-de*.20),(.040,.28,de*.44),accent,BOIS,coupe=.007)
   if variant==3:
    for x in (-w*.43,w*.43):m.poutre((x,.2,de*.29),(x,h-.1,-de*.29),.052,n,BOIS)
  return
 if family=='tier':
  # Staggered tiered display with independent load-bearing deck(s).
  for j in range(nx):
   f=1-j*.15;z=(j-(nx-1)/2)*de*.63/max(nx-1,1);y=.49+j*.18; ww=w*f;depth=de*.74/nx
   for x in (-ww*.39,ww*.39):m.taille_douce((x,y/2,z),(.12,y,depth*.76),n,BOIS,coupe=.018)
   m.taille_douce((0,y,z),(ww,.11,depth),mid,BOIS,coupe=.028)
   for i in range(nz):scenic_object(m,what,(i-(nz-1)/2)*ww*.78/nz,y+.054,z,index+i+j,col)
  return
 if family=='stage':
  for j in range(2):
   x=(j-.5)*w*.53;m.taille_douce((x,.16,-de*.11),(w*.50,.32,de*.74),mid,BOIS,coupe=.029)
   _panel(m,x,.96,-de*.38,w*.42,1.22,col,j+variant)
   scenic_object(m,what,x,.32,.01,index+j,col)
  m.taille_douce((0,.075,de*.35),(w,.15,.13),accent,BOIS,coupe=.016);return
 if family=='ring':
  # Octagonal or radial pedestal assembled from spokes, perimeter not arbitrary table recolor.
  r=min(w,de)*.43;h=.78
  tour(m,(0,0,0),[(0,r*.58),(.08,r*.58),(.17,r*.28),(h-.12,r*.23),(h-.03,r*.44)],n,BOIS,8+variant*4,boucher=True)
  tour(m,(0,0,0),[(h-.1,r*.97),(h,r)],mid,BOIS,8+variant*4,boucher=True)
  for j in range(nz+2):
   a=tau*j/(nz+2);scenic_object(m,what,r*.58*cos(a),h,r*.58*sin(a),index+j,col)
  if variant:scenic_object(m,second,0,h,0,index,col)
  return
 # Remaining distinct table structures: split decks, inclined writing surface, trough with joinery, inlaid board.
 h=.78+(variant%3)*.035
 if family=='double':
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.51
   with m.repere(x,0,0):wood_table(m,w*.47,de*.87,h+j*.045,col,index+j,'table')
   for i in range(2):scenic_object(m,what,x,h+j*.045,(i-.5)*de*.38,index+i+j,col)
  return
 wood_table(m,w,de,h,col,index,'table')
 if family=='inclined':
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.76/nx;ww=w*.68/nx
   m.taille_douce((x,h+.07,-de*.13),(ww,.14,de*.54),shadow,BOIS,coupe=.018)
   m.poutre((x,h+.091,-de*.35),(x,h+.26,-de*.35),.052,n,BOIS)
   # Drawer or display edge is supported directly on the platform.
   scenic_object(m,what,x,h+.140,-de*.10,index+j,col)
   scenic_object(m,second,x,h,de*.28,index+j,col)
 elif family=='trough':
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.76/nx;ww=w*.69/nx;dd=de*.72
   m.taille_douce((x,h+.035,0),(ww,.070,dd),mid,BOIS,coupe=.017)
   for s in (-1,1):m.taille_douce((x+s*(ww/2-.025),h+.12,0),(.05,.17,dd),n,BOIS,coupe=.01);m.taille_douce((x,h+.12,s*(dd/2-.026)),(ww,.17,.052),n,BOIS,coupe=.011)
   for j in range(nz):scenic_object(m,what,x,h+.069,(j-(nz-1)/2)*dd*.72/nz,index+j+i,col)
 elif family=='inlay':
  ww=w*.78;dd=de*.71;m.taille_douce((0,h+.031,0),(ww,.062,dd),shadow,BOIS,coupe=.016)
  for i in range(nx):
   for j in range(nz):
    x=(i-(nx-1)/2)*ww*.87/nx;z=(j-(nz-1)/2)*dd*.86/nz
    m.bloc((x,h+.063,z),(ww*.86/nx,.006,dd*.85/nz),cream if (i+j+variant)%3==0 else accent,GRÈS)
    if (i+j+index)%3==0:scenic_object(m,what,x,h+.066,z,index+i+j,col)
  m.courbe([(-ww*.44,h+.072,-dd*.44),(-ww*.31,h+.072,dd*.30),(ww*.35,h+.072,dd*.30),(ww*.44,h+.072,-dd*.38)],.009,mid,LAITON,6)
 else:raise ValueError(typ)
