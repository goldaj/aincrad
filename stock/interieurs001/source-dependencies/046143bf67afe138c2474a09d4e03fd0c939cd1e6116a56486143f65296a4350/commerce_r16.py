"""Wave16 handcraft props with neutral structural wood and localized colored accents."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r15 as Old
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL
from profils import tour

def stock(m,k,s=1.):
    p=C.P;kind=p['shape'];f=p['form'];a=C.ACC;w=C.WARM;d=C.DARK;iv=C.IVORY
    def box(x,y,z,wx,h,dep,col,mat=BOIS,b=.007):C.plank(m,x*s,y*s,z*s,wx*s,h*s,dep*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(pa,pb,r,col,mat=BOIS):m.poutre(tuple(q*s for q in pa),tuple(q*s for q in pb),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,8)
    def vessel(x,z,y,pts,col,mat=ÉMAIL):tour(m,(x*s,y*s,z*s),[(h*s,r*s)for h,r in pts],col,mat,18+2*f,boucher=True)
    n=3+f;r=.045+.004*f;W=.22+.013*f;D=.14+.009*f
    if kind=='wovenpouches':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.065+.012*f
            vessel(x,0,.020,[(0,rr*.65),(.025,rr),(h,rr*.83),(h+.013,rr*.60)],w,ÉTOFFE)
            for i in range(n+3):
                y=.035+i*(h-.020)/(n+2);r0=rr*(1-.12*i/(n+2));cord([(x+r0*cos(tau*q/30),y,r0*sin(tau*q/30))for q in range(31)],.0018,d)
            cord([(x+rr*.6*cos(tau*q/30),h+.033,rr*.6*sin(tau*q/30))for q in range(31)],.003,a)
    elif kind=='corkbottles':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.25;rr=.035+.003*f;h=.10+.015*f+.01*(j+1)
            vessel(x,0,.022,[(0,rr*.84),(.020,rr),(.066,rr),(h,rr*.48),(h+.008,rr*.52)],iv,GRÈS)
            vessel(x,0,.022+h,[(0,rr*.46),(.019,rr*.48)],w,BOIS)
            box(x,.076,rr+.001,.05,.025,.004,iv,ÉTOFFE,.001)
            for q in (-1,0,1):box(x+q*.012,.076,rr+.004,.004,.014,.002,a,ÉTOFFE,.001)
    elif kind=='nestedplatters':
        for j in range(2+f):
            rr=r*(1.60-.19*j);y=.017*j
            vessel(0,0,y,[(0,rr*.80),(.007,rr*.87),(.020,rr),(.024,rr),(.024,rr*.90),(.009,rr*.69)],w if j%2 else iv,BOIS if j%2 else GRÈS)
            cord([(rr*.93*cos(tau*q/32),y+.024,rr*.93*sin(tau*q/32))for q in range(33)],.0018,a)
    elif kind=='woodencombs':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.25;ww=W*.40;box(x,.031,0,ww,.021,.036,d)
            for i in range(6+f):
                xx=x+(i-(5+f)/2)*ww*.85/(5+f);beam((xx,.034,.014),(xx,.032,D*.38),.0026,w,BOIS)
            for z in (-.007,.007):beam((x-ww*.42,.043,z),(x+ww*.42,.043,z),.0015,a,ÉMAIL)
    elif kind=='recipeholders':
        box(0,.012,0,W,.024,D,w)
        for x in (-W*.37,W*.37):beam((x,.025,-D*.36),(x,.145+.012*f,D*.11),.008,d)
        box(0,.096,D*.10,W*.85,.133+.016*f,.015,w)
        box(0,.096,D*.10+.009,W*.73,.115+.016*f,.003,iv,ÉTOFFE,.001)
        for i in range(n+2):box(0,.055+i*.017,D*.10+.012,W*.56,.003,.002,d,ÉTOFFE,.001)
        box(0,.151+.008*f,D*.10+.013,W*.4,.010,.003,a,ÉTOFFE,.001)
    elif kind=='basketcones':
        for j in (-1,1):
            x=j*W*.24;rr=.035+.004*f;h=.09+.016*f
            vessel(x,0,0,[(0,rr*.38),(.023,rr*.48),(h*.77,rr*.86),(h,rr),(h+.003,rr*.88),(.015,rr*.32)],w,BOIS)
            for i in range(n+1):
                y=.021+i*(h-.027)/n;rx=rr*(.5+.45*i/n);cord([(x+rx*cos(tau*q/30),y,rx*sin(tau*q/30))for q in range(31)],.002,d)
            cord([(x+rr*cos(tau*q/30),h,rr*sin(tau*q/30))for q in range(31)],.003,a)
    elif kind=='tiedlinen':
        box(0,.01,0,W,.02,D,w)
        for j in (-1,1):
            x=j*W*.24;h=.04+.008*(f+(j+1)/2);box(x,.02+h/2,0,W*.43,h,D*.82,iv,ÉTOFFE,.013)
            for i in range(3+f):
                z=(i-(2+f)/2)*D*.51/(2+f)
                cord([(x-W*.19,.024+h,z),(x,.028+h,z+.002),(x+W*.19,.024+h,z)],.0015,w,ÉTOFFE)
            cord([(x,.021,-D*.38),(x,.021+h,-D*.38),(x,.023+h,D*.38),(x,.021,D*.38)],.003,a)
    elif kind=='grainpans':
        for j in (-1,1):
            x=j*W*.24;rr=.041+.003*f
            vessel(x,0,0,[(0,rr*.60),(.005,rr*.68),(.025,rr),(.029,rr),(.029,rr*.85),(.006,rr*.55)],d,GRÈS)
            for i in range(n+2):
                q=tau*i/(n+2);ball(x+rr*.48*cos(q),.016,rr*.48*sin(q),.007,.006,.009,iv if i%2 else w,ÉMAIL)
            beam((x,.020,-rr*.85),(x,.025,-rr*1.50),.005,w)
            ball(x,.034,0,.010,.006,.010,a,ÉMAIL)
    elif kind=='potoval':
        r0=r*1.34;h=.105+.02*f
        vessel(0,0,0,[(0,r0*.65),(.022,r0*.84),(.054,r0),(h,r0*.80),(h+.006,r0*.81),(h+.006,r0*.72),(.025,r0*.62)],iv,GRÈS)
        for x in (-1,1):cord([(r0*x*.75,.04,0),(x*r0*1.25,.065,0),(x*r0*1.25,h*.88,0),(x*r0*.78,h-.004,0)],.006,w,GRÈS)
        for z in (-1,1):box(0,.070,z*(r0+.001),.045,.025,.004,w,ÉTOFFE,.001);box(0,.070,z*(r0+.004),.015,.009,.002,a,ÉTOFFE,.001)
    elif kind=='restingboards':
        box(0,.012,0,W,.024,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.75/n
            box(x,.038+.009*j,0,W*.20,.030+.018*j,D*.82,w)
            beam((x,.054+.018*j,-D*.31),(x,.054+.018*j,D*.31),.002,d)
            box(x,.054+.018*j,D*.28,.018,.006,.018,a,ÉTOFFE,.001)
    else:return Old.stock(m,k,s)

def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old
