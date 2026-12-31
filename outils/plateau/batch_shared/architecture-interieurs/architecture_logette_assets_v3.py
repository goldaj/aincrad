"""Reconstructed (after cloud recycle) product-shape catalogue, no prior output identity claimed."""
from math import sin,cos,pi,tau
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,PATE
from architecture_publique_assets import wood_table,scenic_object
from architecture_logette_assets_v2 import toollet,enriched_scenic

def object_role(m,kind,x,y,z,k,col,s=1.):
 n,mid,accent,cream,shadow=col
 def box(dx,dy,dz,w,h,d,c,mat=BOIS,r=.012):m.taille_douce((x+s*dx,y+s*dy,z+s*dz),(w*s,h*s,d*s),c,mat,coupe=min(r,h*.32,w*.32,d*.32)*s)
 def rod(a,b,r,c,mat=BOIS):m.fut(tuple(v*s+q for v,q in zip(a,(x,y,z))),tuple(v*s+q for v,q in zip(b,(x,y,z))),r*s,r*s,c,mat,12)
 def line(points,r,c,mat=BOIS):m.courbe([tuple(v*s+q for v,q in zip(pt,(x,y,z))) for pt in points],r*s,c,mat,7)
 def turn(profile,c,mat=BOIS,dx=0,dz=0):tour(m,(x+dx*s,y,z+dz*s),[(a*s,b*s) for a,b in profile],c,mat,20,boucher=True)
 if kind=='slate':
  box(0,.026,0,.33,.052,.25,n);box(0,.054,0,.28,.008,.20,shadow,GRÈS)
  for i in range(3):line([(-.095,.06,-.06+i*.058),(-.04,.061,-.075+i*.058),(.02,.06,-.06+i*.058),(.10,.061,-.07+i*.058)],.004,cream,CHAUX)
 elif kind=='measure':
  box(0,.015,0,.33,.030,.078,mid)
  for i in range(11):box(-.13+.026*i,.033,.014,.003,.006,.035 if i%5==0 else .019,shadow)
  line([(-.16,.024,-.07),(-.045,.025,-.105),(.13,.027,-.085)],.013,accent,ÉTOFFE)
 elif kind in ('comb','rake'):
  box(0,.036,0,.27,.07,.07,mid);num=12 if kind=='comb' else 6
  for i in range(num):rod((-.112+.224*i/(num-1),.03,.024),(-.112+.224*i/(num-1),.012,.12),.007 if kind=='comb' else .011,cream if kind=='comb' else n,BOIS if kind=='comb' else FER)
  rod((0,.03,-.028),(0,.021,-.17),.019,n)
 elif kind=='scale':
  box(0,.022,0,.33,.045,.24,n);rod((0,.045,0),(0,.32,0),.018,mid,LAITON);rod((-.14,.30,0),(.14,.30,0),.012,mid,LAITON)
  for q in (-1,1):
   for off in (-.04,.04):rod((q*.126,.30,0),(q*.126+off,.10,.03),.005,mid,FER)
   turn([(.075,.054),(.08,.063),(.10,.057)],cream,LAITON,dx=q*.126)
 elif kind=='shuttle':
  box(0,.032,0,.31,.06,.12,mid,r=.028);box(0,.063,0,.18,.01,.05,n);rod((-.09,.066,0),(.09,.066,0),.013,accent,ÉTOFFE)
  for i in range(8):line([(-.07+i*.019,.08,-.028),(-.069+i*.019,.102,.0),(-.07+i*.019,.08,.028)],.005,cream,ÉTOFFE)
 elif kind in ('planter','seedbox','herbbox','sewingbox','memorybox','beadtray','pigmenttray'):
  box(0,.021,0,.33,.042,.25,mid)
  for q in (-1,1):box(q*.158,.048,0,.028,.064,.24,n);box(0,.048,q*.112,.30,.064,.027,n)
  if kind=='planter':
   box(0,.046,0,.28,.012,.20,shadow,GRÈS)
   for i in range(4):
    xx=(i-1.5)*.06;rod((xx,.05,0),(xx,.16+(i%2)*.04,0),.008,'62734e');line([(xx,.1,0),(xx+.03,.15,.035),(xx+.055,.16,.03)],.012,'6f8e51',ÉTOFFE)
  else:
   for i in range(3):box(-.092+i*.092,.045,0,.009,.05,.20,n)
   for i in range(3):
    for j in range(3):
     xx=(i-1)*.09;zz=(j-1)*.052
     if kind in ('memorybox','herbbox'):box(xx,.055,zz,.062,.025,.038,cream if j%2 else accent,ÉTOFFE)
     else:m.boule((x+xx*s,y+.052*s,z+zz*s),(.017*s,.014*s,.017*s),(accent,mid,cream)[(i+j+k)%3],ÉMAIL if kind=='pigmenttray' else BOIS,10,6)
 elif kind in ('rack','moulding','bookrest','loom','braidframe','gardenlabel','quillstand'):
  box(0,.024,0,.29,.048,.22,n)
  for q in (-1,1):rod((q*.12,.04,-.07),(q*.12,.27,-.07),.016,mid)
  for yy in (.08,.26):rod((-.12,yy,-.07),(.12,yy,-.07),.015,mid)
  if kind in ('loom','braidframe'):
   for i in range(10):rod((-.10+i*.022,.08,-.061),(-.10+i*.022,.26,-.061),.003,cream,ÉTOFFE)
   for j in range(5):line([(-.101,.102+j*.02,-.054),(.0,.105+j*.02,-.050),(.101,.102+j*.02,-.054)],.006,accent,ÉTOFFE)
  elif kind=='rack':box(0,.17,-.053,.21,.18,.015,accent,ÉTOFFE)
  elif kind=='bookrest':
   box(0,.15,-.045,.23,.17,.025,cream,ÉTOFFE);rod((-.12,.07,-.01),(.12,.07,-.01),.019,n)
   for i in range(4):rod((-.08,.12+i*.026,-.028),(.08,.12+i*.026,-.028),.003,shadow,ÉTOFFE)
  elif kind=='quillstand':
   for i in range(3):rod((-.09+i*.09,.07,.04),(-.035+i*.09,.29,-.015),.008,cream);line([(-.035+i*.09,.29,-.015),(-.02+i*.09,.32,.01),(-.055+i*.09,.34,.018)],.018,accent,ÉTOFFE)
  else:
   box(0,.17,-.045,.22,.13,.025,mid if kind=='moulding' else cream)
   for i in range(3):rod((-.10,.12+i*.04,-.025),(.10,.12+i*.04,-.025),.006,shadow)
 elif kind in ('bell','bottle','top','candlestand'):
  if kind=='bell':turn([(0,.09),(.025,.11),(.07,.085),(.15,.041),(.18,.022)],mid,LAITON);rod((0,.17,0),(0,.22,0),.017,n)
  elif kind=='bottle':turn([(0,.07),(.025,.087),(.12,.085),(.18,.051),(.24,.032),(.26,.044)],accent,GRÈS);rod((0,.25,0),(0,.29,0),.033,mid)
  elif kind=='top':turn([(0,.01),(.036,.065),(.066,.093),(.095,.052),(.128,.018),(.16,.018)],accent,BOIS);turn([(.057,.092),(.063,.093),(.068,.091)],cream,BOIS)
  else:turn([(0,.08),(.022,.08),(.04,.04),(.16,.029),(.19,.064),(.21,.062)],mid,LAITON);rod((0,.205,0),(0,.36,0),.022,cream,ÉTOFFE);rod((0,.36,0),(0,.38,0),.005,shadow,FER)
 elif kind in ('clasp','rings','embroidery'):
  box(0,.021,0,.29,.042,.24,mid)
  for i in range(3 if kind!='embroidery' else 1):
   xx=(i-1)*.08 if kind!='embroidery' else 0;r=.036 if kind!='embroidery' else .10
   line([(xx+r*cos(tau*j/36),.065,r*sin(tau*j/36))for j in range(37)],.009,accent if kind=='embroidery' else mid,ÉTOFFE if kind=='embroidery' else LAITON)
   if kind=='clasp':rod((xx-r,.063,0),(xx+r,.063,0),.006,n,FER)
   if kind=='embroidery':box(0,.053,0,.13,.012,.13,cream,ÉTOFFE);line([(-.06,.062,-.06),(.06,.062,.06),(-.06,.062,.06),(.06,.062,-.06)],.004,accent,ÉTOFFE)
 elif kind=='bridge':
  box(0,.022,0,.32,.044,.23,mid)
  for q in (-1,1):
   for xx in (-.11,.11):rod((xx,.043,q*.065),(xx,.16,q*.065),.016,n)
   line([(-.13,.11,q*.065),(-.065,.16,q*.065),(0,.18,q*.065),(.065,.16,q*.065),(.13,.11,q*.065)],.017,mid)
  box(0,.11,0,.26,.025,.13,cream)
 elif kind=='duster':
  rod((-.15,.025,0),(.02,.04,0),.021,mid)
  for j in range(12):line([(.0,.04,0),(.07,.045+.020*sin(j),.02*cos(j)),(.15,.048+.045*sin(j),.055*cos(j))],.006,cream if j%2 else accent,ÉTOFFE)
 elif kind=='breadboard':
  box(0,.025,0,.29,.05,.23,mid,r=.022);box(.17,.024,0,.09,.047,.075,mid,r=.02)
  for i in range(3):m.boule((x+(-.08+i*.073)*s,y+.087*s,z),(.042*s,.039*s,.037*s),'c39b65',PATE,12,8)
 else:raise ValueError(kind)

