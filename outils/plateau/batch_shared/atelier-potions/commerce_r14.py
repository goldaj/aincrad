"""Wave14 stock displays, original handcrafted fictional trade assets; no gameplay."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r13 as Old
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
    if kind=='pouches':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;h=.073+.009*(f+(j+1)/2)
            ball(x,.023+h*.45,0,W*.20,h*.43,D*.40,a if j>0 else iv,ÉTOFFE)
            vessel(x,0,.022+h*.65,[(0,r*.60),(.032,r*.35),(.042,r*.48)],d,ÉTOFFE)
            cord([(x+r*.34*cos(tau*i/28),.025+h*.65+.03,r*.34*sin(tau*i/28))for i in range(29)],.003,w)
            cord([(x+.014,.025+h*.65+.03,0),(x+.029,.025+h*.65+.014,.013),(x+.032,.045,.02)],.0025,w)
    elif kind=='bristlebrushes':
        box(0,.012,0,W,.024,D,w)
        for j in (-1,1):
            x=j*W*.25;h=.085+.01*f
            box(x,.043,D*.20,.067,.027,.077,d)
            beam((x,.050,-D*.01),(x,.055,-D*.45),.007,w)
            for i in range(n+2):
                for q in (-1,0,1):
                    xx=x+(i-(n+1)/2)*.010;zz=D*.20+q*.022
                    beam((xx,.056,zz),(xx+.001*q,h,zz+.002*q),.0025,a if i%2 else iv,ÉTOFFE)
    elif kind=='claydishes':
        for j in (-1,1):
            x=j*W*.24;rr=r*(.86+.08*(j+1));h=.028+.006*f
            vessel(x,0,0,[(0,rr*.75),(.007,rr*.82),(h,rr),(h+.007,rr),(h+.007,rr*.90),(.009,rr*.69)],a if j>0 else iv,GRÈS)
            for i in range(5+f):
                ang=tau*i/(5+f);ball(x+rr*.63*cos(ang),.013,rr*.63*sin(ang),.007,.003,.006,d,ÉMAIL)
    elif kind=='bottlestands':
        box(0,.014,0,W,.028,D,w)
        for x in (-W*.42,W*.42):beam((x,.027,-D*.35),(x,.13+.012*f,-D*.35),.008,d)
        beam((-W*.45,.13+.012*f,-D*.35),(W*.45,.13+.012*f,-D*.35),.008,w)
        for j in (-1,0,1):
            x=j*W*.25;rr=.024;h=.085+.009*(j+1+f)
            vessel(x,.014,.028,[(0,rr*.83),(.012,rr),(.055,rr), (h,rr*.46),(h+.005,rr*.48)],a if j%2 else iv,ÉMAIL)
            ball(x,.028+h+.011,.014,.009,.010,.009,d,BOIS)
        beam((-W*.42,.068,D*.39),(W*.42,.068,D*.39),.006,d)
    elif kind=='woodcutblocks':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.24;box(x,.038,0,W*.42,.030,D*.82,d)
            for i in range(n):
                xx=x+(i-(n-1)/2)*W*.33/n
                cord([(xx,.055,-D*.30),(xx+.004,.059,0),(xx,.055,D*.30)],.003,a,ÉMAIL)
            for z in (-D*.22,D*.22):beam((x-W*.17,.057,z),(x+W*.17,.057,z),.0025,iv,ÉMAIL)
    elif kind=='wovenbottomboxes':
        box(0,.010,0,W,.020,D,d)
        for x in (-W*.45,W*.45):box(x,.054,0,.015,.072,D,w)
        for z in (-D*.45,D*.45):box(0,.054,z,W,.072,.015,w)
        for i in range(n+5):
            x=(i-(n+4)/2)*W*.85/(n+4);beam((x,.036,-D*.40),(x,.036,D*.40),.003,iv)
            for zz in (-D*.41,D*.41):beam((x,.030,zz),(x,.085,zz),.003,a,ÉTOFFE)
        for j in range(2+f):ball((j-(1+f)/2)*W*.66/(2+f),.055,0,.025,.025,.027,a if j%2 else iv,ÉTOFFE)
    elif kind=='tassels':
        box(0,.012,0,W,.024,D,w)
        for x in (-W*.43,W*.43):beam((x,.024,-D*.2),(x,.17+.018*f,-D*.2),.009,d)
        beam((-W*.43,.17+.018*f,-D*.2),(W*.43,.17+.018*f,-D*.2),.009,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.75/n;h=.17+.018*f;cord([(x,h,-D*.2),(x,h-.055,-D*.05)],.0035,a)
            ball(x,h-.065,-D*.05,.013,.012,.013,iv,ÉTOFFE)
            for i in range(7):
                aa=tau*i/7;beam((x+.005*cos(aa),h-.075,-D*.05+.005*sin(aa)),(x+.012*cos(aa),h-.127,-D*.05+.012*sin(aa)),.0023,a if j%2 else d,ÉTOFFE)
    elif kind=='rolledscrolls':
        box(0,.010,0,W,.02,D,w)
        for j in (-1,1):
            x=j*W*.24;h=.04+.008*(f+(j+1)/2);r0=.023+.002*f
            beam((x,.02+r0,-D*.4),(x,.02+r0,D*.4),r0,iv,ÉTOFFE)
            cord([(x+r0*cos(tau*i/24),.02+r0+r0*sin(tau*i/24),.011)for i in range(25)],.003,d)
            box(x,.026+r0*2,-.01,.018,.005,.028,a,ÉTOFFE,.001)
    elif kind=='petaltrays':
        vessel(0,0,0,[(0,r*.9),(.009,r*1.35),(.037,r*1.8),(.041,r*1.8),(.041,r*1.65),(.014,r)],d,GRÈS)
        for j in range(n+4):
            q=tau*j/(n+4);xx=r*1.05*cos(q);zz=r*1.05*sin(q)
            ball(xx,.036,zz,.016,.009,.013,a if j%2 else iv,ÉTOFFE)
            ball(xx*.55,.038,zz*.55,.011,.007,.012,w,ÉTOFFE)
        ball(0,.047,0,.020,.013,.020,a,ÉTOFFE)
    elif kind=='tableornaments':
        box(0,.01,0,W,.02,D,w)
        for j in (-1,1):
            x=j*W*.24;h=.07+.015*(f+(j+1)/2)
            vessel(x,0,.02,[(0,r*.76),(.012,r*.76),(.024,r*.48),(h,r*.30),(h+.015,r*.60)],d,BOIS)
            ball(x,h+.045,0,r*.47,.029,r*.47,a if j>0 else iv,GRÈS)
            for i in range(n):q=tau*i/n;ball(x+r*.27*cos(q),h+.063,r*.27*sin(q),.008,.009,.008,d,ÉMAIL)
    else:return Old.stock(m,k,s)

def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old
