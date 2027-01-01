"""E00016 — Atelier des Fils d'Indigo (site ordinary, non canonical).
A street shop, weaving/sewing room and fabric store; upstairs workshop society
and two lodgings. Blueprint U-turn + native metric furniture; unique textile tools.
"""
from pathlib import Path
import json,math,random
from interieurs_001_blender import Interieur,losange,cadre,cercle
from voilage_tableau import BaieCourte
from charpente_logis import huis,mur,sol,poutres,garde,suspension,lame,NOYER,CIDRE,OR,BOIS_NOIR,BRONZE,CHENE
from maillage import BOIS,CHAUX,GRÈS,BLOC,ÉTOFFE,LAITON,FER,ÉMAIL,PLEIN,GRAVURE,melange
from mobilier_variantes import Meuble,Palette,placer,structure,signature_structure
from math import pi,cos
CLE='e00016';SCENE='FilsIndigoE00016';ORIGIN='E00016';ENTRANCE=100016
SEUIL=(2795.965947723,1191.758471985);DEHORS=(.319951614,-.947433884)
W=13.201067032;D=10.663723849;HEIGHTS=(3.393294205,2.938776100,2.938776100);DOOR=(1.792933383,2.591036677)
Y=(0.,HEIGHTS[0],sum(HEIGHTS[:2]));TOP=sum(HEIGHTS)
ASH='94704e';WARM='c9a477';OAK='654a34';IVORY='e0d9c8';BLUEWALL='c0cbcb';STONE='b1aaa0';INDIGO='384f70';MUSTARD='c49b4d';COPPER='bb8050';RED='9a5650';LINEN='e5d6b7';TEAL='557c76';GRAY='86928f'
# U-shaped turning staircase: two parallel flights and one intermediate floor.
SX0=.88;SX1=3.54;SLAND=1.38;SW=1.27;SZ0=-9.745;SZ1=-8.355;VOID=(SX0,SZ0-SW/2,SX1+SLAND,SZ1+SW/2)
PAL=Palette(ossature=ASH,panneau=WARM,sombre=OAK,metal=COPPER,tissu=INDIGO,contraste=LINEN)

def ctr(r):return ((r[0]+r[2])/2,(r[1]+r[3])/2)
def sub(a,b):
 if min(a[2],b[2])-max(a[0],b[0])<=1e-5 or min(a[3],b[3])-max(a[1],b[1])<=1e-5:return [a]
 u,v=max(a[0],b[0]),min(a[2],b[2]);s,t=max(a[1],b[1]),min(a[3],b[3])
 return [q for q in [(a[0],a[1],u,a[3]),(v,a[1],a[2],a[3]),(u,a[1],v,s),(u,t,v,a[3])] if q[2]-q[0]>.008 and q[3]-q[1]>.008]

def panel(o,x,y,z,w,h,color=INDIGO):
 """Indigo wall sampler in wooden frame, geometric stitching and copper tacks."""
 o.taille_douce((x,y,z),(w,h,.055),ASH,BOIS,coupe=.012)
 o.bloc((x,y,z+.035),(w*.83,h*.84,.025),color,ÉTOFFE)
 cadre(o,x,y,z+.052,w*.87,h*.87,.027,WARM,profondeur=.019)
 for i in range(-2,3):
  u=x+w*.125*i
  losange(o,u,y,z+.074,w*.092,h*.22,LINEN)
  for side in (-1,1):o.fut((u-w*.033,y+side*h*.24,z+.065),(u+w*.033,y+side*h*.24,z+.065),.004,.004,MUSTARD,ÉTOFFE,5)
 for s in (-1,1):
  for t in (-1,1):o.boule((x+s*w*.41,y+t*h*.41,z+.067),(.019,.019,.012),COPPER,LAITON,8,4)

def folded(o,x,y,z,w,d,h,ton):
 """Fabric fold edges rest on the supporting shelf; seams follow surfaces."""
 o.taille_douce((x,y+h*.5,z),(w,h,d),ton,ÉTOFFE,coupe=min(.022,h*.19,d*.12))
 for t in (.26,.61):o.bloc((x,y+h*t,z+d*.496),(w*.93,.009,.009),melange(ton,.76),ÉTOFFE)
 for u in (-.35,.35):o.bloc((x+w*u,y+h*.495,z+d*.503),(.011,h*.7,.008),melange(ton,1.15),ÉTOFFE)

def runner(o,x,y,z,w,d,ton=INDIGO):
 for i in range(10):
  for j in range(14):
   def q(a,b):return (x+w*(a/10-.5),y+.005+.004*math.sin(1.7*a+.5*b),z+d*(b/14-.5))
   color=MUSTARD if i in (0,9) or j in (1,12) else LINEN if (i+j*2)%7==0 else ton
   o.face([q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)],melange(color,.92+.09*math.sin(i*1.7+j)),ÉTOFFE)
 for s in (-1,1):
  for i in range(15):
   u=x+w*((i+.5)/15-.5);o.fut((u,y,z+s*d/2),(u+.009*math.sin(i),y,z+s*(d/2+.033)),.005,.004,LINEN,ÉTOFFE,5)

