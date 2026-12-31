"""Prospective quality corrections from real L0250 HOLD (no old source mutation).
Neutral shells supplied by recipe, role accents only. Physically spaced props and fitted quilt.
"""
from math import sin,cos,pi,tau
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PATE,FRUIT
from profils import tour
from architecture_publique_assets import wood_table,scenic_object
from architecture_logette_assets_v2 import toollet
from architecture_logette_assets_v3_1 import object_role

def quilt_under(w,p,x,z):
 # Mattress top .645; no downward turn until outside its actual rectangular footprint.
 dx=max(0.,abs(x)-w*.455-.010)/(w*.095)
 dz=max(0.,z-p*.455-.010)/(p*.075)
 drop=min(1.,max(dx,dz))
 return .646+.003*(1.+cos(x*12.7+z*4.3))-.12*drop*drop

def lit_fitted(m,w,p,col,seed):
 n,mid,accent,cream,shadow=col
 for x in (-w*.44,w*.44):
  for z in (-p*.42,p*.42):m.poutre((x,-.012,z),(x,.45,z),.11,n,BOIS)
  m.taille_douce((x,.39,0),(.115,.20,p),mid,BOIS,coupe=.022)
 for z in (-p*.43,p*.43):m.taille_douce((0,.39,z),(w,.20,.12),n,BOIS,coupe=.023)
 for i in range(6):m.bloc((0,.48,(i-2.5)*p*.135),(w*.92,.035,.15),mid,BOIS)
 m.taille_douce((0,.5705,0),(w*.91,.149,p*.91),cream,ÉTOFFE,coupe=.045)
 m.taille_douce((0,.704,-p*.30),(w*.64,.116,p*.22),cream,ÉTOFFE,coupe=.05)
 # Thin two-sided fabric with a true curved drape beyond the mattress, mesh edges closed.
 xs=[(i/24-.5)*w*1.12 for i in range(25)];zs=[(-.14+j/24*.665)*p for j in range(25)]
 def pt(i,j,top):return(xs[i],quilt_under(w,p,xs[i],zs[j])+(.014 if top else 0.),zs[j])
 for i in range(24):
  for j in range(24):
   c=accent if (i+j+seed)%11 else shadow
   m.face([pt(i,j,True),pt(i,j+1,True),pt(i+1,j+1,True),pt(i+1,j,True)],c,ÉTOFFE)
   m.face([pt(i,j,False),pt(i+1,j,False),pt(i+1,j+1,False),pt(i,j+1,False)],accent,ÉTOFFE)
 for i in (0,24):
  for j in range(24):
   f=[pt(i,j,True),pt(i,j+1,True),pt(i,j+1,False),pt(i,j,False)];m.face(f if i else f[::-1],accent,ÉTOFFE)
  m.courbe([pt(i,j,True)for j in range(25)],.0055,mid,ÉTOFFE,6)
 for j in (0,24):
  for i in range(24):
   f=[pt(i,j,True),pt(i+1,j,True),pt(i+1,j,False),pt(i,j,False)];m.face(f[::-1] if j else f,accent,ÉTOFFE)
 z=-p*.46
 for x in (-w*.45,w*.45):m.poutre((x,.40,z),(x,1.10,z),.105,n,BOIS)
 m.taille_douce((0,1.04,z),(w,.15,.12),mid,BOIS,coupe=.025)
 for i in range(4+seed%3):
  x=((i+.5)/(4+seed%3)-.5)*w*.8;m.poutre((x,.47,z),(x,1.065,z),.050,n,BOIS)

def meal(m,x,y,z,k,col):
 n,mid,accent,cream,shadow=col
 for q in (-1,1):
  xx=x+q*.225;zz=z+.055
  # plate base, localized portions with tangible contacts, no repeated floating disks.
  tour(m,(xx,y,zz),[(0,.079),(.009,.094),(.018,.096),(.023,.081),(.012,.076)],cream,GRÈS,24,boucher=True)
  if q<0:
   m.boule((xx,y+.037,zz),(.047,.025,.040),'bd8958',PATE,16,10)
   m.courbe([(xx-.028,y+.056,zz-.025),(xx+.026,y+.057,zz-.018)],.004,'f1cc8b',PATE,5)
  else:
   for j in range(3):
    xx2=xx+(j-1)*.040;r=.018+.003*(j%2);m.boule((xx2,y+.012+r*.98,zz),(.023,r,.021),('a86648','81905b','b99865')[j],FRUIT,13,8)
  cupz=z-.17;r=.049
  tour(m,(xx,y,cupz),[(0,r*.78),(.014,r*.90),(.073,r),(.083,r*.97),(.083,r*.78),(.018,r*.68)],accent if q<0 else shadow,GRÈS,18,boucher=False)
  m.fut((xx,y,cupz),(xx,y+.019,cupz),r*.675,r*.675,accent if q<0 else shadow,GRÈS,18)
  m.courbe([(xx+r*.93+.033*sin(pi*j/16),y+.043+.030*cos(pi*j/16),cupz)for j in range(17)],.008,mid,GRÈS,6)
 # A small central breadboard and utensil pair, no table sized collision expansion.
 object_role(m,'breadboard',x,y,z-.03,k,col,.46)
 for q in (-1,1):m.poutre((x+q*.10,y+.007,z+.08),(x+q*.10,y+.007,z+.19),.006,mid,BOIS)