def hero_logette_crafted(m,profile,index,w,de,col):
 kind=profile[3];n,mid,accent,cream,shadow=col;h=.81+.025*(index%4);wood_table(m,w,de,h,col,index,'table');mode=index%5
 if mode==0:m.taille_douce((-w*.22,h+.016,-de*.16),(w*.28,.032,de*.51),shadow,BOIS,coupe=.012)
 elif mode==1:
  for x in (-w*.38,w*.38):m.poutre((x,h-.04,-de*.35),(x,h+.35,-de*.35),.039,n,BOIS)
  m.poutre((-w*.38,h+.35,-de*.35),(w*.38,h+.35,-de*.35),.042,mid,BOIS)
 elif mode==2:m.taille_douce((0,h+.033,-de*.16),(w*.75,.065,de*.43),mid,BOIS,coupe=.022)
 elif mode==3:m.taille_douce((w*.29,h+.034,-de*.16),(w*.28,.068,de*.40),mid,BOIS,coupe=.016)
 else:
  for x in (-w*.38,w*.38):m.poutre((x,h-.01,-de*.31),(x,h+.24,-de*.31),.042,n,BOIS)
  m.taille_douce((0,h+.23,-de*.30),(w*.82,.06,de*.18),mid,BOIS,coupe=.015)
 object_role(m,kind,0,h+(.065 if mode==2 else 0),-.075,index,col,1.25)
 object_role(m,kind,-w*.31,h+(.032 if mode==0 else .065 if mode==2 else 0),-.075,index+1,col,.66)
 object_role(m,kind,w*.31,h+(.065 if mode==2 else .068 if mode==3 else 0),-.075,index+2,col,.76)
 for i in range(3):toollet(m,(i-1)*w*.28,h,de*.33,index+i+1,col)
