"""Wave 13 original stock families. Geometry-only fictional props, conservative shelf envelope."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r8 as Old
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,VITRE
from profils import tour

def stock(m,k,s=1.):
    p=C.P;kind=p['shape'];f=p['form'];a=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK)[(k+C.V)%5];w=C.WARM;d=C.DARK;iv=C.IVORY
    def box(x,y,z,wx,h,dep,col,mat=BOIS,b=.006):C.plank(m,x*s,y*s,z*s,wx*s,h*s,dep*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(pa,pb,r,col,mat=BOIS):m.poutre(tuple(q*s for q in pa),tuple(q*s for q in pb),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,7)
    def ring(x,y,z,r,th,col,mat=BOIS):m.couronne(x*s,y*s,z*s,r*s,th*s,col,mat,16)
    def vessel(x,z,y,pts,col,mat=ÉMAIL):tour(m,(x*s,y*s,z*s),[(h*s,r*s)for h,r in pts],col,mat,18+2*f,boucher=True)
    n=3+f;rad=.042+.005*f;W=.22+.013*f;D=.14+.009*f
    if kind=='spools':
        box(0,.01,0,W,.02,D,w)
        for j in range(2+f):
            x=(j-(1+f)/2)*W/(2+f);r=.030+.002*f
            vessel(x,0,.02,[(0,r),(.009,r),(.017,r*.63),(.079,r*.63),(.088,r),(.097,r)],d,BOIS)
            for i in range(8+f):ring(x,.041+i*.004,0,r*.69,.0021,a if j%2 else iv,ÉTOFFE)
            cord([(x+r*.62,.064,0),(x+.037,.038,.023),(x+.024,.022,.048)],.0025,a)
    elif kind=='jars':
        r=.064+.004*f;h=.125+.015*f
        vessel(0,0,0,[(0,r*.70),(.015,r*.9),(.057,r),(.092,r), (h,r*.67),(h+.007,r*.78),(h+.025,r*.76)],a)
        ring(0,h+.025,0,r*.76,.004,w,ÉMAIL);ball(0,h+.037,0,.019,.016,.018,d,BOIS)
        for j in range(n):
            angle=tau*j/n
            ball(r*.93*cos(angle),.077,r*.93*sin(angle),.009,.013,.009,iv,ÉMAIL)
        box(0,.075,r+.001,.05,.024,.004,iv,ÉTOFFE,.001)
    elif kind=='frames':
        box(0,.011,0,W,.022,D,w)
        for x in (-W*.38,W*.38):beam((x,.023,-D*.2),(x,.15+.015*f,D*.11),.008,d)
        for y in (.075,.15+.015*f):beam((-W*.4,y,D*.12),(W*.4,y,D*.12),.009,w)
        for x in (-W*.39,W*.39):beam((x,.065,D*.12),(x,.15+.015*f,D*.12),.009,w)
        for i in range(n+2):
            x=(i-(n+1)/2)*W*.70/(n+1);cord([(x,.07,D*.13),(x+.004,.10,D*.13),(x,.145+.015*f,D*.13)],.0028,iv if i%2 else a)
        for j in range(3+f):box(0,.08+j*.011,D*.135,W*.72,.006,.003,a,ÉTOFFE,.001)
    elif kind=='tins':
        for j in (-1,1):
            x=j*W*.24;r=rad*.83;h=.046+.014*(f+(j+1)/2)
            vessel(x,0,0,[(0,r*.94),(.006,r), (h,r),(h+.004,r*.98)],d,FER)
            vessel(x,0,h,[(0,r*1.04),(.012,r*1.04),(.018,r*.9)],a,LAITON)
            for dx in (-.014,0,.014):box(x+dx,h*.54,r+.001,.01,.014,.003,iv,ÉTOFFE,.001)
            for i in range(n):ring(x,.014+i*.007,0,r,.0015,w,LAITON)
    elif kind=='wreaths':
        box(0,.012,0,W,.024,D,w)
        r=.050+.006*f
        for j in range(n+5):
            q=tau*j/(n+5);x=r*cos(q);z=r*sin(q)
            beam((x,.034,z),(x*.8,.065,z*.8),.006,d,ÉTOFFE)
            ball(x,.050,z,.018,.011,.013,a if j%2 else iv,ÉTOFFE)
        cord([(-r,.06,0),(-r*.45,.09,-r*.4),(0,.065,-r*.65),(.045,.033,-.055)],.003,w)
    elif kind=='scoops':
        box(0,.010,0,W,.02,D,w)
        for j in (-1,1):
            x=j*.052;r=.035+.004*f
            vessel(x,.025,.02,[(0,r*.55),(.009,r*.8),(.023,r),(.025,r),(.025,r*.82),(.011,r*.60)],a if j>0 else d,BOIS)
            beam((x,.039,-.005),(x,.04,-D*.45),.006+.001*f,w,BOIS)
            ring(x,.041,-D*.43,.01,.002,iv,LAITON)
    elif kind=='wickertrays':
        box(0,.016,0,W,.032,D,w)
        for i in range(5+f):x=(i-(4+f)/2)*W*.83/(4+f);beam((x,.038,-D*.45),(x,.038,D*.45),.0035,a,ÉTOFFE)
        for i in range(7+f):z=(i-(6+f)/2)*D*.83/(6+f);cord([(-W*.45,.041,z),(-W*.19,.043,z),(W*.18,.041,z),(W*.45,.043,z)],.003,w)
        for x in (-W*.47,W*.47):beam((x,.030,-D*.48),(x,.030,D*.48),.007,d)
        for z in (-D*.48,D*.48):beam((-W*.47,.030,z),(W*.47,.030,z),.007,d)
    elif kind=='wrappedbundles':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.24;h=.04+.008*(f+(j+1)/2);box(x,.022+h/2,0,W*.42,h,D*.82,a if j%2 else iv,ÉTOFFE,.014)
            cord([(x,.025,-D*.38),(x,.026+h,-D*.38),(x,.027+h,D*.38),(x,.025,D*.38)],.003,d)
            cord([(x-W*.2,.027+h,0),(x+W*.2,.027+h,0)],.003,iv)
            ball(x,.034+h,0,.008,.007,.008,w,ÉTOFFE)
    elif kind=='candleholders':
        r=.038+.003*f
        for j in (-1,1):
            x=j*W*.24;h=.06+.012*(f+(j+1)/2)
            vessel(x,0,0,[(0,r),(.012,r),(.027,r*.46),(.04,r*.34),(h,r*.34),(h+.012,r*.76),(h+.014,r*.76)],d,LAITON)
            vessel(x,0,h+.013,[(0,r*.40),(.04+.012*j,r*.36)],iv,ÉTOFFE)
            beam((x,h+.050+.012*j,0),(x,h+.063+.012*j,.002),.0014,d,ÉTOFFE)
    elif kind=='noteboards':
        box(0,.014,0,W,.028,D,w)
        box(0,.040,0,W*.87,.024,D*.83,d)
        box(0,.054,0,W*.76,.005,D*.73,iv,ÉTOFFE,.001)
        for i in range(n+2):box(0,.058,(-.29+i*.58/(n+1))*D,W*.58,.002,.003,a if i%2 else d,ÉTOFFE,.001)
        for j in (-1,1):ball(j*W*.39,.057,-D*.34,.006,.005,.006,w,LAITON)
        beam((W*.44,.054,-D*.30),(W*.44,.056,D*.31),.003,a,BOIS)
    else:return Old.stock(m,k,s)

def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old