def spool(o,x,y,z,r,h,ton):
 """Two wood flanges on one axle and a coiled thread body."""
 for a,b,rr,tone,mat in [(0,.018,r,ASH,BOIS),(.018,h-.018,r*.79,ton,ÉTOFFE),(h-.018,h,r,ASH,BOIS)]:
  o.fut((x,y+a,z),(x,y+b,z),rr,rr,tone,mat,16)
 for j in range(8):
  yy=y+.024+(h-.048)*(j+.5)/8
  o.couronne(x,yy,z,r*.80,.006,melange(ton,.85+(j%2)*.18),ÉTOFFE,16)

def loom(o,w,d,h):
 """Frame jointed floor-standing hand loom, yarn path and connected rollers.
 All four posts touch floor and upper braces; cords meet pedal and warp beam.
 """
 for sx in (-1,1):
  for sz in (-1,1):
   x=sx*w*.415;z=sz*d*.392
   o.taille_douce((x,h*.50,z),(.105,h,.105),ASH,BOIS,coupe=.02)
   o.bloc((x,.035,z),(.16,.07,.16),OAK,BOIS)
   o.boule((x,h*.965,z),(.13,.12,.13),COPPER,LAITON,10,5)
  for yy in (h*.23,h*.80):o.poutre((sx*w*.415,yy,-d*.392),(sx*w*.415,yy,d*.392),.11,OAK,BOIS)
  o.poutre((sx*w*.415,h*.25,-d*.37),(sx*w*.415,h*.69,d*.37),.064,ASH,BOIS)
 for zz in (-d*.392,d*.392):
  for yy in (h*.12,h*.89):o.poutre((-w*.415,yy,zz),(w*.415,yy,zz),.11,OAK,BOIS)
 front=(h*.39,d*.34);back=(h*.74,-d*.34)
 for y,z in (front,back):
  o.fut((-w*.46,y,z),(w*.46,y,z),.075,.075,ASH,BOIS,24)
  for sx in (-1,1):o.fut((sx*w*.40,y,z),(sx*w*.485,y,z),.093,.093,COPPER,LAITON,14)
 # The yarn runs between back beam, heddle and cloth beam.
 ny=31
 for i in range(ny):
  x=w*.72*((i+.5)/ny-.5);col=LINEN if i%7 else MUSTARD
  mid=(x,h*.55,-d*.035)
  o.fut((x,back[0]+.021,back[1]),mid,.006,.006,col,ÉTOFFE,5)
  o.fut(mid,(x,front[0]+.036,front[1]),.006,.006,col,ÉTOFFE,5)
 # Woven fabric remains attached to warp and wraps at the main roller.
 for i in range(18):
  f=i/18;g=(i+1)/18
  def pos(u,s):return (u*w*.358,front[0]+.042+(h*.55-front[0]-.042)*s,front[1]+(-d*.035-front[1])*s)
  color=[INDIGO,TEAL,LINEN,RED][(i//5)%4] if i in (2,3,7,8,12,13) else INDIGO
  o.face([pos(-1,.03+f*.54),pos(1,.03+f*.54),pos(1,.03+g*.54),pos(-1,.03+g*.54)],color,ÉTOFFE)
 for x in (-w*.32,w*.32):o.poutre((x,h*.55,-d*.042),(x,h*.89,-d*.042),.044,ASH,BOIS)
 o.poutre((-w*.38,h*.55,-d*.042),(w*.38,h*.55,-d*.042),.045,OAK,BOIS)
 for x in (-w*.12,w*.12):
  o.poutre((x,.065,-d*.22),(x,.15,d*.30),.055,ASH,BOIS)
  o.fut((x,.12,d*.20),(x,h*.55,-d*.042),.008,.008,LINEN,ÉTOFFE,6)
 # Shuttle seated over woven material, small spools attached to lower tray.
 o.taille_douce((w*.14,h*.475,d*.16),(w*.23,.041,.093),WARM,BOIS,k=0,coupe=.011)
 tray_y=h*.21;o.bloc((0,tray_y,0),(w*.69,.054,d*.40),ASH,BOIS)
 for i,ton in enumerate((TEAL,LINEN,RED,MUSTARD)):spool(o,w*(-.24+.16*i),tray_y+.027,0,.043,.12,ton)

def chair(o,w,d,h,seed):
 seat=min(.47,h*.51);t=.065
 for sx in (-1,1):
  for sz in (-1,1):o.poutre((sx*w*.41,t*.5,sz*d*.39),(sx*w*.37,seat,sz*d*.33),t,ASH,BOIS)
 o.taille_douce((0,seat-.023,0),(w,.066,d),OAK,BOIS,coupe=.017)
 o.taille_douce((0,seat+.012,0),(w*.90,.038,d*.86),INDIGO if seed%2 else TEAL,ÉTOFFE,coupe=.009)
 for sx in (-1,1):o.poutre((sx*w*.40,seat,-d*.40),(sx*w*.42,h,-d*.41),t,ASH,BOIS)
 o.bloc((0,h-.065,-d*.41),(w,.115,t),ASH,BOIS)
 for i in range(3):o.poutre((w*(i-1)*.21,seat,-d*.41),(w*(i-1)*.22,h-.12,-d*.41),.039,ASH,BOIS)

def tall_storage(o,w,d,h,kind,seed):
 t=min(.07,w*.05);base=.10
 for sx in (-1,1):
  for sz in (-1,1):o.taille_douce((sx*(w/2-t),base/2,sz*(d/2-t)),(t*.9,base,t*.9),OAK,BOIS,coupe=.01)
 for sx in (-1,1):o.bloc((sx*(w/2-t/2),(base+h)/2,0),(t,h-base,d),ASH,BOIS)
 o.bloc((0,(base+h)/2,-d/2+t/2),(w-2*t,h-base,t),OAK,BOIS)
 for yy in (base+t/2,h-t/2):o.taille_douce((0,yy,0),(w,t,d),WARM,BOIS,coupe=.013)
 if kind=='armoire':
  for sx in (-1,1):
   x=sx*(w-t)*.24;ww=(w-2*t)*.46;y=(base+h)/2
   o.bloc((x,y,d/2-t/2),(ww,h-base-2*t,t),WARM,BOIS)
   for off in (-.21,.19):
    panel(o,x,y+off*(h-base),d/2+.004,ww*.83,(h-base)*.33,INDIGO if seed%2 else TEAL)
   o.boule((x-sx*ww*.35,y,d/2+.043),(.049,.049,.043),COPPER,LAITON,10,5)
 else:
  n=4 if h>1.6 else 3
  for j in range(n):
   yy=base+t+(h-base-2*t)*j/n;o.bloc((0,yy-t/2,0),(w-2*t,t,d-t),ASH,BOIS)
   nstack=3 if w>=1.2 else 2
   for i in range(nstack):
    dw=(w-2*t)/nstack*.8;xx=(i-(nstack-1)/2)*(w-2*t)/nstack
    hh=.06+.012*((seed+j+i)%3)
    for layer in range(2+(seed+i+j)%2):folded(o,xx,yy+layer*hh,d*.02,dw,d*.64,hh,[INDIGO,TEAL,LINEN,RED,MUSTARD][(seed+i+j+layer)%5])

def washstand(o,w,d,h):
 for sx in (-1,1):
  for sz in (-1,1):o.poutre((sx*w*.40,.04,sz*d*.39),(sx*w*.37,h*.76,sz*d*.34),.07,ASH,BOIS)
 o.taille_douce((0,h*.77,0),(w,h*.09,d),WARM,BOIS,coupe=.02)
 r=min(w,d)*.33;yy=h*.82
 # Lathed ceramic basin with visible inner bowl and foot; upper flange rests on support.
 rings=[(yy,r*.54),(yy+.045,r*.77),(yy+.14,r),(yy+.168,r*.94),(yy+.168,r*.78),(yy+.095,r*.64),(yy+.055,r*.48)]
 n=24
 def q(i,j):y,rad=rings[i];a=math.tau*j/n;return(rad*math.cos(a),y,rad*math.sin(a))
 for i in range(len(rings)-1):
  for j in range(n):o.face([q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)],TEAL if i<4 else LINEN,ÉMAIL)
 o.face([q(len(rings)-1,j) for j in range(n)],LINEN,ÉMAIL)

def props_table(o,w,d,h,seed):
 # Iron shears in closed rest position: two fixed blunt blades and connected handles.
 folded(o,-w*.19,h,d*.03,w*.39,d*.52,.032,INDIGO);folded(o,-w*.19,h+.032,d*.03,w*.37,d*.48,.023,LINEN)
 for i,col in enumerate((TEAL,RED,MUSTARD)):spool(o,w*(.20+i*.12),h,-d*.25,.035,.092,col)
 x=w*.25;z=d*.12;y=h+.019
 for sx in (-1,1):
  o.poutre((x,y,z),(x+w*.15,y+.004,z+sx*.045),.018,'80898a',FER)
  o.fut((x,y,z),(x-w*.07,y,z+sx*.07),.011,.012,'816847',LAITON,8)
  for j in range(12):
   a=math.tau*j/12;b=math.tau*(j+1)/12
   def q(u):return(x-w*.08+.041*math.cos(u),y,z+sx*.075+.032*math.sin(u))
   o.fut(q(a),q(b),.009,.009,COPPER,LAITON,6)
 o.boule((x,y+.012,z),(.036,.024,.036),ASH,BOIS,10,5)

def furniture(d,item,index,y,level):
 k=item['kind'];x,_,z=item['position'];w,p,h=item['size'];a=-math.radians(item['yaw_deg']);seed=16000+index;pal=Palette(ossature=ASH if index%3 else OAK,panneau=WARM,sombre=OAK,metal=COPPER,tissu=[INDIGO,TEAL,RED][(level+index)%3],contraste=LINEN)
 # The shared module contributes its independently measured, seeded structure.
 # Keep hand-built equipment and props in separate original mesh lots.
 s=None
 if k in ('coffre','coffres_tissu'):s=Meuble('rangement','coffre',w,p,h,seed,pal)
 elif k in ('etabli','bureau','table'):s=Meuble('table','etabli' if k=='etabli' else 'treteaux',w,p,h,seed,pal)
 elif k=='lit':s=Meuble('lit','montants' if level==1 else 'alcove',w,p,max(.90,h),seed,pal)
 elif k=='bibliotheque':s=Meuble('rangement','etagere',w,p,h,seed,pal)
 if s is not None:
  mesh_name,_=placer(d,s,x,z,y=y,angle=a)
  if k=='lit':
   # Local repair only: four timber cross slats bridge the measured mattress-to-rail gap.
   # Same previously generated series, exact dimensions, pose, rails and textiles retained.
   t=max(.026,min(.105,min(w,p)*structure(s)['section']))
   haut_lit=min(.51,s.hauteur*.39);ep=min(.12,haut_lit*.23)
   bottom=haut_lit-.15*ep-.024;top=haut_lit+.001
   m=d.lots[mesh_name[:-2]]
   for z0 in (-p*.30,-p*.10,p*.10,p*.30):
    m.bloc((0,(bottom+top)*.5,z0),(w-1.6*t,top-bottom,.112),pal.sombre,BOIS)
  o=d.lot(f'Garnitures{index:03d}','Textiles et petits objets')
  with o.repere(x,y,z,a):
   if k in ('etabli','bureau','table'):props_table(o,w,p,h,seed)
   elif k=='bibliotheque':
    q=structure(s);t=max(.026,min(.105,min(w,p)*q['section']));feet=min(.10,h*.08)
    for i in range(q['n']-1):
     yy=feet+(h-feet-t)*(i/(q['n']-1))+t
     # Stacks at the front of the shelf, clear of the divider and diagonal rear braces.
     dw=w*.29;xx=(-1 if i%2 else 1)*w*.17
     for j in range(2):folded(o,xx,yy+j*.046,p*.10,dw,p*.50,.046,[INDIGO,LINEN,TEAL,RED][(i+j+seed)%4])
   elif k=='coffre' and h>.58:folded(o,0,h,0,w*.51,p*.58,.06,LINEN)
   elif k=='lit':
    # Native bed assembly already carries its own mattress and linen. Leave the bedding clear.
    del d.lots[f'Garnitures{index:03d}']
   else:del d.lots[f'Garnitures{index:03d}']
  return signature_structure(s)
 o=d.lot(f'MobilierTextile{index:03d}','Atelier original')
 with o.repere(x,y,z,a):
  if k=='metier_tisser':loom(o,w,p,h)
  elif k=='chaise':chair(o,w,p,h,seed)
  elif k in ('armoire','rayonnage','rangement_outils','vitrine'):tall_storage(o,w,p,h,k,seed)
  elif k=='comptoir':
   # Solid counter with recessed framed textile samples and joined base feet.
   t=.075;o.bloc((0,h*.49,0),(w*.94,h*.84,p*.91),OAK,BOIS)
   for sx in (-1,1):o.bloc((sx*w*.42,.068,0),(.14,.136,p*.90),ASH,BOIS)
   o.taille_douce((0,h-.054,0),(w,.108,p),WARM,BOIS,coupe=.022)
   for sx in (-1,1):panel(o,sx*w*.23,h*.515,p*.455,w*.39,h*.64,[INDIGO,TEAL][(index+sx)%2])
   for j in range(3):folded(o,(j-1)*w*.28,h,0,w*.23,p*.65,.05,[INDIGO,RED,LINEN][j])
  elif k=='lavoir':washstand(o,w,p,h)
  else:raise ValueError(k)
 box=item['bbox'];d.bloc(((box[0]+box[2])/2,y+h/2,(box[1]+box[3])/2),(box[2]-box[0],h,box[3]-box[1]))
 return 'custom:'+k


class Baie(BaieCourte):
    # Ces travées longent les degrés, des cloisons ou le mobilier intégré.
    fixes = frozenset("E16W"+code for code in "011 022 023 031 111 112 122 123 132 211 212 223".split())


def shell_wall(d,key,y,h):
 x,z,l,a=key;ground=abs(y)<.01;level=0 if ground else 1 if y<4 else 2;case=0 if a==pi else 2 if a==0 else 1 if a<0 else 3
 count=5 if case==0 else 4 if case==2 else 3;pas=l/count;windows=[]
 sy=HEIGHTS[1]/3.11;sx=W/16.64;sz=D/10.24
 for i in range(count):
  u=(i+.5)*pas-l/2
  if case==0 and ground and i==count//2:windows.append(huis(0,*DOOR,ferme=True,modele='E16Seuil',couleur=ASH));continue
  ww=1.34*(sx if case in (0,2) else sz);wh=(1.481 if ground else 1.376)*sy;cy=(1.937 if ground else 1.548)*sy
  windows.append(Baie(u,ww,cy,wh,'clos' if (i+case*3+level*5)%9==2 else 'jour',f'E16W{level}{case}{i}',TEAL if level!=2 else INDIGO))
 mur(d,x,z,l,h,y=y,a=a,baies=windows,ton=IVORY if ground or level==2 else BLUEWALL,mat=CHAUX,ep=.16,bois=ASH,lambris=.92 if ground else .80,lisse=True)

def room_walls(d,r,y,height,shell,level):
 x0,z0,x1,z1=r['rect'];mx,mz=ctr(r['rect']);door=r['door'];dx,dz=door['point'];ep=.13
 sides=[('west',x0+ep/2,mz,z1-z0,-pi/2),('east',x1-ep/2,mz,z1-z0,pi/2),('rear',mx,z0+ep/2,x1-x0,0.),('front',mx,z1-ep/2,x1-x0,pi)]
 skip={'west':abs(x0-shell[0])<.001,'east':abs(x1-shell[2])<.001,'rear':abs(z0-shell[1])<.001,'front':abs(z1-shell[3])<.001}
 for side,x,z,l,a in sides:
  if skip[side]:continue
  doors=[];u0=None
  if door['side']==side:
   u=(dx-x)*cos(a)+(dz-z)*math.sin(a);u=max(-l/2+.79,min(l/2-.79,u));u0=u;doors=[huis(u,door['width']+.02,min(2.40,height-.28),couleur=ASH)]
  mur(d,x,z,l,height,y=y,a=a,baies=doors,ton=BLUEWALL if level==1 else IVORY,mat=CHAUX,ep=ep,bois=ASH,lambris=.81,lisse=True,cloison=True)
  # Both sides of the partition have matching dado and distinct textile samples. Avoid aperture edges.
  if l>2.65 and side in ('east','west'):
   o=d.lot('CadresTextiles','Textiles et petits objets')
   for face in (-1,1):
    with o.repere(x,y,z,a if face==1 else a+pi):
     for u in (-l*.24,l*.24):
      if u0 is not None and abs(u-face*u0)<1.02:continue
      panel(o,u,1.63,ep/2+.036,.56,.82,[INDIGO,TEAL,RED][(level+(u>0))%3])

def escalier_ouvert(d,x0,x1,z,w,y,*,bas,n,couleur=ASH):
 """Native open-stringer flight adapted to a U. The crossbeam is in landing
 thickness and leaves lower headroom free. No vertical panel across opening."""
 sens=1 if x1>x0 else -1;t=abs(x1-x0);h=y-bas;assert t/n>=.258 and h/n<=.202 and w>=1.173
 m=d.lot('Degres','Charpente');d.rampe((x0,bas+.001,z),(x1,y+.001,z),w)
 with m.repere(x0,bas,z,0 if sens>0 else pi):
  pas=t/n
  for i in range(n):
   u=pas*(i+.5);v=(i+1)*h/n
   lame(m,(u-.013,v-.03,0),(pas+.028,.061,w-.017),couleur)
   m.bloc((u-pas*.5+.011,v-h/(2*n)-.042,0),(.046,h/n-.021,w-.061),OAK,BOIS)
   for s in (-1,1):m.disque(u-pas*.5+.033,v-.097,s*(w*.5-.024),.017,COPPER,LAITON,8,.013)
  for s in (-1,1):
   v=s*(w*.5-.058)
   for k,ep,c in [(-.106,.198,OAK),(.132,.052,couleur),(.944,.065,COPPER),(1.021,.096,couleur)]:m.poutre((0,k,v),(t,k+h,v),ep,c,BOIS if c!=COPPER else LAITON,ep*.97)
   for i in range(n+1):
    k=i/n
    if i%5==0 or i==n:
     m.taille_douce((t*k,h*k+.509,v),(.119,1.228,.12),OAK,BOIS)
     m.boule((t*k,h*k+1.141,v),(.071,.083,.071),COPPER,LAITON,10,5)
    else:
     for j in (0,.5):
      a=(i-.5+j)/n;m.bloc((a*t,a*h+.578,v),(.052,.798,.051),couleur,BOIS)
   d.bloc(((x0+x1)/2,bas+(h+1.14)*.5,z+sens*v),(t+.075,h+1.122,.096),plan=False)
  m.bloc((t-.05,h-.18,0),(.1,.20,w),OAK,BOIS);d.bloc((x1-sens*.05,y-.18,z),(.1,.20,w),plan=False)

def rail(d,key,x,z,y,w,a=0.):
 o=d.lot(key,'Charpente')
 with o.repere(x,y,z,a):garde(o,w,barre=ASH)
 d.bloc((x,y+.53,z),(w if not a else .105,1.06,.105 if not a else w),plan=False)

def verifier(d):
 p=d.plan;assert p['id']==ENTRANCE and p['format']=='aincrad.interieur/1' and p['pieces'] and p['stations'] and p['vues']
 assert len(p['volees'])==4 and all(v[-1]>=1.173 for v in p['volees'])
 assert all(o.faces and len(o.uv2)==len(o.sommets) for o in d.lots.values())
 assert len(d._variantes_mobilier)>=15

def construire():
 b=json.loads(Path(__file__).with_name('e00016_blueprint.json').read_text(encoding='utf-8'));assert b['origin']==ORIGIN and b['status']=='blueprint_checked' and b['role']=='couturier'
 d=Interieur(ENTRANCE,'Atelier des Fils d’Indigo','Porte de l’atelier textile aux fils bleus',SEUIL,DEHORS,ambiance='boutique',recul=2.7)
 d.plan.update(court='Fils d’Indigo',largeur_entree=DOOR[0]*.5+.25,largeur_sortie=DOOR[0]*.5+.30,accueil=.85,portee=3.45,regard=0.,superpose=True)
 d.plan['axe']=[[0.,0.],[0.,-.85],[.08,-5.95],[.08,-9.5]]
 shell=tuple(b['shell']);midz=(shell[1]+shell[3])/2
 walls=[(0.,-.08,W-.16,pi),(0.,-D+.08,W-.16,0.),(-W/2+.08,midz,D-.16,-pi/2),(W/2-.08,midz,D-.16,pi/2)]
 labels=[['Atelier de tissage','Boutique de tissus','Réserve de matières'],['Logis des compagnons','Patronage et coupe','Lingerie'],['Chambre du maître tailleur','Bureau des commandes','Stock de tissus finis']]
 sig=[];i=0
 for level,lev in enumerate(b['levels']):
  y=Y[level];height=HEIGHTS[level]
  for key in walls:shell_wall(d,key,y,height)
  floor=[shell] if level==0 else sub(shell,VOID)
  for k,r in enumerate(lev['rooms']):
   rect=tuple(r['rect']);floor=[q for p in floor for q in sub(p,rect)]
   tones=('a68764','c3a882','b99a72','d0b38b') if level else ('a89b89','c1b19b','9e998c','b6a792')
   sol(d,rect[0],rect[2],rect[1],rect[3],y=y,teintes=tones,mat=BOIS if level else GRÈS,module=(1.62,.21) if level else (.64,.47),joindre=.004)
   room_walls(d,r,y,height,shell,level);poutres(d,rect[0]+.10,rect[2]-.10,rect[1]+.10,rect[3]-.10,y+height-.24,fermer=False,ton=ASH,portee=1.45,aisseliers=False)
   cx,cz=ctr(rect);d.repere(labels[level][k],cx,cz,y)
   for item in r['furniture']:
    i+=1;sig.append(furniture(d,item,i,y,level))
   # Fabric samples at every work station, not loose crossing clutter.
   if level or k==1:
    rug=d.lot(f'Tapis{level}{k}','Textiles');runner(rug,cx,y+.018,cz,min(1.6,(rect[2]-rect[0])*.45),min(1.8,(rect[3]-rect[1])*.36),[INDIGO,TEAL,RED][k])
   suspension(d,cx,cz,y+height-.61,y+height-.23,taille=.49 if k==0 else .40,teinte='ffd9a1',niveau=2.5 if k==0 else 1.8,rayon=5.1,mouvement=.38)
   for station in r['stations']:
    u,v=station['point'];d.repere(station['kind'].replace('_',' ').capitalize(),u,v,y)
   dp=r['door']['point'];target=r['furniture'][0]['position'];vx,vz=cx,cz
   if r['door']['side']=='rear':vx,vz=dp[0],dp[1]+.53
   if r['door']['side']=='front':vx,vz=dp[0],dp[1]-.53
   if r['door']['side']=='east':vx,vz=dp[0]-.53,dp[1]
   if r['door']['side']=='west':vx,vz=dp[0]+.53,dp[1]
   # Angles libres des chambres et tables de travail, à hauteur des yeux.
   if (level,k)==(1,0):
    d.vue('piece_1_0',(-5.13,y+1.66,-1.23),(-3.14,y+1.22,-5.61),74,niveau=level)
   elif (level,k)==(2,1):
    d.vue('piece_2_1',(4.76,y+1.66,-5.23),(2.96,y+1.17,-.87),74,niveau=level)
   elif (level,k)==(1,1):
    d.vue('piece_1_1',(2.06,y+1.66,-4.76),(4.34,y+1.16,-.95),74,niveau=level)
   else:
    d.vue(f'piece_{level}_{k}',(vx,y+1.66,vz),(cx*.30+target[0]*.70,y+1.30,cz*.25+target[2]*.75),74,niveau=level)
  for q in floor:sol(d,q[0],q[2],q[1],q[3],y=y,teintes=('9e8d75','b4a58c','c5b392','938577') if level else ('8b9490','afae9f','a29c8f','c4b8a0'),mat=BOIS if level else GRÈS,module=(1.94,.27) if level else (.58,.44),joindre=.006)
  for z in (-3.05,-6.8,-9.44):suspension(d,.08,z,y+height-.62,y+height-.21+(.011 if level==2 else 0.),taille=.35,teinte='ffdeb7',niveau=1.65,rayon=4.5,mouvement=.27)
  d.repere('Galerie des métiers',.08,-6.26,y)
 # Rail at start/arrival ends: both flights have their own approach from x<.88.
 # The turning deck has collision floor and plan at its real half-storey elevation.
 for level,counts in enumerate(((9,10),(8,9))):
  bas=Y[level];top=Y[level+1];mid=bas+(top-bas)*counts[0]/sum(counts)
  escalier_ouvert(d,SX0,SX1,SZ0,SW,mid,bas=bas,n=counts[0])
  escalier_ouvert(d,SX1,SX0,SZ1,SW,top,bas=mid,n=counts[1])
  sol(d,SX1,SX1+SLAND,SZ0-SW/2,SZ1+SW/2,y=mid,teintes=('aa8459','bc9e72','99744f'),mat=BOIS,module=(.9,.19),joindre=.004)
  rail(d,f'GardeInter{level}',SX1+SLAND+.05,(SZ0+SZ1)/2,mid,SZ1-SZ0+SW,pi/2)
  for z in (SZ0-SW/2-.055,SZ1+SW/2+.055):rail(d,f'GardeInter{level}{int(z<-9)}',SX1+SLAND/2,z,mid,SLAND)
 for level in (1,2):
  y=Y[level]
  for z in (VOID[1]-.055,VOID[3]+.055):rail(d,f'GardeEtage{level}{int(z<-9)}',(VOID[0]+VOID[2])/2,z,y,VOID[2]-VOID[0])
  rail(d,f'GardeBout{level}',VOID[2]+.055,(VOID[1]+VOID[3])/2,y,VOID[3]-VOID[1],pi/2)
  if level==2:rail(d,'GardeHautPied',SX0-.055,SZ0,y,SW,pi/2)
 d.lot('Plafond','Charpente').bloc((0,TOP-.10,midz),(W-.32,.20,D-.32),OAK,BOIS);d.bloc((0,TOP-.10,midz),(W-.32,.20,D-.32),plan=False)
 d.vue('entree',(0,1.66,-.85),(.08,1.42,-6.5),70);d.vue('montee1',(SX0-.57,1.66,SZ0),(SX1,2.85,SZ0),72)
 d.vue('montee2',(SX0-.57,Y[1]+1.66,SZ0),(SX1,Y[1]+2.7,SZ0),72,niveau=1)
 print('E00016 meubles',len(sig),'variantes partagees',len(d._variantes_mobilier),'signatures structures',len(set(v for v in sig if not v.startswith('custom:'))),flush=True)
 # Explicit authored fixture: all 50 stations, four U-flights and reverse.
 # Horizontal capsule witness retained; flight transitions require native QA.
 d.plan['parcours']=[
  [0, -0.85, 0.0],
  [0.44999999999999996, -5.85, 0.0],
  [0.8999999999999999, -6.0, 0.0],
  [2.85, -6.0, 0.0],
  [3.15, -5.55, 0.0],
  [1.9782, -1.0721, 0.0],
  [3.4466, -1.5454, 0.0],
  [3.62405, -2.89025, 0.0],
  [5.2743, -3.35, 0.0],
  [5.2826, -1.6465, 0.0],
  [2.2156, -4.5539, 0.0],
  [3.15, -5.3999999999999995, 0.0],
  [3.0, -5.85, 0.0],
  [2.6999999999999997, -6.0, 0.0],
  [0.08, -6.26, 0.0],
  [-1.95, -6.0, 0.0],
  [-2.25, -5.7, 0.0],
  [-1.9704, -4.6621, 0.0],
  [-1.8824, -3.0231, 0.0],
  [-3.54405, -2.89025, 0.0],
  [-4.851, -1.4434, 0.0],
  [-2.0373, -1.1364, 0.0],
  [-4.7702, -4.45, 0.0],
  [-2.85, -5.1, 0.0],
  [-1.95, -6.0, 0.0],
  [-0.44999999999999996, -6.6, 0.0],
  [-0.3, -6.8999999999999995, 0.0],
  [-0.3, -8.549999999999999, 0.0],
  [-0.75, -8.7, 0.0],
  [-5.3093, -7.55, 0.0],
  [-5.159, -9.3469, 0.0],
  [-3.54405, -8.70965, 0.0],
  [-3.1694, -9.226, 0.0],
  [-1.7538, -8.2872, 0.0],
  [-0.44999999999999996, -9.15, 0.0],
  [0.31, -9.745, 0.0],
  [4.24, -9.745, 1.6073498865789475],
  [4.24, -8.355, 1.6073498865789475],
  [0.31, -8.355, 3.393294205],
  [0.08, -6.26, 3.393294205],
  [-1.95, -7.199999999999999, 3.393294205],
  [-2.85, -7.199999999999999, 3.393294205],
  [-3.0, -7.6499999999999995, 3.393294205],
  [-2.85, -7.949999999999999, 3.393294205],
  [-1.8104, -8.7704, 3.393294205],
  [-2.2549, -9.1164, 3.393294205],
  [-3.54405, -9.023900000000001, 3.393294205],
  [-5.3317, -9.0551, 3.393294205],
  [-3.57, -9.285, 3.393294205],
  [-3.4499999999999997, -7.949999999999999, 3.393294205],
  [-2.6999999999999997, -7.05, 3.393294205],
  [-1.65, -6.45, 3.393294205],
  [-1.47, -6.0, 3.393294205],
  [-1.47, -5.15, 3.393294205],
  [-1.98, -4.95, 3.393294205],
  [-2.86, -4.97, 3.393294205],
  [-3.9387, -5.0097, 3.393294205],
  [-3.54405, -3.20445, 3.393294205],
  [-5.169, -2.9147, 3.393294205],
  [-3.2876, -1.3087, 3.393294205],
  [-2.9, -3.95, 3.393294205],
  [-1.45, -4.76, 3.393294205],
  [-1.46, -5.87, 3.393294205],
  [-1.46, -6.6, 3.393294205],
  [1.5, -6.6, 3.393294205],
  [3.8592, -1.2445, 3.393294205],
  [4.8907, -1.3566, 3.393294205],
  [3.62405, -3.20445, 3.393294205],
  [2.9688, -4.9889, 3.393294205],
  [5.1643, -4.9193, 3.393294205],
  [2.4, -5.25, 3.393294205],
  [1.3499999999999999, -6.75, 3.393294205],
  [0.44999999999999996, -7.5, 3.393294205],
  [0.31, -9.745, 3.393294205],
  [4.24, -9.745, 4.776247663823529],
  [4.24, -8.355, 4.776247663823529],
  [0.31, -8.355, 6.332070305],
  [0.08, -6.26, 6.332070305],
  [0.75, -6.45, 6.332070305],
  [2.85, -6.45, 6.332070305],
  [3.15, -6.1499999999999995, 6.332070305],
  [3.0, -5.7, 6.332070305],
  [1.6301, -4.9315, 6.332070305],
  [2.2101, -2.6241, 6.332070305],
  [1.95, -1.7999999999999998, 6.332070305],
  [3.905, -1.444, 6.332070305],
  [3.62405, -3.1354, 6.332070305],
  [5.1259, -3.2816, 6.332070305],
  [3.0, -6.3, 6.332070305],
  [2.85, -6.45, 6.332070305],
  [-4.95, -6.45, 6.332070305],
  [-5.1, -6.0, 6.332070305],
  [-4.95, -5.7, 6.332070305],
  [-1.8193, -3.3168, 6.332070305],
  [-2.2337, -4.7922, 6.332070305],
  [-3.54405, -3.1354, 6.332070305],
  [-3.2428, -1.4398, 6.332070305],
  [-5.5283, -1.5472, 6.332070305],
  [-5.1, -6.3, 6.332070305],
  [-3.9, -7.35, 6.332070305],
  [-4.05, -7.8, 6.332070305],
  [-4.999, -8.117, 6.332070305],
  [-3.2, -9.26, 6.332070305],
  [-3.54405, -8.9548, 6.332070305],
  [-2.0481, -8.6462, 6.332070305],
  [-1.8288, -9.6306, 6.332070305],
  [-3.3, -8.25, 6.332070305],
  [-3.5999999999999996, -7.6499999999999995, 6.332070305],
  [-3.5999999999999996, -7.199999999999999, 6.332070305],
  [-3.3, -7.05, 6.332070305],
  [-0.44999999999999996, -7.05, 6.332070305],
  [0.31, -8.355, 6.332070305],
  [4.24, -8.355, 4.776247663823529],
  [4.24, -9.745, 4.776247663823529],
  [0.31, -9.745, 3.393294205],
  [0.44999999999999996, -7.5, 3.393294205],
  [1.3499999999999999, -6.75, 3.393294205],
  [2.4, -5.25, 3.393294205],
  [5.1643, -4.9193, 3.393294205],
  [2.9688, -4.9889, 3.393294205],
  [3.62405, -3.20445, 3.393294205],
  [4.8907, -1.3566, 3.393294205],
  [3.8592, -1.2445, 3.393294205],
  [1.5, -6.6, 3.393294205],
  [-1.46, -6.6, 3.393294205],
  [-1.46, -5.87, 3.393294205],
  [-1.45, -4.76, 3.393294205],
  [-2.9, -3.95, 3.393294205],
  [-3.2876, -1.3087, 3.393294205],
  [-5.169, -2.9147, 3.393294205],
  [-3.54405, -3.20445, 3.393294205],
  [-3.9387, -5.0097, 3.393294205],
  [-2.86, -4.97, 3.393294205],
  [-1.98, -4.95, 3.393294205],
  [-1.47, -5.15, 3.393294205],
  [-1.47, -6.0, 3.393294205],
  [-1.65, -6.45, 3.393294205],
  [-2.6999999999999997, -7.05, 3.393294205],
  [-3.4499999999999997, -7.949999999999999, 3.393294205],
  [-3.57, -9.285, 3.393294205],
  [-5.3317, -9.0551, 3.393294205],
  [-3.54405, -9.023900000000001, 3.393294205],
  [-2.2549, -9.1164, 3.393294205],
  [-1.8104, -8.7704, 3.393294205],
  [-2.85, -7.949999999999999, 3.393294205],
  [-3.0, -7.6499999999999995, 3.393294205],
  [-2.85, -7.199999999999999, 3.393294205],
  [-1.95, -7.199999999999999, 3.393294205],
  [0.08, -6.26, 3.393294205],
  [0.31, -8.355, 3.393294205],
  [4.24, -8.355, 1.6073498865789475],
  [4.24, -9.745, 1.6073498865789475],
  [0.31, -9.745, 0],
  [-0.44999999999999996, -9.15, 0.0],
  [-1.7538, -8.2872, 0.0],
  [-3.1694, -9.226, 0.0],
  [-3.54405, -8.70965, 0.0],
  [-5.159, -9.3469, 0.0],
  [-5.3093, -7.55, 0.0],
  [-0.75, -8.7, 0.0],
  [-0.3, -8.549999999999999, 0.0],
  [-0.3, -6.8999999999999995, 0.0],
  [-0.44999999999999996, -6.6, 0.0],
  [-1.95, -6.0, 0.0],
  [-2.85, -5.1, 0.0],
  [-4.7702, -4.45, 0.0],
  [-2.0373, -1.1364, 0.0],
  [-4.851, -1.4434, 0.0],
  [-3.54405, -2.89025, 0.0],
  [-1.8824, -3.0231, 0.0],
  [-1.9704, -4.6621, 0.0],
  [-2.25, -5.7, 0.0],
  [-1.95, -6.0, 0.0],
  [0.08, -6.26, 0.0],
  [2.6999999999999997, -6.0, 0.0],
  [3.0, -5.85, 0.0],
  [3.15, -5.3999999999999995, 0.0],
  [2.2156, -4.5539, 0.0],
  [5.2826, -1.6465, 0.0],
  [5.2743, -3.35, 0.0],
  [3.62405, -2.89025, 0.0],
  [3.4466, -1.5454, 0.0],
  [1.9782, -1.0721, 0.0],
  [3.15, -5.55, 0.0],
  [2.85, -6.0, 0.0],
  [0.8999999999999999, -6.0, 0.0],
  [0.44999999999999996, -5.85, 0.0],
  [0, -0.85, 0.0],
 ]
 verifier(d);return d
