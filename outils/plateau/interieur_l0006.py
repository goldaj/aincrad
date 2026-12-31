"""L0006 - original painter's studio; no canonical persons or pictures."""
from math import sin,cos,pi,tau,sqrt,exp,atan2
from pathlib import Path
import sys,json,bpy
ICI=Path(__file__).resolve().parent;sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur,cercle,cadre,exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import Baie,mur,huis,sol,poutres,garde,escalier,lanterne
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,PATE,melange
from mobilier_variantes import Meuble,Palette,placer
CLE='l0006';SCENE='PortraitsL0006';ID=300006
W,D=13.075967351,8.292686189;H0,H=4.266431180,3.488800601;H2=H0+H;CX=0.
SEUIL=(3413.000399412,2867.352960839);DEHORS=(.923879575,-.382683329);DOOR_W,DOOR_H=2.587718239,3.031494814
SX,SY,SZ=1.401797529,1.053699970,1.315464180
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
DETAIL='--baseline' not in sys.argv
NOYER='664638';PIN='c5a077';BRUN='56413c';BLEU='456579';BLEU_D='364552';TERRA='a65e45';LINO='e5d4b8';OR='b99a61';VERT='788660';OCHRE='bd9858';FER_D='464343';ROUGE='914e42';OLIVE='69754a'
PAV=('cbbbaa','afafa6','bda99a','c9b8a4');PARQ=('a88e72','b49a7e','baa48c','9c866f');WORK=Palette(BRUN,PIN,BLEU,OR,TERRA,LINO);HOME=Palette(NOYER,'c2ab86',BLEU_D,OR,VERT,LINO)
def plank(m,p,size,t=PIN,grain=0,r=.02):m.taille_douce(p,size,t,BOIS,coupe=r,k=grain)
def mix(a,b,t):
 t=max(0.,min(1.,t));return ''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (0,2,4))
def sh(a,t):return mix(a,'ffffff' if t>0 else '30302d',abs(t))
def in_ellipse(x,y,cx,cy,rx,ry):return ((x-cx)/rx)**2+((y-cy)/ry)**2<=1
def alpha_ellipse(x,y,cx,cy,rx,ry,soft=.08):
 v=(1-sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2))/soft+.50;v=max(0.,min(1.,v));return v*v*(3-2*v)

def pigment(x,y,mode):
 """Original hand-authored procedural composition in [−1,1]². Painterly shaded planes, no textures or external art."""
 n=.014*sin(79*x+27*y+mode)+.009*cos(117*y+41*x)
 if mode==3:
  # Twilight hillscape, distant ridges, lake and winding lane, no named locale.
  c=mix('e1b080','7cabc1',(y+1)*.5)
  if in_ellipse(x,y,.49,.55,.18,.18):c='f6d79a'
  for k,col in enumerate(('839c9a','6d877b','496e65')):
   ridge=.05-k*.17+.16*sin(x*3.1+k*.8)+.10*cos(x*9.2+k*1.1)
   if y<ridge:c=col
  if y<-.48+.08*sin(x*4.8):c=mix('476e78','72959b',max(0.,min(1.,(-y-.44)*2)))
  if abs(x-.28*sin(y*5.2))<.09+max(0.,-y-.63)*.28 and -.98<y<-.56:c='bdab83'
  for bx,by,sz in [(-.72,-.38,.26),(.62,-.52,.17),(-.49,-.50,.14)]:
   if by<y<by+sz and abs(x-bx)<(by+sz-y)*.34:c='364d43'
  return sh(c,n)
 bg=('344e59','634b51','55634f')[mode%3];c=sh(bg,.14*(1-(x*x+y*y)*.5)+n)
 x=(x-(-.015,.055,-.035)[mode%3])/(1.0,.90,1.08)[mode%3];y=(y-(0,.025,-.03)[mode%3])/(1.0,1.04,.94)[mode%3]
 # Draped chest/shoulders, linen collar and muted brooch.
 if in_ellipse(x,y,0,-.96,.97,.72):
  c=sh((BLEU,TERRA,OLIVE)[mode%3],.09*cos(20*x+10*y)+.06*(1-x))
  if -.96<y<-.40:
   collar=.19+.23*max(0.,-y-.40);c=mix(c,sh(LINO,n+.05*cos(25*x)),max(0.,min(1.,(collar-abs(x))/.06+.5)))
  if in_ellipse(x,y,.18,-.60,.07,.07):c=OR
 if in_ellipse(x,y,.02,-.26,.19,.32):c=sh('bf8e6e',n+.07*(1-x))
 # Hair mass distinct three silhouettes; softened face with shaded planes and small features.
 hx=(-.035,.035,-.02)[mode%3];skin=('dcb08f','ca967c','d0ae93')[mode%3];hair=('453530','704737','a7a5a2')[mode%3]
 c=mix(c,sh(hair,.12*cos(15*x+4*y)+n),alpha_ellipse(x,y,hx,.30,.48,.64 if mode!=2 else .57,.13))
 if mode==1 and (in_ellipse(x,y,-.44,-.15,.11,.44) or in_ellipse(x,y,.43,-.14,.11,.43)):c=sh(hair,.13*sin(42*y)+n)
 for ex in (-.39,.39):c=mix(c,sh(skin,-.12+n),alpha_ellipse(x,y,ex,.14,.075,.13,.24))
 face_alpha=alpha_ellipse(x,y,.013,.21,.365,.50,.12)
 if face_alpha>0:
  under=c
  c=sh(skin,.16*exp(-((x+.10)**2+(.18-y)**2)*7)-.18*max(0.,x)-.07*max(0.,-y)+n)
  for ex in (-.18,.16):
   c=mix(c,'8d6a5a',.19*exp(-((x-ex)/.125)**2-((y-.29)/.075)**2));c=mix(c,'d5b69a',.15*exp(-((x-ex)/.09)**2-((y-.19)/.06)**2))
  fringe=.54+.07*cos(9*x+mode);c=mix(c,sh(hair,.14*cos(22*x)+n),max(0.,min(1.,(y-fringe)/.045+.5)))
  for ex in (-.18,.16):
   c=mix(c,'76594a',alpha_ellipse(x,y,ex,.277,.123,.062,.27)*.62)
   c=mix(c,'ded6c9',alpha_ellipse(x,y,ex,.268,.110,.046,.26))
   c=mix(c,('4f5142','545f5c','474340')[mode%3],alpha_ellipse(x,y,ex,.27,.047,.046,.24))
   c=mix(c,'3a2f2c',alpha_ellipse(x,y,ex,.27,.022,.034,.25))
  for ex in (-.18,.16):
   if abs(x-ex)<.115 and abs(y-(.348+.038*cos((x-ex)*pi/.24)))<.022*(1-abs(x-ex)/.15):c=mix(c,hair,.76)
   if in_ellipse(x,y,ex-.012,.282,.010,.010):c='f7e9d8'
  if .01<y<.255:c=mix(c,sh(skin,.15),.6*exp(-((x-.010)/.045)**2));c=mix(c,sh(skin,-.25),.40*exp(-((x-.071)/.035)**2))
  if in_ellipse(x,y,.016,-.025,.075,.034):c=sh(skin,-.23)
  c=mix(c,'975d54',.65*alpha_ellipse(x,y,.015,-.125,.115,.031,.24))
  if abs(x-.015)<.103 and abs(y-(-.128+.009*cos(16*(x-.015))))<.009:c=mix(c,'633d39',.68)
  if in_ellipse(x,y,-.23,.035,.080,.045) or in_ellipse(x,y,.23,.035,.080,.045):c=mix(c,'bd7d69',.3)
  if mode==2 and -.23<y<-.08 and abs(x)<.23:c=mix(c,'bbb4aa',.30+.1*cos(31*x))
  if mode==2 and in_ellipse(x,y,.015,-.09,.145,.041):c=mix(c,'b9b2a7',.56+.07*cos(40*x))
  c=mix(under,c,face_alpha)
 if mode==1 and (in_ellipse(x,y,-.39,.025,.032,.045) or in_ellipse(x,y,.39,.025,.032,.045)):c=OR
 return sh(c,n)

