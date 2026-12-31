"""Fifth catalogue: community services, shared furniture and household collections."""
from math import sin,cos,pi,tau
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,VITRE,PATE,FRUIT,melange
from architecture_publique_assets import wood_table,scenic_object
from architecture_publique_assets_v2 import _panel

F={
'accueil_guichet':('counter',3,4,0),'couture_travail':('work',2,5,0),'memoire_casiers':('cells',4,3,0),'carnets_escalier':('stepped',3,4,0),'contes_podium':('stage',2,3,0),'fruits_spirale':('spiral',3,5,0),
'bois_tenons':('work',4,3,1),'lettres_pochettes':('cells',5,3,1),'galets_plateaux':('stepped',4,3,1),'construction_table':('work',3,4,2),'the_desserte':('counter',2,4,1),'textile_triptyque':('screened',3,4,0),
'liseuses_aile':('counter',3,3,2),'guides_relief':('work',3,5,3),'tasses_niches':('cells',3,5,2),'cases_tiroirs':('cells',4,4,3),'cuisine_supports':('counter',4,3,3),'ponts_panneaux':('screened',3,3,1),
'formes_reperes':('screened',4,4,2),'trois_conteurs':('stage',3,3,1),'herbier_cadres':('screened',5,3,3),'puzzles_axes':('work',4,4,4),'jouets_balanciers':('stepped',3,5,2),'liseuses_lanternes':('spiral',2,4,1),
'noeuds_echelles':('screened',4,3,4),'paniers_bancs':('counter',3,5,4),'ciel_relief':('spiral',3,4,2),'miniatures_grille':('cells',5,4,4),'tissage_echantillons':('stepped',4,4,3),'veille_scene':('stage',3,4,2)}


