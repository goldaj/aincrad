"""Prospective targeted physical corrections and two hero silhouettes.
No prior source mutation. Geometry only, no artistic/native verdict.
"""
from math import cos,sin,tau
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE
from architecture_publique_assets import wood_table
from architecture_logette_assets_v3_1 import object_role as old_object
from architecture_logette_assets_v10 import hero_v10
from architecture_logette_assets_v9 import measured_add

def object_role_v13(m,kind,x,y,z,k,col,s=1.):
 if kind not in ('rings','clasp','embroidery'):return old_object(m,kind,x,y,z,k,col,s)
 n,mid,accent,cream,shadow=col
 m.taille_douce((x,y+.021*s,z),(.29*s,.042*s,.24*s),mid,BOIS,coupe=.012*s)
 if kind=='embroidery':
  # Ring and fabric rest on actual board. Embroidery inner cloth overlaps support by 1mm.
  rr=.100;t=.009;cy=.042+t-.001
  m.courbe([(x+rr*s*cos(tau*j/36),y+cy*s,z+rr*s*sin(tau*j/36))for j in range(37)],t*s,accent,ÉTOFFE,9)
  m.taille_douce((x,y+.047*s,z),(.13*s,.012*s,.13*s),cream,ÉTOFFE,coupe=.00384*s)
  for a,b,yy in ((-1,1,.056),(1,-1,.061)):
   m.courbe([(x-.06*s,y+yy*s,z+a*.06*s),(x+.06*s,y+yy*s,z+b*.06*s)],.004*s,accent,ÉTOFFE,7)
 else:
  # Centres .087, radius .029, tube .007 => 15mm gap at unit scale.
  r=.029;t=.007;cy=.042+t-.001
  for i in range(3):
   xx=(i-1)*.087
   m.courbe([(x+(xx+r*cos(tau*j/36))*s,y+cy*s,z+r*s*sin(tau*j/36))for j in range(37)],t*s,mid,LAITON,9)
   if kind=='clasp':m.fut((x+(xx-r)*s,y+cy*s,z),(x+(xx+r)*s,y+cy*s,z),.005*s,.005*s,n,FER,10)

def hero_v13(m,profile,index,w,de,col):
 fam,a,b=profile[-1].split(':');n,mid,accent,cream,shadow=col;prior=[]
 if fam not in ('chestdesk','lowcase','steppedbench'):return hero_v10(m,profile,index,w,de,col)
 if fam=='chestdesk':
  h=.79+.04*(index%4);x=-w*.25;ww=w*.44;dd=de*.82
  for q in (-1,1):m.poutre((x+q*ww*.33,-.01,0),(x+q*ww*.33,h,0),.09,n,BOIS);m.taille_douce((x+q*ww*.33,.065,0),(.16,.13,dd),mid,BOIS,coupe=.018)
  m.taille_douce((x,h,0),(ww,.075,dd),mid,BOIS,coupe=.017)
  xx=w*.24;hh=h+.17;body_lower=hh*.06;body_upper=hh-.0425+.004
  assert body_upper>body_lower and body_lower>.02
  # Two recessed full-depth skids, actually grounded and overlapping the cabinet bottom.
  skidheight=body_lower+.004
  for q in (-1,1):m.taille_douce((xx+q*ww*.30,skidheight/2,0),(.15,skidheight,dd*.89),n,BOIS,coupe=.008)
  m.taille_douce((xx,(body_lower+body_upper)/2,0),(ww,body_upper-body_lower,dd),mid,BOIS,coupe=.021)
  m.taille_douce((xx,hh,0),(ww,.085,dd*.98),mid,BOIS,coupe=.018)
  for i in range(2):
   yy=hh*.34+i*hh*.34;m.taille_douce((xx,yy,dd*.51),(ww*.82,hh*.28,.042),shadow,BOIS,coupe=.012);m.courbe([(xx-.046,yy+.018,dd*.53),(xx,yy+.049,dd*.57),(xx+.046,yy+.018,dd*.53)],.010,mid,LAITON,7)
  measured_add(m,a,x,h+.0375,0,index,col,1.08,prior,(x-ww*.46,x+ww*.46,-dd*.46,dd*.46));measured_add(m,b,xx,hh+.0425,0,index+1,col,1.04,prior,(xx-ww*.46,xx+ww*.46,-dd*.46,dd*.46));return
 if fam=='lowcase':
  # Long low storage with separate tray section and genuine base rails.
  h=.65+.06*(index%3);dd=de*.84;body_bottom=.087;body_top=h-.035+.003
  for q in (-1,1):m.taille_douce((q*w*.34,.046,0),(.14,.092,dd*.88),n,BOIS,coupe=.011)
  m.taille_douce((0,(body_bottom+body_top)/2,0),(w*.92,body_top-body_bottom,dd),mid,BOIS,coupe=.021)
  m.taille_douce((0,h,0),(w,.070,dd),n,BOIS,coupe=.016)
  for q in (-1,1):
   x=q*w*.24;m.taille_douce((x,h*.46,dd*.51),(w*.39,h*.59,.044),shadow,BOIS,coupe=.012);m.courbe([(x-.04,h*.48,dd*.53),(x,h*.53,dd*.58),(x+.04,h*.48,dd*.53)],.009,mid,LAITON,9)
  measured_add(m,a,-w*.23,h+.035,0,index,col,1.05,prior,(-w*.48,w*.48,-dd*.46,dd*.46));measured_add(m,b,w*.23,h+.035,0,index+1,col,1.02,prior,(-w*.48,w*.48,-dd*.46,dd*.46));return
 # Full table and separate back tier supported by posts onto top. Feature props distinct.
 h=.79+.025*(index%4);wood_table(m,w,de,h,col,index,'table');height=.42+.05*(index%3);z=-de*.29;t=.07
 for q in (-1,1):m.poutre((q*w*.38,h-.004,z),(q*w*.38,h+height,z),.065,n,BOIS)
 m.taille_douce((0,h+height,z),(w*.92,t,de*.37),mid,BOIS,coupe=.012)
 measured_add(m,a,-w*.23,h,de*.13,index,col,1.0,prior,(-w*.46,w*.46,-de*.45,de*.46));measured_add(m,b,w*.23,h+height+t/2,z,index+1,col,.80,prior,(-w*.43,w*.43,z-de*.16,z+de*.16))