def canvas(m,mode,w=.91,h=1.16,base=.79,z=.11,slope=.125,home_focus=False):
 def p(x,y,dz=0):return(x,y+base,z-y*slope+dz)
 # Continuous unpainted canvas back and closed edges, painted front tiled without overlays.
 m.face([p(-w/2,0,-.035),p(-w/2,h,-.035),p(w/2,h,-.035),p(w/2,0,-.035)],'ab9273',ÉTOFFE)
 corners=((-w/2,0),(w/2,0),(w/2,h),(-w/2,h))
 for (x,y),(xx,yy) in zip(corners,corners[1:]+corners[:1]):m.face([p(x,y,-.035),p(xx,yy,-.035),p(xx,yy),p(x,y)],'cfb994',ÉTOFFE)
 nx,ny=(max(24,round(56*w/.91)),max(28,round(72*h/1.16))) if DETAIL else (max(12,round(24*w/.91)),max(14,round(32*h/1.16)))
 def axis(parts):
  return [a+(b-a)*i/n for a,b,n in parts for i in range(n)]+[parts[-1][1]]
 if DETAIL and home_focus and mode!=3:
  # The secondary domestic portrait has a separate denser face grid; all hero canvases unchanged.
  xs=axis([(-1.,-.48,16),(-.48,.48,78),(.48,1.,16)]);ys=axis([(-1.,-.36,24),(-.36,.77,90),(.77,1.,10)])
 elif DETAIL and mode!=3 and w>=.9:
  # Allocate extra triangles only to central face, not the broad background.
  xs=axis([(-1.,-.48,12),(-.48,.48,54),(.48,1.,12)]);ys=axis([(-1.,-.36,18),(-.36,.77,64),(.77,1.,8)])
 else:xs=[-1+2*i/nx for i in range(nx+1)];ys=[-1+2*j/ny for j in range(ny+1)]
 for i in range(len(xs)-1):
  x0=w*.5*xs[i];x1=w*.5*xs[i+1]
  for j in range(len(ys)-1):
   y0=h*.5*(ys[j]+1);y1=h*.5*(ys[j+1]+1);col=pigment((xs[i]+xs[i+1])*.5,(ys[j]+ys[j+1])*.5,mode)
   xy=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)];ll=sqrt(1+slope*slope);normal=(0,slope/ll,1/ll)
   m.face([p(x,y) for x,y in xy],col,ÉTOFFE,uv=[(x/.84,y/.84) for x,y in xy],tons=[pigment(2*x/w,2*y/h-1,mode) for x,y in xy],normales=[normal]*4)
 # Thin stretching strips and staples, not an ornate separate frame.
 for e in (-1,1):
  m.poutre(p(e*w/2,0,-.020),p(e*w/2,h,-.020),.021,PIN,BOIS)
 if DETAIL:
  for y in (.075,h*.50,h-.075):
   for e in (-1,1):m.poutre(p(e*(w/2-.012),y,-.040),p(e*(w/2-.012),y+.024,-.040),.007,FER_D,FER)

def easel(m,mode):
 # A-frame and adjustable centre rail, canvas lower edge rests atop crossbar.
 for e in (-1,1):
  m.poutre((e*.50,0,.04),(e*.20,2.29,-.35),.085,NOYER,BOIS,.12)
  m.boule((e*.20,2.27,-.35),(.021,.021,.022),OR,LAITON,12,6)
 m.poutre((0,0,-.76),(0,2.27,-.35),.075,NOYER,BOIS,.10)
 m.poutre((-.45,.35,-.02),(.45,.35,-.02),.062,PIN,BOIS)
 m.poutre((0,.48,.04),(0,2.28,-.15),.065,NOYER,BOIS)
 m.poutre((-.21,2.27,-.35),(.21,2.27,-.35),.065,NOYER,BOIS);m.poutre((0,2.27,-.35),(0,2.28,-.15),.050,NOYER,BOIS)
 plank(m,(0,.748,.11),(1.05,.084,.25),PIN,0,.016)
 for e in (-1,1):m.poutre((e*.40,.65,-.08),(e*.40,.73,.11),.045,NOYER,BOIS)
 plank(m,(0,1.964,-.075),(.32,.08,.19),NOYER,0,.018)
 for y in (.73,1.46,2.02):m.boule((0,y,.10-.10*y),(.035,.035,.019),OR,LAITON,18,8)
 canvas(m,mode)
 if DETAIL:
  for e in (-1,1):m.poutre((e*.35,.776,.20),(e*.35,.806,.20),.010,OR,LAITON)