def prop(m,what,x,y,z,k,col):
 if what=='tasses':return meal(m,x,y,z,k,col)
 scenic_object(m,what,x,y,z,k,col)
 # one tool deliberately offset, unlike crowded repeated grid.
 toollet(m,x-.38,y,z+.09,k+2,col)

def measured_add(m,kind,x,y,z,k,col,s,prior,bounds):
 i=len(m.sommets);object_role(m,kind,x,y,z,k,col,s);pts=m.sommets[i:]
 if not pts:raise ValueError('empty role prop')
 actual=[(p[0],p[2],-p[1])for p in pts];lo=tuple(min(t[j]for t in actual)for j in range(3));hi=tuple(max(t[j]for t in actual)for j in range(3))
 if lo[0]<bounds[0] or hi[0]>bounds[1] or lo[2]<bounds[2] or hi[2]>bounds[3]:raise ValueError('role object outside supporting worktop')
 for a,b in prior:
  # Separate volumetric role props by ≥12mm horizontal gap where vertical ranges overlap.
  if min(hi[1],b[1])-max(lo[1],a[1])>.002 and not (hi[0]+.012<a[0] or b[0]+.012<lo[0] or hi[2]+.012<a[2] or b[2]+.012<lo[2]):raise ValueError('role props overlap actual AABB')
 prior.append((lo,hi));return lo,hi

# Per-address profile[-1] encodes the explicit family and two product types, not room dimensions.
def hero_v9(m,profile,index,w,de,col):
 fam,a,b=profile[-1].split(':');n,mid,accent,cream,shadow=col;prior=[]
 if fam=='shelf':
  h=1.55+.05*(index%5)
  for x in (-w*.44,w*.44):
   for z in (-de*.32,de*.32):m.poutre((x,-.01,z),(x,h,z),.08,n,BOIS)
  for yy in (.15,.62,1.07,h):m.taille_douce((0,yy,0),(w*.96,.082,de*.84),mid,BOIS,coupe=.018)
  bounds=(-w*.46,w*.46,-de*.40,de*.40)
  for j,yy in enumerate((.191,.661,1.111)):
   measured_add(m,a,-w*.22,yy,0,index+j,col,(.96,1.08,.88)[j],prior,bounds);measured_add(m,b,w*.22,yy,0,index+j+1,col,(.82,.94,1.02)[j],prior,bounds)
  return
 h=.78+.025*(index%4);wood_table(m,w,de,h,col,index,'table');bounds=(-w*.48,w*.48,-de*.48,de*.48)
 if fam=='counter':
  for x in (-w*.37,w*.37):m.poutre((x,h-.01,-de*.36),(x,h+.35,-de*.36),.047,n,BOIS)
  m.poutre((-w*.37,h+.35,-de*.36),(w*.37,h+.35,-de*.36),.043,mid,BOIS)
 elif fam=='desk':
  m.taille_douce((0,h-.13,de*.34),(w*.82,.17,.062),mid,BOIS,coupe=.013)
  for q in (-1,1):m.fut((q*w*.21,h-.13,de*.38),(q*w*.21,h-.13,de*.43),.016,.02,n,LAITON,8)
 elif fam=='bench':m.taille_douce((0,h+.016,-de*.17),(w*.80,.032,de*.40),shadow,BOIS,coupe=.010)
 else:raise ValueError(fam)
 y=h+(.032 if fam=='bench'else 0.)
 measured_add(m,a,-w*.23,y,-de*.12,index,col,1.03,prior,bounds);measured_add(m,b,w*.23,y,-de*.12,index+1,col,1.0,prior,bounds)
 toollet(m,-w*.31,h,de*.30,index,col);toollet(m,w*.31,h,de*.30,index+2,col)
