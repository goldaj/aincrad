"""Wave19 original role stock, compact visible meshes and neutral wood/stone structure."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r18 as Old, commerce_r17 as Trim
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL
from profils import tour

def stock(m,k,s=1.):
    p=C.P;kind=p['shape'];f=p['form'];a=C.ACC;w=C.WARM;d=C.DARK;iv=C.IVORY
    def box(x,y,z,wx,h,dep,col,mat=BOIS,b=.007):C.plank(m,x*s,y*s,z*s,wx*s,h*s,dep*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(pa,pb,r,col,mat=BOIS):m.poutre(tuple(q*s for q in pa),tuple(q*s for q in pb),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,5)
    def vessel(x,z,y,pts,col,mat=ÉMAIL):tour(m,(x*s,y*s,z*s),[(h*s,r*s)for h,r in pts],col,mat,16,boucher=True)
    def trim(x,y,z,r,h,dep,col,mat=ÉTOFFE):Trim.band(m,x*s,y*s,z*s,r*s,h*s,dep*s,col,mat,16)
    n=3+f;r=.045+.004*f;W=.22+.013*f;D=.14+.009*f
    if kind=='mendedcups':
        rr=r*1.10;h=.073+.016*f
        vessel(0,0,0,[(0,rr*.69),(.013,rr*.85),(.044,rr),(h,rr*.90),(h+.006,rr*.91),(h+.006,rr*.81),(.020,rr*.65)],iv,GRÈS)
        cord([(rr*.84,.021,0),(rr*1.40,.037,0),(rr*1.41,h*.77,0),(rr*.86,h-.004,0)],.006,w,GRÈS)
        for i in range(n):
            angle=.3+i*.15;ball(rr*.99*cos(angle),.034+i*.009,rr*.99*sin(angle),.004,.003,.004,d,LAITON)
        trim(0,h-.006,0,rr*.925,.006,.003,a,ÉMAIL)
    elif kind=='clothbolts':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.07+.01*f
            box(x,.02+h/2,0,ww,h,D*.76,iv,ÉTOFFE,.013)
            for i in range(n):
                y=.035+i*(h-.020)/(n-1);box(x,y,D*.382,ww*.75,.003,.003,w,ÉTOFFE,.001)
            for xx in (-ww*.30,ww*.30):cord([(x+xx,.024,-D*.36),(x+xx,.024+h,-D*.36),(x+xx,.027+h,D*.36),(x+xx,.024,D*.36)],.0025,a)
    elif kind=='lacquertrays':
        C.crate(m,W*s,D*s,.053*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n
            box(x,.061,0,W*.61/n,.016,D*.75,d,BOIS,.004)
            box(x,.071,0,W*.48/n,.004,D*.58,a,ÉMAIL,.001)
        for x in (-W*.42,W*.42):beam((x,.056,-D*.45),(x,.056,D*.45),.004,w)
    elif kind=='buttoncards':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.41;box(x,.031,0,ww,.021,D*.82,iv,ÉTOFFE,.003)
            for i in range(n):z=(i-(n-1)/2)*D*.63/n;trim(x,.049,z,.012+.002*f,.010,.003,a if j>0 else d,GRÈS)
    elif kind=='waxseals':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.71/n;rr=.017+.001*f
            vessel(x,0,.020,[(0,rr*.80),(.005,rr),(.012,rr*.76)],a if j%2 else d,ÉMAIL)
            for q in (-1,1):box(x+q*.004,.034,0,.003,.002,.015,iv,ÉMAIL,.001)
        beam((-W*.40,.038,-D*.29),(W*.40,.038,-D*.29),.005,w)
    elif kind=='grainbaskets':
        rr=r*1.45;h=.061+.008*f
        vessel(0,0,0,[(0,rr*.62),(.013,rr*.77),(h,rr),(h+.004,rr),(h+.004,rr*.89),(.016,rr*.60)],w,BOIS)
        for j in range(3):trim(0,.027+j*(h-.032)/2,0,rr*(.84+.07*j),.006,.0025,d)
        for j in range(n+6):
            q=tau*j/(n+6);ball(rr*.51*cos(q),h*.70,rr*.51*sin(q),.011,.010,.018,iv if j%2 else w,ÉMAIL)
        trim(0,h+.004,0,rr,.006,.003,a)
    elif kind=='spicefolds':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;h=.048+.013*f
            for i in range(3+f):box(x,.024+i*h/(3+f),0,W*.41,.011,D*.74-.004*i,iv,ÉTOFFE,.004)
            box(x,.026+h,0,W*.40,.006,D*.64,w,ÉTOFFE,.001)
            cord([(x,.026,-D*.35),(x,.034+h,-D*.35),(x,.034+h,D*.35),(x,.026,D*.35)],.003,a)
            box(x,.031+h,.012,.024,.004,.03,d,ÉTOFFE,.001)
    elif kind=='smallplates':
        for j in range(2+f):
            rr=.051+.004*f-.003*j;y=j*.016
            vessel(0,0,y,[(0,rr*.71),(.005,rr*.84),(.015,rr),(.018,rr),(.018,rr*.93),(.007,rr*.60)],iv,GRÈS)
            trim(0,y+.016,0,rr+.001,.004,.002,a,ÉMAIL)
        for q in range(n):ang=tau*q/n;ball(.027*cos(ang),.016*(1+f)+.020,.027*sin(ang),.005,.002,.004,w,ÉMAIL)
    elif kind=='hingedfolios':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.21;box(x,.034,0,W*.39,.024,D*.83,d)
            box(x,.049,0,W*.34,.006,D*.72,iv,ÉTOFFE,.001)
            for i in range(n+2):box(x,.054,(i-(n+1)/2)*D*.61/(n+1),W*.28,.002,.003,a if i%2 else w,ÉTOFFE,.001)
        for z in (-D*.30,D*.30):beam((-.008,.048,z),(.008,.048,z),.004,w,LAITON)
    elif kind=='rattanserving':
        box(0,.012,0,W,.024,D,w)
        for x in (-W*.43,W*.43):beam((x,.022,-D*.42),(x,.045,D*.42),.006,d)
        for z in (-D*.42,D*.42):beam((-W*.43,.031,z),(W*.43,.031,z),.006,d)
        for i in range(n+4):
            q=-.39+i*.78/(n+3);beam((q*W,.032,-D*.39),(q*W,.032,D*.39),.0025,iv)
            beam((-W*.39,.035,q*D),(W*.39,.035,q*D),.0025,w)
        for x in (-W*.43,W*.43):cord([(x,.041,-.020),(x,.071,-.015),(x,.071,.015),(x,.041,.020)],.003,a)
    else:return Old.stock(m,k,s)

def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old