def artpanel(m,mode):
 # Gallery piece on low thin frame, distinct from tripod easel.
 canvas(m,mode,w=.71,h=.92,base=.10,z=.052,slope=0.)
 cadre(m,0,.56,.035,.83,1.04,.063,NOYER,profondeur=.08)
 if DETAIL:
  for x in (-.35,.35):m.boule((x,.56,.085),(.012,.012,.008),OR,LAITON,10,5)

def portrait_domestique(m,mode):
 canvas(m,mode,w=.71,h=.92,base=.10,z=.052,slope=0.,home_focus=True)
 cadre(m,0,.56,.035,.83,1.04,.063,NOYER,profondeur=.08)
 if DETAIL:
  for x in (-.35,.35):m.boule((x,.56,.085),(.012,.012,.008),OR,LAITON,10,5)


def brush(m,mode):
 # A small lay-flat brush; local origin base. Handle tapers to a copper ferrule and bristles.
 col=(ROUGE,BLEU,OR)[mode%3];m.poutre((-.15,.014,0),(.07,.014,0),.014,NOYER,BOIS)
 m.poutre((.07,.014,0),(.12,.014,0),.020,OR,LAITON)
 m.boule((.145,.014,0),(.046,.016,.024),col,ÉTOFFE,16,8)
 if DETAIL:
  for k in (-1,0,1):m.poutre((.12,.014,.007*k),(.183,.014,.007*k),.003,sh(col,.07*k),ÉTOFFE)

def palette(m,mode):
 # Rounded palette with off-centre thumb-hole, actual ring mesh linking inner and outer rims.
 n=40 if DETAIL else 20
 def ring(k,inner,y):
  a=tau*k/n;return((-.16+.057*cos(a)) if inner else .40*cos(a),y,(.10+.050*sin(a)) if inner else .24*sin(a))
 for k in range(n):
  j=(k+1)%n;m.face([ring(k,False,.055),ring(k,True,.055),ring(j,True,.055),ring(j,False,.055)],PIN,BOIS)
  m.face([ring(k,False,0),ring(j,False,0),ring(j,True,0),ring(k,True,0)],NOYER,BOIS)
  for i in (False,True):
   ps=[ring(k,i,0),ring(j,i,0),ring(j,i,.055),ring(k,i,.055)];m.face(ps[::-1] if i else ps,PIN,BOIS)
 for i,col in enumerate(('ddc5a1','a44b43','cfa255','536f80','738358','6c4a49')):
  a=-.42+i*.38;x=.31*cos(a);z=.176*sin(a);m.boule((x,.07,z),(.042,.017,.032),col,PATE,18 if DETAIL else 10,8)
  if DETAIL:m.boule((x-.017,.083,z+.008),(.023,.007,.020),sh(col,.14),PATE,12,6)
 with m.repere(-.09,.056,-.12,.18):brush(m,mode)

def pigment_bowl(m,mode):
 col=('bd965a','9d5a50','5e7f91','9aa17a')[mode%4]
 tour(m,(0,0,0),[(0,.068),(.017,.094),(.045,.109),(.105,.119),(.122,.108),(.122,.087),(.066,.065),(.032,.063)],'d6c6aa',ÉMAIL,32,boucher=True,nuance=.025)
 # Matte powder in bowl inside lip, gently roughened polygon mountain.
 n=28 if DETAIL else 14
 for i in range(n):
  a,b=tau*i/n,tau*(i+1)/n;m.face([(0,.106,0),(.082*sin(a),.095+.006*cos(4*a),.082*cos(a)),(.082*sin(b),.095+.006*cos(4*b),.082*cos(b))],sh(col,.035*sin(i*1.8)),PATE)
 if DETAIL:
  for j in range(13):
   a=2.399963*j;r=.05*sqrt((j+.5)/13);m.boule((r*cos(a),.105+.005*cos(j),r*sin(a)),(.008,.003,.006),sh(col,.1*cos(j)),PATE,8,4)

def paintbox(m,mode):
 w,d,h=.95,.55,.19
 plank(m,(0,.028,0),(w,.056,d),NOYER,0,.015)
 for e in (-1,1):
  plank(m,(e*(w/2-.027),h*.45,0),(.054,h-.04,d),PIN,2,.014)
  plank(m,(0,h*.45,e*(d/2-.027)),(w-.11,h-.04,.054),PIN,0,.014)
 for i in (-1,0,1):
  with m.repere(i*.26,.057,0):pigment_bowl(m,(i+mode+1)%4)
 # Open lid on hinge, vertical slight back tilt avoided; hinge attaches to base rear.
 plank(m,(0,.405,-d/2+.023),(w,.49,.063),NOYER,0,.022)
 for x in (-.23,.23):
  m.poutre((x-.04,.162,-d/2),(x+.04,.162,-d/2),.016,OR,LAITON)
 if DETAIL:
  for x in (-.32,.32):m.boule((x,.28,-d/2+.057),(.015,.015,.008),OR,LAITON,12,6)

