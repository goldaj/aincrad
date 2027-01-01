"""Prospective inhabited shelves and physically grounded chair/stool set.
No old source mutation or retrospective art label.
"""
from maillage import BOIS,LAITON,ÉTOFFE,CHAUX
from architecture_role_assets_v16 import object_role_v16
from architecture_logette_assets_v13 import hero_v13
from architecture_logette_assets_v9 import measured_add

def object_role_v17(m,kind,x,y,z,k,col,s=1.):
 if kind!='bookgroup':return object_role_v16(m,kind,x,y,z,k,col,s)
 n,mid,accent,cream,shadow=col
 # 3-4 standing books with different thickness, height, spine and page block.
 widths=(.041,.033,.040,.035) if k%2 else (.049,.045,.052);total=sum(widths)+.002*(len(widths)-1);base=-total/2;colors=(accent,mid,shadow,'8b6948')
 for i,w in enumerate(widths):
  xx=base+w/2;h=.146+.018*((k+i)%4);de=.125+.008*((k+2*i)%3);c=colors[i]
  m.taille_douce((x+xx*s,y+h*.5*s,z),(w*s,h*s,de*s),c,ÉTOFFE,coupe=.004*s)
  m.taille_douce((x+xx*s,y+h*.51*s,z-.008*s),((w-.009)*s,(h-.013)*s,(de-.016)*s),cream,CHAUX,coupe=.002*s)
  for yy in (.032,h-.032):m.taille_douce((x+xx*s,y+yy*s,z+de*.5*s),(w*s,.008*s,.006*s),mid,LAITON,coupe=.002*s)
  base+=w+.002

def hero_v17(m,profile,index,w,de,col):
 fam,a,b=profile[-1].split(':');n,mid,accent,cream,shadow=col
 if fam!='shelf':return hero_v13(m,profile,index,w,de,col)
 prior=[];h=1.55+.05*(index%5)
 for x in (-w*.44,w*.44):
  for z in (-de*.32,de*.32):m.poutre((x,-.01,z),(x,h,z),.08,n,BOIS)
 for yy in (.15,.62,1.07,h):m.taille_douce((0,yy,0),(w*.96,.082,de*.84),mid,BOIS,coupe=.018)
 # Low rear backing, open shelf front, contrasting wood grain palette.
 for yy in (.37,.86,1.31):m.taille_douce((0,yy,-de*.37),(w*.86,.31,.045),n,BOIS,coupe=.009)
 bounds=(-w*.46,w*.46,-de*.40,de*.40)
 for j,yy in enumerate((.191,.661,1.111)):
  measured_add(m,a,-w*.22,yy,0,index+j,col,(.96,1.08,.88)[j],prior,bounds);measured_add(m,b,w*.22,yy,0,index+j+1,col,(.82,.94,1.02)[j],prior,bounds)
  measured_add(m,'bookgroup',0,yy,0,index+j,col,.91,prior,bounds)

def dining_chairs(m,index,col):
 # Two credible different seats, assembled supports and shallow cushions.
 n,mid,accent,cream,shadow=col
 for j,x in enumerate((-.30,.30)):
  seat_w=.47 if j==0 else .44;seat_d=.44 if j==0 else .43;top=.468+.012*((index+j)%2)
  for xx in (-seat_w*.35,seat_w*.35):
   for zz in (-seat_d*.34,seat_d*.34):
    m.poutre((x+xx*1.10,0,zz*1.10),(x+xx,top-.026,zz),.064,n,BOIS)
  for zz in (-seat_d*.33,seat_d*.33):m.poutre((x-seat_w*.34,.19,zz),(x+seat_w*.34,.19,zz),.038,mid,BOIS)
  m.taille_douce((x,top-.026,0),(seat_w,.060,seat_d),mid,BOIS,coupe=.022)
  m.taille_douce((x,top+.023,0),(seat_w*.87,.046,seat_d*.84),accent if j==0 else shadow,ÉTOFFE,coupe=.018)
  if j==0:
   for xx in (-seat_w*.34,seat_w*.34):m.poutre((x+xx,top-.062,-seat_d*.36),(x+xx,.94,-seat_d*.42),.058,n,BOIS)
   m.poutre((x-seat_w*.34,.94,-seat_d*.42),(x+seat_w*.34,.94,-seat_d*.42),.065,mid,BOIS)
   m.poutre((x-seat_w*.34,top+.07,-seat_d*.39),(x+seat_w*.34,top+.07,-seat_d*.39),.046,mid,BOIS)
   for i in range(3):m.poutre((x-.10+i*.10,top+.07,-seat_d*.39),(x-.10+i*.10,.94,-seat_d*.42),.024,n,BOIS)
