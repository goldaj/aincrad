"""Wave15 original prop families, model-only fictional trade objects."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r14 as Old
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL
from profils import tour

def stock(m,k,s=1.):
    p=C.P;kind=p['shape'];f=p['form'];a=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK)[(k+C.V)%5];w=C.WARM;d=C.DARK;iv=C.IVORY
    def box(x,y,z,wx,h,dep,col,mat=BOIS,b=.007):C.plank(m,x*s,y*s,z*s,wx*s,h*s,dep*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(pa,pb,r,col,mat=BOIS):m.poutre(tuple(q*s for q in pa),tuple(q*s for q in pb),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,8)
    def vessel(x,z,y,pts,col,mat=ÉMAIL):tour(m,(x*s,y*s,z*s),[(h*s,r*s)for h,r in pts],col,mat,18+2*f,boucher=True)
    n=3+f;r=.045+.004*f;W=.22+.013*f;D=.14+.009*f
    if kind=='racksamples':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.80/n;box(x,.050,0,.020,.060,D*.70,d)
        for j in range(n-1):
            x=(j-(n-2)/2)*W*.80/n
            box(x,.082+.009*j,0,.018,.12+.018*j,D*.60,a if j%2 else iv,ÉTOFFE,.005)
            box(x,.082+.009*j,D*.302,.016,.045,.002,w,ÉTOFFE,.001)
    elif kind=='coiledbraids':
        box(0,.01,0,W,.02,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.003*f
            for i in range(3+f):cord([(x+rr*cos(tau*q/36),.033+i*.008,rr*sin(tau*q/36))for q in range(37)],.004,a if i%2 else iv)
            cord([(x-.036,.034,-.012),(x-.036,.063,-.012),(x+.036,.063,-.012),(x+.036,.034,-.012)],.003,d)
    elif kind=='pitchers':
        r0=r*1.25;h=.12+.018*f
        vessel(0,0,0,[(0,r0*.66),(.019,r0*.86),(.052,r0),(h*.68,r0*.87),(h,r0*.56),(h+.009,r0*.67),(h+.009,r0*.56),(.025,r0*.58)],a,GRÈS)
        cord([(r0*.90,.038,0),(r0*1.44,.059,0),(r0*1.51,h*.80,0),(r0*.54,h-.002,0)],.008,w,GRÈS)
        for j in range(n):
            angle=tau*j/n;ball(r0*.95*cos(angle),.065,r0*.95*sin(angle),.007,.012,.007,iv,ÉMAIL)
    elif kind=='fruitcrates':
        C.crate(m,W*s,D*s,.065*s,w)
        for j in range(n+1):
            x=(j%3-1)*W*.24;z=(j//3-.5)*D*.37
            ball(x,.078,z,.024,.024+.004*f,.022,a if j%2 else iv,ÉMAIL)
            beam((x,.098,z),(x+.005,.110+.004*f,z+.002),.0025,d)
        box(0,.041,D*.51,W*.35,.026,.004,iv,ÉTOFFE,.001)
    elif kind=='sealboxes':
        box(0,.014,0,W,.028,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.75/n;r0=.017+.001*f
            vessel(x,0,.028,[(0,r0),(.012,r0),(.026,r0*.61),(.052,r0*.53),(.064,r0*.74)],d,BOIS)
            ball(x,.092,0,r0*.73,.013,r0*.73,a,LAITON)
        box(0,.038,-D*.34,W*.89,.019,.027,iv,ÉTOFFE,.003)
    elif kind=='wovenbowls':
        r0=r*1.42;h=.062+.012*f
        vessel(0,0,0,[(0,r0*.52),(.015,r0*.73),(h,r0),(h+.006,r0),(h+.006,r0*.90),(.014,r0*.48)],w,BOIS)
        for i in range(3+f):rr=r0*(.72+.28*i/(2+f));cord([(rr*cos(tau*j/36),.021+(h-.018)*i/(2+f),rr*sin(tau*j/36))for j in range(37)],.003,a if i%2 else d)
        for q in range(n+5):
            angle=tau*q/(n+5);beam((r0*.57*cos(angle),.012,r0*.57*sin(angle)),(r0*.99*cos(angle),h,r0*.99*sin(angle)),.0025,d,BOIS)
    elif kind=='spoonrolls':
        box(0,.014,0,W,.028,D,d,ÉTOFFE,.011)
        box(0,.031,0,W*.9,.008,D*.84,iv,ÉTOFFE,.003)
        for j in range(n):
            x=(j-(n-1)/2)*W*.71/n;beam((x,.037,-D*.36),(x,.040,D*.17),.004,w)
            ball(x,.045,D*.30,.011+.001*f,.006,.020,a,BOIS)
        cord([(-W*.42,.040,.01),(0,.045,.01),(W*.42,.040,.01)],.003,d)
    elif kind=='envelopestacks':
        box(0,.01,0,W,.02,D,w)
        for j in range(n):
            y=.025+j*.010
            box(0,y,.003*j,W*.84,.009,D*.78,iv if j%2 else a,ÉTOFFE,.002)
            for x in (-W*.38,W*.38):beam((x,y+.006,-D*.34),(0,y+.006,D*.25),.0014,d,ÉTOFFE)
            ball(0,y+.007,D*.24,.008,.003,.008,w,ÉMAIL)
        cord([(-W*.41,.026,0),(-W*.41,.025+n*.01,0),(W*.41,.025+n*.01,0),(W*.41,.026,0)],.0025,a)
    elif kind=='ornatehooks':
        box(0,.012,0,W,.024,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.78/n;h=.105+.008*f
            beam((x,.023,-D*.24),(x,h,-D*.24),.006,d,FER)
            cord([(x,h+.019*sin(tau*i/32),-D*.24+.019*(1-cos(tau*i/32)))for i in range(0,25)],.005,a,LAITON)
            ball(x,.044,-D*.21,.007,.006,.007,w,LAITON)
        beam((-W*.45,.026,D*.34),(W*.45,.026,D*.34),.006,w)
    elif kind=='driedbundles':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24
            for i in range(n+3):
                q=tau*i/(n+3);xx=x+.013*cos(q);zz=.014*sin(q);h=.10+.014*f+.007*(i%3)
                beam((xx,.020,zz),(x+.025*cos(q),h,.026*sin(q)),.0025,d,ÉTOFFE)
                ball(x+.025*cos(q),h,.026*sin(q),.008,.012,.006,a if i%2 else iv,ÉTOFFE)
            cord([(x+.014*cos(tau*i/28),.045,.014*sin(tau*i/28))for i in range(29)],.003,w)
    else:return Old.stock(m,k,s)

def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old
