"""Prospective more distinct hero furniture silhouettes with V9 measured prop spacing.
Reuses V9 neutral, fitted private quarters; avoids new repeated coils/grid furniture."""
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE
from architecture_publique_assets import wood_table
from architecture_logette_assets_v2 import toollet
from architecture_logette_assets_v9 import measured_add,hero_v9

def hero_v10(m,profile,index,w,de,col):
 fam,a,b=profile[-1].split(':');n,mid,accent,cream,shadow=col;prior=[]
 if fam in ('shelf','counter','desk','bench'):return hero_v9(m,profile,index,w,de,col)
 if fam=='pairedplinth':
  # Two distinct paired pedestals, actual front merchandise and ample independent margins.
  for j,q in enumerate((-1,1)):
   x=q*w*.24;ww=w*.44;dd=de*.76;h=.76+.13*((index+j)%3)
   for sx in (-1,1):
    m.poutre((x+sx*ww*.33,-.01,-dd*.27),(x+sx*ww*.33,h,-dd*.27),.075,n,BOIS);m.taille_douce((x+sx*ww*.33,.065,0),(.13,.13,dd*.93),mid,BOIS,coupe=.016)
   m.taille_douce((x,h,0),(ww,.082,dd),mid,BOIS,coupe=.019);m.taille_douce((x,h-.10,-dd*.31),(ww*.86,.10,.07),shadow,BOIS,coupe=.012)
   measured_add(m,a if q<0 else b,x,h+.041,0,index+j,col,1.10,prior,(x-ww*.46,x+ww*.46,-dd*.46,dd*.46))
  return
 if fam=='chestdesk':
  # Unequal open surface / closed storage halves; one item on each.
  h=.79+.04*(index%4);x=-w*.25;ww=w*.44;dd=de*.82
  for q in (-1,1):m.poutre((x+q*ww*.33,-.01,0),(x+q*ww*.33,h,0),.09,n,BOIS);m.taille_douce((x+q*ww*.33,.065,0),(.16,.13,dd),mid,BOIS,coupe=.018)
  m.taille_douce((x,h,0),(ww,.075,dd),mid,BOIS,coupe=.017)
  xx=w*.24;hh=h+.17;m.taille_douce((xx,hh*.50,0),(ww,hh*.88,dd),mid,BOIS,coupe=.021);m.taille_douce((xx,hh,0),(ww,.085,dd*.98),mid,BOIS,coupe=.018)
  for i in range(2):
   yy=hh*.34+i*hh*.34;m.taille_douce((xx,yy,dd*.51),(ww*.82,hh*.28,.042),shadow,BOIS,coupe=.012);m.courbe([(xx-.046,yy+.018,dd*.53),(xx,yy+.049,dd*.57),(xx+.046,yy+.018,dd*.53)],.010,mid,LAITON,7)
  measured_add(m,a,x,h+.038,0,index,col,1.08,prior,(x-ww*.46,x+ww*.46,-dd*.46,dd*.46));measured_add(m,b,xx,hh+.043,0,index+1,col,1.04,prior,(xx-ww*.46,xx+ww*.46,-dd*.46,dd*.46));return
 if fam=='framed':
  # Open display frame above a shared workstation; props spaced on a true top surface.
  h=.81+.025*(index%4);wood_table(m,w,de,h,col,index,'table');bounds=(-w*.48,w*.48,-de*.48,de*.48);back=-de*.36
  for x in (-w*.42,w*.42):m.poutre((x,h-.01,back),(x,h+.55,back),.054,n,BOIS)
  m.poutre((-w*.42,h+.55,back),(w*.42,h+.55,back),.067,mid,BOIS)
  for x in (-w*.33,w*.33):m.poutre((x,h+.48,back),(x*.75,h+.35,back),.04,mid,BOIS)
  measured_add(m,a,-w*.23,h,-de*.11,index,col,1.05,prior,bounds);measured_add(m,b,w*.23,h,-de*.11,index,col,1.03,prior,bounds)
  toollet(m,-w*.31,h,de*.30,index,col);toollet(m,w*.31,h,de*.30,index+2,col);return
 raise ValueError(fam)
