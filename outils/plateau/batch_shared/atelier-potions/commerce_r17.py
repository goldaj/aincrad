"""Wave17 original neutral-material stock with geometry budgets at tiny detail scale.
Closed low-profile ring trim replaces long tubular loops for non-loadbearing accent strips.
"""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r16 as Old
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL
from profils import tour

def band(m,x,y,z,r,h,dep,col,mat=ÉTOFFE,seg=16):
    if not (0<dep<r and h>0 and seg>=8):raise ValueError("invalid closed trim dimensions")
    def pt(q,rr,yy):
        angle=tau*q/seg;return(x+rr*cos(angle),yy,z+rr*sin(angle))
    inner=r-dep
    for i in range(seg):
        j=(i+1)%seg;l=y-h/2;u=y+h/2
        a,b,c,d=pt(i,r,l),pt(j,r,l),pt(j,r,u),pt(i,r,u)
        e,f,g,k=pt(i,inner,l),pt(j,inner,l),pt(j,inner,u),pt(i,inner,u)
        m.face([a,d,c,b],col,mat);m.face([e,f,g,k],col,mat)
        m.face([k,g,c,d],col,mat);m.face([e,a,b,f],col,mat)

def stock(m,k,s=1.):
    p=C.P;kind=p['shape'];f=p['form'];a=C.ACC;w=C.WARM;d=C.DARK;iv=C.IVORY
    def box(x,y,z,wx,h,dep,col,mat=BOIS,b=.007):C.plank(m,x*s,y*s,z*s,wx*s,h*s,dep*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(pa,pb,r,col,mat=BOIS):m.poutre(tuple(q*s for q in pa),tuple(q*s for q in pb),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,5)
    def vessel(x,z,y,pts,col,mat=ÉMAIL):tour(m,(x*s,y*s,z*s),[(h*s,r*s)for h,r in pts],col,mat,16,boucher=True)
    def trim(x,y,z,r,h,dep,col,mat=ÉTOFFE):band(m,x*s,y*s,z*s,r*s,h*s,dep*s,col,mat,16)
    n=3+f;r=.045+.004*f;W=.22+.013*f;D=.14+.009*f
    if kind=='crossbowls':
        for j in (-1,1):
            x=j*W*.24;rr=.041+.003*f;h=.041+.008*f
            vessel(x,0,0,[(0,rr*.55),(.009,rr*.71),(h,rr),(h+.006,rr),(h+.006,rr*.89),(.013,rr*.57)],iv,GRÈS)
            trim(x,h-.009,0,rr*.986,.005,.003,a,ÉMAIL)
            for i in range(n):
                xx=x+(i-(n-1)/2)*.012;beam((xx,.014,-rr*.45),(xx,.014,rr*.45),.0025,w,ÉMAIL)
    elif kind=='grainjars':
        r0=r*1.35;h=.11+.018*f
        vessel(0,0,0,[(0,r0*.75),(.019,r0),(.077,r0),(h,r0*.79),(h+.006,r0*.84)],w,GRÈS)
        trim(0,.044,0,r0+.001,.009,.003,a,ÉMAIL);trim(0,.066,0,r0+.001,.006,.003,d,ÉMAIL)
        vessel(0,0,h+.004,[(0,r0*.86),(.011,r0*.86),(.018,r0*.72)],iv,BOIS);ball(0,h+.035,0,.013,.014,.013,d,BOIS)
        box(0,.051,r0+.001,.045,.021,.004,iv,ÉTOFFE,.001)
    elif kind=='displaykeys':
        box(0,.011,0,W,.022,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.78/n
            trim(x-.003,.029,-D*.18,.013,.004,.003,w,LAITON)
            beam((x,.035,-D*.12),(x,.036,D*.27),.0035,d,FER)
            box(x+.008,.037,D*.24,.017,.007,.013,a,BOIS,.002)
    elif kind=='cuttingmats':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.42
            box(x,.031,0,ww,.016,D*.84,iv,ÉTOFFE,.004)
            for i in range(n):
                z=(i-(n-1)/2)*D*.63/n;box(x,.040,z,ww*.84,.002,.003,a,ÉTOFFE,.001)
            for i in range(3):xx=x+(i-1)*ww*.28;box(xx,.040,0,.003,.002,D*.74,d,ÉTOFFE,.001)
    elif kind=='linenracks':
        box(0,.012,0,W,.024,D,w)
        for x in (-W*.38,W*.38):beam((x,.024,-D*.30),(x,.13+.02*f,.015),.008,d)
        beam((-W*.40,.13+.02*f,.015),(W*.40,.13+.02*f,.015),.008,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.74/n;h=.068+.011*(j%3);box(x,.13+.02*f-h/2,.016,W*.6/n,h,.008,iv,ÉTOFFE,.002)
            box(x,.13+.02*f-h+.011,.021,W*.56/n,.008,.002,a,ÉTOFFE,.001)
    elif kind=='samplestone':
        box(0,.012,0,W,.024,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.78/n;h=.028+.009*(j%3)+.004*f
            box(x,.024+h/2,0,W*.70/n,h,D*.62,iv if j%2 else d,GRÈS,.008)
            box(x,.025+h,D*.18,W*.56/n,.002,.018,a,ÉMAIL,.001)
    elif kind=='bowlstands':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.25;rr=.035+.003*f
            for q in (-1,1):beam((x+q*.022,.022,-.021),(x+q*.019,.073,.014),.005,d)
            vessel(x,.014,.063,[(0,rr*.52),(.008,rr*.73),(.037,rr),(.041,rr),(.041,rr*.90),(.010,rr*.56)],iv,GRÈS)
            trim(x,.099,.014,rr,.004,.002,a,ÉMAIL)
    elif kind=='woodenladles':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.032+.003*f
            vessel(x,.028,.022,[(0,rr*.55),(.007,rr*.76),(.025,rr),(.028,rr),(.028,rr*.88),(.008,rr*.58)],w,BOIS)
            beam((x,.040,-.001),(x,.042,-D*.47),.006,d)
            trim(x,.043,-D*.43,.009,.004,.002,a,LAITON)
    elif kind=='ribboncards':
        box(0,.012,0,W,.024,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;ww=W*.68/n;hh=.057+.013*f+.005*(j%2)
            box(x,.024+hh/2,-.01,ww,hh,D*.56,d)
            box(x,.027+hh/2,-.008,ww*.82,hh*.79,D*.59,iv,ÉTOFFE,.004)
            for i in range(2+f):box(x,.030+hh*.24+i*.008,D*.30,ww*.78,.004,.003,a,ÉTOFFE,.001)
    elif kind=='tiletrays':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n+1):
            x=(j%3-1)*W*.26;z=(j//3-.5)*D*.4
            box(x,.054,z,.038,.015,.035,iv if j%2 else d,GRÈS,.003)
            box(x,.062,z,.020,.002,.017,a,ÉMAIL,.001)
    else:return Old.stock(m,k,s)

def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old