def posa_seat(m,mode):
 # Broad scrolled chaise, asymmetric arm and cushion surface; seat for portrait sitter.
 w,d=1.65,.78
 for x in (-.66,.66):
  for z in (-.29,.29):tour(m,(x,0,z),[(0,.048),(.06,.069),(.18,.044),(.37,.066),(.43,.055)],NOYER,BOIS,24,boucher=True,nuance=.03)
 plank(m,(0,.43,0),(w-.08,.14,d-.03),NOYER,0,.032)
 m.taille_douce((0,.57,0),(w-.07,.18,d-.05),BLEU,ÉTOFFE,coupe=.08,k=0)
 plank(m,(0,.83,-.32),(w-.13,.68,.11),NOYER,0,.045)
 m.taille_douce((0,.86,-.24),(w-.24,.54,.16),BLEU_D,ÉTOFFE,coupe=.072,k=0)
 for e in (-1,1):
  m.poutre((e*.72,.45,.27),(e*.72,.82,.22),.05,NOYER,BOIS)
  m.courbe([(e*.72,.84,-.25),(e*.73,.89,-.06),(e*.73,.83,.21)],.052,NOYER,BOIS,10)
 if DETAIL:
  m.courbe([(-.70,.57,.35),(0,.57,.35),(.70,.57,.35)],.008,OR,ÉTOFFE,7)
  for x in (-.45,-.15,.15,.45):m.boule((x,.85,-.155),(.021,.021,.01),OR,LAITON,12,6)

def worktable(m,mode):
 w,d=2.25,1.15
 for e in (-1,1):
  for z in (-.44,.44):plank(m,(e*.97,.46,z),(.16,.92,.16),NOYER,2,.02)
  m.poutre((e*.97,.21,-.44),(e*.97,.68,.44),.044,PIN,BOIS)
 plank(m,(0,.94,0),(w,.14,d),PIN,0,.022)
 plank(m,(0,.25,-.04),(w-.14,.10,d-.19),NOYER,0)
 if DETAIL:
  for i in range(12):
   x=-.94+i*.16;z=.49+.02*sin(i*1.7);col=('90594a','849178','8c7692','9a764e')[i%4]
   for k in range(10):
    a=tau*k/10;b=tau*(k+1)/10;r=.025*(1+.21*cos(3*a+i));rr=.025*(1+.21*cos(3*b+i));m.face([(x,1.011,z),(x+rr*cos(b),1.011,z+rr*.63*sin(b)),(x+r*cos(a),1.011,z+r*.63*sin(a))],sh(col,.04*cos(k+i)),PATE)

def drying_rack(m,mode):
 w,d=2.35,.66
 for e in (-1,1):plank(m,(e*(w/2-.09),1.18,0),(.18,2.36,d),NOYER,2)
 for y in (.24,1.03,1.80):plank(m,(0,y,0),(w-.15,.09,d),PIN,0)
 for x in (-.70,0,.70):
  plank(m,(x,.63,-.26),(.07,.77,.08),NOYER,2)
 # Three stored small paintings (closed panels), one per shelf lower/upper. Lean angle not needed as back supported.
 for k,(x,y) in enumerate(((-.66,.285),(.54,.285),(-.60,1.075),(.62,1.075),(-.62,1.845),(.66,1.845))):
  with m.repere(x,y,-.11):canvas(m,(mode+k)%4,w=.48,h=.44,base=0,z=.07,slope=0)
  # Small handwritten packing tab from the workshop, plain marks not words.
  m.taille_douce((x,y+.025,.18),(.16,.047,.09),LINO,ÉTOFFE,coupe=.008,k=0)
  for k2 in range(3):m.face([(x-.052+k2*.03,y+.020,.226),(x-.036+k2*.03,y+.020,.226),(x-.035+k2*.03,y+.042,.226),(x-.05+k2*.03,y+.042,.226)],'907657',PLEIN)
 if DETAIL:
  for e in (-1,1):
   for y in (.24,1.03,1.80):m.boule((e*(w/2-.09),y,.34),(.015,.015,.007),OR,LAITON,10,5)

def oreiller_visages(m,x,y,z,w,d,h,col,seed):
 # Pressed seams and continuously rounded crown, original asymmetric rectangular pillow.
 nr=32 if DETAIL else 20;rows=((-0.50,.52),(-.43,.80),(-.20,.96),(0,1.0),(.25,.96),(.43,.78),(.49,.40),(.50,.18))
 def pt(i,k):
  yy,r=rows[i];ang=tau*k/nr;sa,ca=sin(ang),cos(ang);rr=r*(1+.022*cos(3*ang+seed));
  return (x+w*.5*rr*(1 if sa>=0 else -1)*abs(sa)**.56,y+h*yy,z+d*.5*rr*(1 if ca>=0 else -1)*abs(ca)**.62)
 def no(i,k):
  a,b=pt(i,k-1),pt(i,k+1);c,d=pt(max(0,i-1),k),pt(min(len(rows)-1,i+1),k);u=[b[j]-a[j] for j in range(3)];v=[d[j]-c[j] for j in range(3)];q=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l=sqrt(sum(t*t for t in q));return tuple(t/max(l,1e-12) for t in q)
 m.face([pt(0,k) for k in reversed(range(nr))],sh(col,-.07),ÉTOFFE)
 for i in range(len(rows)-1):
  for k in range(nr):m.face([pt(i,k),pt(i,k+1),pt(i+1,k+1),pt(i+1,k)],sh(col,.025*cos(4*k/nr*pi+seed)),ÉTOFFE,normales=[no(i,k),no(i,k+1),no(i+1,k+1),no(i+1,k)])
 m.face([pt(len(rows)-1,k) for k in range(nr)],col,ÉTOFFE)
 if DETAIL:m.courbe([pt(3,k) for k in range(nr+1)],.005,'bbaa90' if seed<3 else '9e7b6a',ÉTOFFE,8)