def hero5(m,profile,index,w,de,col):
 typ=profile[3];what=profile[4];second=profile[6];n,mid,accent,cream,shadow=col;fam,nx,nz,var=F[typ]
 if fam=='cells':
  # Deep low/high compartments, face joinery and object supports, no empty cubes.
  h=1.38+var*.14
  for x in (-w*.45,w*.45):
   m.taille_douce((x,.07,0),(.16,.14,de*.85),mid,BOIS,coupe=.019);m.poutre((x,.10,-de*.34),(x,h,-de*.34),.092,n,BOIS)
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.83/nx;mw=w*.79/nx;m.taille_douce((x,h*.5,-de*.32),(mw,h,.085),shadow,BOIS,coupe=.01)
   for j in range(nz):
    yy=.16+j*(h-.2)/nz; mh=(h-.16)/nz
    m.taille_douce((x,yy,0),(mw,.075,de*.76),mid,BOIS,coupe=.014)
    if (i+j+var)%4==0:
     m.taille_douce((x,yy+mh*.5,-de*.02),(mw*.87,mh*.78,.10),accent,BOIS,coupe=.016);m.fut((x,yy+mh*.50,.035-de*.02),(x,yy+mh*.50,.09-de*.02),.019,.025,mid,LAITON,10)
    else:scenic_object(m,what,x,yy+.037,0,index+i+j,col)
  m.taille_douce((0,h+.04,0),(w,.08,de*.84),mid,BOIS,coupe=.019);return
 if fam=='screened':
  h=1.9+var*.06
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.84/nx;mw=w*.81/nx;angle=(i-(nx-1)/2)*(.15+.04*(var%3));z=(i%2-.5)*de*.26
   with m.repere(x,0,z,angle):
    m.taille_douce((0,.09,0),(mw,.18,de*.64),mid,BOIS,coupe=.022)
    for k in (-1,1):m.poutre((k*mw*.44,.10,-de*.19),(k*mw*.44,h,-de*.19),.08,n,BOIS)
    for j in range(nz):
     yy=.32+j*(h-.32)/nz
     if typ in ('textile_triptyque','noeuds_echelles'):
      m.poutre((-mw*.40,yy+.1,-de*.09),(mw*.40,yy+.1,-de*.09),.041,mid,BOIS)
      for k in range(3):m.courbe([(mw*(k-1)*.25,yy+.10,-de*.09),(mw*(k-1)*.25+.02,yy-.02,de*.04),(mw*(k-1)*.25,yy-.10,-de*.02)],.018,accent if k%2 else cream,ÉTOFFE,8)
     else:_panel(m,0,yy,-de*.13,mw*.82,.24,col,j%4)
    scenic_object(m,what,0,.179,.08,index+i,col)
  return
 if fam=='stage':
  # Separate benches and real backstage frame behind each storyteller.
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.75/nx;mw=w*.68/nx;y=.26+(i%2)*.10
   m.taille_douce((x,y/2,0),(mw,y,de*.72),mid,BOIS,coupe=.023)
   _panel(m,x,1.02,-de*.28,mw*.90,1.25,col,i+var)
   m.poutre((x-mw*.41,y,-de*.28),(x-mw*.41,1.67,-de*.28),.062,n,BOIS);m.poutre((x+mw*.41,y,-de*.28),(x+mw*.41,1.67,-de*.28),.062,n,BOIS)
   scenic_object(m,what,x,y,0,index+i,col)
  return
 if fam=='spiral':
  # Multi-elevation circular display with radially separated pedestals.
  r=min(w,de)*.44;h=.67
  tour(m,(0,0,0),[(0,r*.78),(.10,r*.78),(.16,r*.35),(h-.12,r*.26),(h-.065,r*.58),(h,r*.74)],n,BOIS,10+var*2,boucher=True)
  for j in range(nx):
   a=tau*j/nx;xx=r*.54*cos(a);zz=r*.54*sin(a);hh=h+.12+j*.06
   tour(m,(xx,h,zz),[(0,r*.25),(hh-h,r*.24)],mid,BOIS,8,boucher=True)
   scenic_object(m,what,xx,hh,zz,index+j,col)
  if var:scenic_object(m,second,0,h,0,index,col)
  return
 if fam=='stepped':
  # Staggered left/right terraces with individualized apparent load-bearing supports.
  for j in range(nx):
   xx=(j-(nx-1)/2)*w*.78/nx;mw=w*.70/nx;y=.49+.16*((j+var)%3);z=(j%2-.5)*de*.27
   for s in (-1,1):m.taille_douce((xx+s*mw*.31,y/2,z),(.11,y,de*.59),n,BOIS,coupe=.017)
   m.taille_douce((xx,y,z),(mw,.11,de*.62),mid,BOIS,coupe=.024)
   for i in range(nz):scenic_object(m,what,xx,y+.054,z+(i-(nz-1)/2)*de*.47/nz,index+i+j,col)
  return
 # Open angled counter, or larger working table with physically separate zones.
 h=.78+var*.026;wood_table(m,w,de,h,col,index,'table')
 if fam=='counter':
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.75/nx;mw=w*.69/nx;zz=(i%2-.5)*de*.22
   m.taille_douce((x,h+.07,zz),(mw,.14,de*.58),mid,BOIS,coupe=.022)
   for j in range(nz):scenic_object(m,what,x,h+.140,zz+(j-(nz-1)/2)*de*.43/nz,index+i+j,col)
  m.poutre((-w*.41,h+.05,-de*.38),(w*.41,h+.05,-de*.38),.068,n,BOIS)
 else:
  for i in range(nx):
   x=(i-(nx-1)/2)*w*.78/nx;mw=w*.72/nx;dd=de*.74
   m.taille_douce((x,h+.023,0),(mw,.046,dd),shadow,BOIS,coupe=.012)
   for j in range(nz):
    z=(j-(nz-1)/2)*dd*.79/nz
    scenic_object(m,what if (i+j)%3 else second,x,h+.046,z,index+i+j,col)