def homebed(m,mode):
 w,d=(1.61,2.12) if mode==0 else (1.04,1.84)
 if mode==0:
  for e in (-1,1):
   for z in (-d/2+.12,d/2-.12):tour(m,(e*(w/2-.085),0,z),[(0,.053),(.07,.069),(.21,.045),(.40,.050),(.68 if z>0 else 1.15,.042)],NOYER,BOIS,24,boucher=True,nuance=.04)
   plank(m,(e*(w/2-.07),.36,0),(.13,.25,d-.15),NOYER,2)
  for z in (-d/2+.10,d/2-.1):plank(m,(0,.36,z),(w-.14,.25,.13),NOYER)
  plank(m,(0,.45,0),(w-.18,.11,d-.17),PIN)
  plank(m,(0,.83,-d/2+.12),(w-.14,.48,.15),NOYER,0,.03)
  for k in (-1,0,1):m.boule((k*w*.23,.88,-d/2+.207),(.075,.034,.013),OR,LAITON,20,8)
 else:
  # Apprentice's low storage daybed: two visible fitted drawers and ladder back, not a scaled household bed.
  for e in (-1,1):
   for z in (-d/2+.12,d/2-.12):plank(m,(e*(w/2-.075),.14,z),(.14,.28,.14),PIN,2)
  plank(m,(0,.32,0),(w-.06,.44,d-.08),BLEU_D,2,.028)
  for z in (-.39,.39):
   plank(m,(w/2-.041,.32,z),(.034,.26,.66),PIN,1,.012)
   m.courbe([(w/2-.016,.34,z-.071),(w/2+.008,.32,z),(w/2-.016,.34,z+.071)],.009,OR,LAITON,8)
  for e in (-1,1):plank(m,(e*(w/2-.075),.82,-d/2+.105),(.115,.55,.13),PIN,2,.017)
  for y in (.80,1.035):plank(m,(0,y,-d/2+.105),(w-.12,.085,.12),NOYER,0,.018)
  for x in (-.29,0,.29):plank(m,(x,.912,-d/2+.105),(.052,.15,.09),PIN,2,.012)
 m.taille_douce((0,.60,0),(w-.12,.20,d-.17),LINO,ÉTOFFE,coupe=.073,k=0)
 # Two different quilts: family's indigo stripes, apprentice's russet woven transverse checks.
 nx,nz=26 if DETAIL else 12,24;xa,xb=-w*.485,w*.485;za,zb=-d*.19,d*.43
 def pt(i,j):
  u=i/nx;v=j/nz;x=xa+(xb-xa)*u;z=za+(zb-za)*v
  yy=.742-.075*abs(2*u-1)**14-.032*v**16+.016*cos(6*pi*u+3*v+mode)*sin(pi*v)+.010*sin(4*pi*v)
  if abs(x)<=(w-.12)*.5:yy=max(.716,yy)
  return(x,yy,z)
 for i in range(nx):
  for j in range(nz):
   a,b,c,e=pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)
   col=sh((BLEU if i%6 else OR) if mode==0 else (LINO if j in (2,3,20,21) else (TERRA if i%7 else 'b78768')),.026*cos(i+j));ps=[a,b,c,e];m.face(ps[::-1],col,ÉTOFFE);m.face([(x,y-.012,z) for x,y,z in ps],sh(col,-.08),ÉTOFFE)
 edge=[pt(i,0) for i in range(nx+1)]+[pt(nx,j) for j in range(1,nz+1)]+[pt(i,nz) for i in range(nx-1,-1,-1)]+[pt(0,j) for j in range(nz-1,-1,-1)]
 for a,b in zip(edge,edge[1:]):m.face([a,b,(b[0],b[1]-.012,b[2]),(a[0],a[1]-.012,a[2])],BLEU_D if mode==0 else '844b3a',ÉTOFFE)
 if DETAIL:
  m.courbe(edge,.006,OR if mode==0 else LINO,ÉTOFFE,8)
  if mode==1:
   for i in range(1,nx,2):
    x,y,z=pt(i,nz);m.poutre((x,y-.002,z),(x,y-.028,z+.011),.005,LINO,ÉTOFFE)
 for k,x in enumerate(((-.36,.36) if mode==0 else (0,))):oreiller_visages(m,x,.791,-d*.34,w*.40 if mode==0 else w*.69,.39,.18,LINO if mode==0 else 'bfa78d',k+mode*3)


def souvenirs_foyer(m,mode):
 # Family keeps an open correspondence with wax seal and a small case; no text/quest.
 m.taille_douce((-.30,.012,0),(.39,.024,.25),BRUN,BOIS,coupe=.009,k=0)
 m.taille_douce((-.30,.026,0),(.35,.008,.22),LINO,ÉTOFFE,coupe=.004,k=0)
 for j in range(5):m.poutre((-.44,.032,-.075+j*.035),(-.22+.025*cos(j),.032,-.075+j*.035),.003,NOYER,ÉTOFFE)
 m.boule((-.20,.039,.08),(.024,.007,.023),ROUGE,PLEIN,16,6)
 m.taille_douce((.27,.065,0),(.32,.13,.22),NOYER,BOIS,coupe=.025,k=1)
 m.taille_douce((.27,.129,0),(.33,.018,.23),PIN,BOIS,coupe=.010,k=0)
 for x in (.15,.39):m.boule((x,.134,.09),(.012,.008,.012),OR,LAITON,10,6)
 m.taille_douce((.27,.09,.115),(.066,.06,.017),OR,LAITON,coupe=.006,k=0)
 m.courbe([(.237,.093,.125),(.27,.076,.133),(.302,.093,.125)],.006,OR,LAITON,7)


def affaires_apprenti(m,mode):
 # Folded striped work apron, real hems and tie, plus pocket sketchbook with spine and clasp.
 for j in range(3):m.taille_douce((-.25,.018+j*.032,0),(.36-.012*j,.036,.24-.008*j),sh(VERT,.045*j),ÉTOFFE,coupe=.017,k=0)
 m.taille_douce((-.25,.094,.014),(.17,.010,.12),LINO,ÉTOFFE,coupe=.007,k=0)
 m.courbe([(-.41,.088,-.06),(-.34,.101,.10),(-.17,.102,.056),(-.18,.103,-.025)],.007,LINO,ÉTOFFE,8)
 m.courbe([(-.09,.088,-.065),(-.10,.10,.045),(-.23,.104,.09)],.007,LINO,ÉTOFFE,8)
 m.taille_douce((.27,.009,0),(.27,.018,.21),TERRA,BOIS,coupe=.010,k=0)
 m.taille_douce((.27,.027,0),(.249,.022,.19),LINO,ÉTOFFE,coupe=.007,k=0)
 m.taille_douce((.27,.044,0),(.27,.016,.21),TERRA,BOIS,coupe=.010,k=0)
 for j in range(3):m.poutre((.148,.023,-.067+j*.065),(.148,.042,-.067+j*.065),.005,OR,ÉTOFFE)
 m.taille_douce((.30,.054,0),(.027,.009,.21),NOYER,ÉTOFFE,coupe=.003,k=0)
 m.boule((.30,.060,.038),(.011,.005,.011),OR,LAITON,10,5)


def meal(m,mode):
 m.taille_douce((0,.015,0),(.83,.03,.43),TERRA,ÉTOFFE,coupe=.012,k=0)
 for e in (-1,1):
  with m.repere(e*.28,.032,.06):tour(m,(0,0,0),[(0,.05),(.018,.09),(.06,.117),(.085,.108),(.085,.09),(.026,.05)],'d1c0ab',ÉMAIL,30,boucher=True,nuance=.025)
  m.boule((e*.28,.086,.06),(.065,.027,.054),'b77e42',PATE,20,10)
  with m.repere(e*.27,.032,-.18):tour(m,(0,0,0),[(0,.043),(.022,.056),(.15,.065),(.168,.057),(.168,.046),(.029,.039)],BLEU,ÉMAIL,24,boucher=True)
 with m.repere(0,.032,-.13):tour(m,(0,0,0),[(0,.063),(.022,.10),(.22,.10),(.27,.066),(.30,.067),(.30,.051),(.23,.044),(.068,.057)],LINO,ÉMAIL,30,boucher=True)
 if DETAIL:cercle(m,(.114,.19,-.13),(1,0,0),(0,1,0),.075,.013,LINO,ÉMAIL,n=24,pans=8)

def construit():
 d=Interieur(ID,'Logette des visages et miniatures','Atelier des portraits',SEUIL,DEHORS,ambiance='boutique',recul=2.42)
 d.plan.update(court='Portraits',superpose=True,largeur_entree=.93,largeur_sortie=.93,portee=3.45,accueil=1.74,regard=.11,orientation_accueil=1.15,
   eclairage={'fond':'c8d3d9','ambiant':'d5d9d3','energie':.32,'brume':'c6cfd1','densite':.0015,'lueur':.28},
   axe=[[0,0],[0,-1.74],[1.2,-3.9],[5.3,-3.9],[5.3,-6.65],[4.3,-6.65]],
   parcours=[[0,-2.62,0],[1.2,-3.90,0],[5.3,-3.90,0],[5.3,-6.65,0],[4.3,-6.65,0],[-3.80,-6.65,H0],[-5.25,-6.65,H0],[-5.25,-4.75,H0],[-5.25,-1.55,H0],[-4.15,-1.55,H0],[3.55,-1.55,H2],[5.15,-1.55,H2],[5.15,-4.15,H2],[2.5,-4.15,H2],[-2.8,-4.15,H2],[-2.8,-5.1,H2],[-2.8,-4.15,H2],[2.5,-4.15,H2],[5.15,-4.15,H2],[5.15,-1.55,H2],[3.55,-1.55,H2],[-4.15,-1.55,H0],[-5.25,-1.55,H0],[-5.25,-4.75,H0],[-5.25,-6.65,H0],[-3.80,-6.65,H0],[4.3,-6.65,0],[5.3,-6.65,0],[5.3,-3.90,0],[1.2,-3.90,0],[0,-2.62,0],[0,-1.44,0]])
 # Exterior exact Logette0 facade, central door and cadence. Same geometry source as other logettes, all decoration original.
 xlo=-W/2+.12;xhi=W/2-.12;a=-.10;b=-D+.12
 for n,y,h in ((0,0,H0-.15),(1,H0,H-.15),(2,H2,H-.15)):
  for cote in range(4):
   cols=(-3.007,0,3.007) if cote%2==0 else (-1.566,1.566);baies=[]
   for k,u in enumerate(cols):
    if cote==0 and n==0 and k==1:continue
    xx=-u*(SX if cote%2==0 else SZ);wy=2.013*SY if n==0 else (2.31+n*3.287)*SY-y
    baies.append(Baie(xx,1.235*(SX if cote%2==0 else SZ),wy,1.59*SY,'jour',f'Portraits{n}{cote}{k}',(BLEU,NOYER,TERRA)[n]))
   if cote==0 and n==0:baies.append(huis(0,DOOR_W,DOOR_H,ferme=True,modele='Portraits',couleur=BLEU_D))
   ox,oz,largeur,angle=((0,a,W-.24,pi),(xhi,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(xlo,(a+b)/2,D-.43,-pi/2))[cote]
   mur(d,ox,oz,largeur,h,y=y,a=angle,baies=baies,ton=('d8d6c9','d3c6b7','e0d4c6')[n],bois=(BLEU_D,NOYER,TERRA)[n],lambris=(.95,.76,.82)[n],ep=.18)
 sol(d,X0,0,Z1,Z0,teintes=PAV,mat=GRÈS,module=(.56,.39),joindre=.008)
 sol(d,0,X1,Z1,Z0,teintes=('c9c4b8','b7b2a7','c3b9ab','b8afa4'),mat=GRÈS,module=(.51,.49),joindre=.007)
 # Rear flight from right to left, then parallel front flight from left to right with clear side landing.
 A,B,ZS,E=4.30,-3.80,-6.65,1.02
 for x0,x1,z0,z1 in [(X0,X1,ZS+E,Z0),(X0,B,ZS-E,ZS+E),(A,X1,ZS-E,ZS+E),(X0,X1,Z1,ZS-E)]:
  sol(d,x0,x1,z0,z1,y=H0,teintes=PARQ,mat=BOIS,module=(1.68,.22),joindre=.006);poutres(d,x0,x1,z0,z1,H0-.26,ton=NOYER,portee=1.82,aisseliers=False)
 escalier(d,A,B,ZS,1.60,H0,n=26,ouvert=False,retour=None,couleur=NOYER)
 g=d.lot('GardePortraits','Charpente')
 for z in (ZS-E+.09,ZS+E-.09):
  with g.repere((A+B)/2,H0,z):garde(g,A-B,barre=BLEU_D,ornes=True)
  d.bloc(((A+B)/2,H0+.53,z),(A-B,1.06,.12),plan=False)
 with g.repere(A,H0,ZS,pi/2):garde(g,2*E,barre=BLEU_D,ornes=True)
 d.bloc((A,H0+.53,ZS),(.12,1.06,2*E),plan=False)
 C,F,ZT=-4.15,3.55,-1.55
 for x0,x1,z0,z1 in [(X0,X1,ZT+E,Z0),(X0,C,ZT-E,ZT+E),(F,X1,ZT-E,ZT+E),(X0,X1,Z1,ZT-E)]:
  sol(d,x0,x1,z0,z1,y=H2,teintes=('b5a18e','b9a594','c7b39d','ab9581'),mat=BOIS,module=(1.95,.25),joindre=.006);poutres(d,x0,x1,z0,z1,H2-.26,ton=NOYER,portee=1.76,aisseliers=False)
 escalier(d,C,F,ZT,1.60,H2,bas=H0,n=21,ouvert=False,retour=None,couleur=BLEU_D)
 for z in (ZT-E+.09,ZT+E-.09):
  with g.repere((C+F)/2,H2,z):garde(g,F-C,barre=TERRA,ornes=True)
  d.bloc(((C+F)/2,H2+.53,z),(F-C,1.06,.12),plan=False)
 with g.repere(C,H2,ZT,pi/2):garde(g,1.90,barre=TERRA,ornes=True)
 d.bloc((C,H2+.53,ZT),(.12,1.06,1.90),plan=False)
 poutres(d,X0,X1,Z1,Z0,H2+H-.19,ton=NOYER,portee=1.85,aisseliers=True)
 def decal(n,fn,mode,x,y,z,a=0.):d.serie(n+str(mode),(x,y,z),a,fn,mode)
 def series(n,fn,mode,x,z,y,w,dep,h,a=0.):
  decal(n,fn,mode,x,y,z,a);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+dep*s,h,w*s+dep*c))
 def prop(n,fn,mode,x,y,z,a,lx,ly,lz,local_a=0.):
  x,z=x+cos(a)*lx-sin(a)*lz,z+sin(a)*lx+cos(a)*lz;decal(n,fn,mode,x,y+ly,z,a+local_a)
 def mv(spec,x,z,y,a=0.):return placer(d,spec,x,z,y,a)
 def painttable(x,z,y,a,mode):
  series('TablePortraits',worktable,mode,x,z,y,2.27,1.17,1.03,a)
  prop('PalettePortraits',palette,mode,x,y,z,a,.55,1.012,.12)
  prop('BoiteCouleurs',paintbox,mode,x,y,z,a,-.53,1.012,-.08)
  prop('PinceauPortraits',brush,0,x,y,z,a,-.15,1.012,.35,.4)
 # Entry focal portrait and sitter, second easel landscape, stocked work table.
 series('ChevaletPortraits',easel,0,-2.40,-2.37,0,1.10,1.06,2.35,-pi/2)
 series('BanquettePose',posa_seat,0,-4.66,-1.80,0,1.69,.84,1.24,-pi/2)
 painttable(-3.85,-4.58,0,0,0)
 series('ChevaletPortraits',easel,3,3.95,-1.55,0,1.10,1.06,2.35,pi/2)
 mv(Meuble('rangement','commode',1.8,.53,1.14,6002601,WORK),-5.73,-4.18,0,-pi/2)
 decal('PigmentPortraits',pigment_bowl,2,-5.73,1.142,-4.35,-pi/2)
 decal('PigmentPortraits',pigment_bowl,1,-5.73,1.142,-4.0,-pi/2)
 for x,z,y,a,mode in [(-2.20,-.35,1.33,pi,1),(2.20,-.35,1.31,pi,2),(-6.14,-4.18,1.61,-pi/2,3)]:decal('TableauPortraits',artpanel,mode,x,y,z,a)
 # First floor drying and apprentice painter; centre circulation and side landings remain clear.
 series('SechoirPortraits',drying_rack,0,2.90,-4.65,H0,2.37,.68,2.40,0)
 painttable(-2.40,-4.04,H0,0,1)
 series('ChevaletPortraits',easel,1,.20,-4.02,H0,1.10,1.06,2.35,-pi/2)
 mv(Meuble('rangement','coffre',1.4,.63,.66,6002602,WORK),4.90,-4.30,H0,pi/2)
 decal('PalettePortraits',palette,2,4.90,H0+.662,-4.30,pi/2)
 for x,z,y,a,mode in [(-2.27,-.35,H0+1.31,pi,2),(2.27,-.35,H0+1.31,pi,3),(6.13,-4.15,H0+1.56,pi/2,0)]:decal('TableauPortraits',artpanel,mode,x,y,z,a)
 # Top: bedrooms face the corridor at z−4.15, table and domestic work separate.
 series('LitPortraits',homebed,0,-4.12,-6.25,H2,1.67,2.18,1.20)
 series('LitPortraits',homebed,1,-1.47,-6.43,H2,1.09,1.90,1.20)
 mv(Meuble('rangement','coffre',1.06,.58,.65,6002603,HOME),-2.67,-6.48,H2)
 decal('AffairesApprentiPortraits',affaires_apprenti,0,-2.67,H2+.652,-6.48)
 mv(Meuble('table','pied_central',1.48,.93,.87,6002604,HOME),2.75,-6.10,H2)
 decal('RepasPortraits',meal,0,2.75,H2+.872,-6.10)
 series('BanquettePose',posa_seat,1,2.75,-7.12,H2,1.69,.84,1.24)
 mv(Meuble('banc','treteaux_banc',1.56,.43,.50,6002605,HOME),2.75,-5.28,H2)
 mv(Meuble('rangement','commode',1.46,.57,1.15,6002606,HOME),5.65,-6.15,H2,pi/2)
 decal('SouvenirsFoyerPortraits',souvenirs_foyer,0,5.65,H2+1.152,-6.15,pi/2)
 for x,z,y,a,mode in [(-2.24,-7.96,H2+1.32,0,3),(-6.13,-4.20,H2+1.38,-pi/2,1)]:decal('TableauPortraits',artpanel,mode,x,y,z,a)
 decal('PortraitDomestique',portrait_domestique,0,2.20,H2+1.32,-7.96,0)
 # Warm high-CRI point sources, cool muted exterior fill, no source changes or audio.
 for y,h,locs in [(0,H0,[(-3.42,-2.15),(-4.02,-4.48),(3.45,-1.80),(4.5,-4.95)]),(H0,H,[(-2.45,-4.22),(1.05,-4.34),(3.5,-4.61)]),(H2,H,[(-4.14,-6.31),(-1.32,-6.28),(2.76,-6.12),(5.31,-4.77)])]:
  for x,z in locs:decal('LanternePortraits',lambda m,mode:lanterne(m,.49,.512 if mode else .396,teinte='ffe2b7',fer=FER_D),int(y==H2),x,y+h-.70,z);d.lumiere((x,y+h-.86,z),'ffe0b6',4.4,1.68,.10)
 for x,y,z in [(-2.35,2.25,-2.25),(-3.85,2.25,-4.55),(3.85,2.25,-1.6),(0,H0+2.2,-4.2),(-4.1,H2+2.15,-6.25)]:d.lumiere((x,y,z),'ffdfbf',3.3,1.35,.04)
 d.lumiere((2.9,H0+1.78,-3.18),'ffe6c9',3.3,1.46,.02)
 for x,z,w,dep,y,n,e in [(-2.9,-2.12,5.8,3.8,0,'Pose et galerie',(-1.05,-2.4)),(-3.45,-4.52,5.2,2.7,0,'Atelier',(-3.65,-3.18)),(3.0,-2.1,5.6,3.4,0,'Exposition',(2.2,-1.80)),(-2.3,-4.0,4.9,3.0,H0,'Préparation',(-3.3,-3.05)),(2.9,-4.2,5.8,2.6,H0,'Séchage',(2.9,-3.35)),(-3.0,-6.0,6.1,3.6,H2,'Chambres',(-2.9,-4.15)),(2.95,-6.0,5.8,3.6,H2,'Foyer',(2.5,-4.15))]:d.piece(x,z,w,dep,nom=n,y=y,etiquette=e,sol=False)
 views=[('Entrée','arrivee',0,-1.74,0,(-2.4,1.18,-2.37),67),('Portrait','portrait',-.94,-2.37,0,(-2.40,1.40,-2.37),54),('Sitter','pose',-3.1,-.82,0,(-4.66,.82,-1.80),64),('Table','pigments',-3.85,-3.20,0,(-3.85,1.12,-4.58),59),('Pinceaux','detail',-3.60,-3.12,0,(-3.29,1.10,-4.45),51),('Paysage','paysage',2.52,-1.55,0,(3.95,1.4,-1.55),56),('Volée','escalier',5.30,-5.18,0,(.2,2.15,-6.65),70),('Palier','palier',-5.25,-6.65,H0,(-2.4,H0+1.2,-4.04),68),('Table de préparation','preparation',-3.44,-2.85,H0,(-2.40,H0+1.14,-4.04),60),('Rayon de séchage','sechoir',2.9,-3.12,H0,(2.9,H0+1.38,-4.65),68),('Miniature','miniature',1.31,-4.02,H0,(.2,H0+1.40,-4.02),56),('Volée haute','escalier-haut',-5.25,-1.55,H0,(-.2,H0+1.93,-1.55),70),('Palier haut','palier2',5.15,-3.22,H2,(2.75,H2+1.14,-6.1),67),('Lit foyer','lit1',-4.12,-4.23,H2,(-4.12,H2+.84,-6.25),64),('Lit apprenti','lit2',-.9,-4.38,H2,(-1.47,H2+.81,-6.43),62),('Repas','repas',1.55,-4.62,H2,(2.75,H2+1.01,-6.1),62),('Commode','coffre',4.52,-5.8,H2,(5.65,H2+1.19,-6.15),60)]
 for n,k,x,z,y,target,fov in views:d.repere(n,x,z,y);d.vue(k,(x,y+1.67,z),target,fov)
 return d

def verifier(d):
 assert d.plan['id']==ID and len(d.plan['volees'])==2 and len(d.plan['vues'])==17
 for n,l in d.lots.items():assert l.faces and len(l.uv2)==len(l.sommets),n
 assert max(x+w/2 for x,z,w,dep,y in d.plan['pieces'])<=W/2
 assert min(x-w/2 for x,z,w,dep,y in d.plan['pieces'])>=-W/2
 assert min(z-dep/2 for x,z,w,dep,y in d.plan['pieces'])>=-D

def main():
 sortie=Path(sys.argv[sys.argv.index('--')+1]);SCENES[SCENE]='interieurs_001'
 if '--reexport' in sys.argv[sys.argv.index('--')+2:]:
  bpy.ops.wm.open_mainfile(filepath=str((sortie/'sources/plateau'/f'{SCENE}.blend').resolve()),load_ui=False,use_scripts=False);exporter(sortie);verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb');return
 mats=preparer();d=construit();verifier(d);objets=[o.finir(mats) for o in d.lots.values()];exemplaires(objets,d.plan)
 from tremies import verifier as degagement
 print(CLE,degagement(d.plan['volees']),'sondes sur volée');livrer(SCENE,'interieurs_001',{CLE:objets},(0,D/2,H0),18,masques=('Appuis',));verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb')
 pi=sortie/'jeu/monde/interieurs_001_additions'/f'{CLE}.json';pi.parent.mkdir(parents=True,exist_ok=True);pi.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n',encoding='utf-8',newline='\n');print(CLE,len(objets),'lots',sum(len(l.faces) for l in d.lots.values()),'faces',flush=True)
if __name__=='__main__':main()
