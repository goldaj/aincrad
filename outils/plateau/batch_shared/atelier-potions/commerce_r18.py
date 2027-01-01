"""Wave18 original authored shop props, muted structural palette and low-profile detail."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r17 as Old
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL
from profils import tour

def stock(m,k,s=1.):
    p=C.P;kind=p['shape'];f=p['form'];a=C.ACC;w=C.WARM;d=C.DARK;iv=C.IVORY
    def box(x,y,z,wx,h,dep,col,mat=BOIS,b=.007):C.plank(m,x*s,y*s,z*s,wx*s,h*s,dep*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(pa,pb,r,col,mat=BOIS):m.poutre(tuple(q*s for q in pa),tuple(q*s for q in pb),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,5)
    def vessel(x,z,y,pts,col,mat=ÉMAIL):tour(m,(x*s,y*s,z*s),[(h*s,r*s)for h,r in pts],col,mat,16,boucher=True)
    def trim(x,y,z,r,h,dep,col,mat=ÉTOFFE):Old.band(m,x*s,y*s,z*s,r*s,h*s,dep*s,col,mat,16)
    n=3+f;r=.045+.004*f;W=.22+.013*f;D=.14+.009*f
    if kind=='stackedflatbreads':
        box(0,.01,0,W,.020,D,w)
        for j in range(2+f):
            rr=.050+.002*(j%2);h=.012+.003*f;y=.020+j*h
            vessel(0,0,y,[(0,rr*.83),(.004,rr),(h-.003,rr*.95),(h,rr*.83)],'bc985e'if j%2 else 'b28c55',ÉMAIL)
        for j in range(n):
            angle=tau*j/n;ball(.035*cos(angle),.02+(2+f)*(.012+.003*f),.035*sin(angle),.005,.002,.003,iv,ÉMAIL)
    elif kind=='packedcups':
        C.crate(m,W*s,D*s,.065*s,w)
        for j in (-1,1):
            x=j*W*.24;rr=.033+.004*f;h=.064+.009*f
            vessel(x,0,.053,[(0,rr*.64),(.010,rr*.78),(h,rr),(h+.006,rr),(h+.006,rr*.89),(.013,rr*.63)],iv,GRÈS)
            trim(x,.053+h-.012,0,rr*.975,.005,.003,a,ÉMAIL)
            box(x,.068,-D*.30,rr*1.67,.022,.018,d,ÉTOFFE,.005)
    elif kind=='knottedties':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.80/n
            cord([(x-.009,.025,-D*.38),(x+.009,.032,-D*.22),(x-.009,.032,0),(x+.009,.026,D*.37)],.003,w)
            cord([(x+.009,.025,-D*.38),(x-.009,.032,-D*.22),(x+.009,.032,0),(x-.009,.026,D*.37)],.003,a)
            ball(x,.036,.004,.007,.006,.007,d,ÉTOFFE)
    elif kind=='foliojackets':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            y=.025+j*.012;ww=W*.82-j*.004
            box(0,y,-.002*j,ww,.011,D*.74,iv,ÉTOFFE,.001)
            box(0,y-.004,-.002*j,ww+.004,.004,D*.78,d)
        y=.026+n*.012;box(0,y,0,W*.87,.009,D*.81,w,BOIS,.003)
        box(0,y+.006,.003,W*.46,.003,D*.46,a,ÉTOFFE,.001)
        for x in (-W*.38,W*.38):box(x,y+.008,0,.012,.003,D*.62,iv,ÉTOFFE,.001)
    elif kind=='beadtrays':
        C.crate(m,W*s,D*s,.047*s,w)
        for j in range(n+3):
            x=(j%3-1)*W*.27;z=(j//3-.5)*D*.37
            trim(x,.053,z,.012+.002*f,.012,.004,a if j%2 else iv,GRÈS)
        box(0,.033,D*.51,W*.35,.021,.004,iv,ÉTOFFE,.001)
    elif kind=='threadspokes':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.25;rr=.028+.004*f;h=.070+.009*f
            vessel(x,0,.020,[(0,rr),(.008,rr),(.013,rr*.64),(h,rr*.64),(h+.008,rr),(h+.013,rr)],d,BOIS)
            for i in range(n+1):trim(x,.039+i*.008,0,rr*.70,.006,.0025,a if j>0 else iv)
    elif kind=='sieveframes':
        box(0,.011,0,W,.022,D,w)
        rr=.064+.005*f;y=.028
        trim(0,y+.012,0,rr,.024,.009,d,BOIS)
        for i in range(n+4):
            q=-.052+.104*i/(n+3);r0=rr*.84
            if abs(q)>=r0:continue
            span=(r0*r0-q*q)**.5
            beam((q,y+.005,-span),(q,y+.005,span),.0014,iv)
            beam((-span,y+.009,q),(span,y+.009,q),.0014,w)
        trim(0,y+.025,0,rr,.004,.003,a,BOIS)
    elif kind=='foldedaprons':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.41;h=.033+.007*f
            box(x,.020+h/2,0,ww,h,D*.82,iv if j<0 else w,ÉTOFFE,.009)
            box(x,.021+h,D*.09,ww*.49,.004,.043,a,ÉTOFFE,.002)
            for side in (-1,1):cord([(x+side*ww*.35,.024+h,-D*.32),(x+side*ww*.20,.030+h,-D*.13),(x+side*ww*.26,.025+h,D*.04)],.0025,d)
    elif kind=='teaewer':
        rr=r*1.24;h=.072+.014*f
        vessel(0,0,0,[(0,rr*.67),(.013,rr*.88),(.037,rr),(h,rr*.72),(h+.008,rr*.78)],iv,GRÈS)
        vessel(0,0,h+.006,[(0,rr*.77),(.011,rr*.77),(.020,rr*.60)],w,GRÈS)
        ball(0,h+.032,0,.013,.008,.013,d,BOIS)
        cord([(-rr*.82,.030,0),(-rr*1.47,.05,0),(-rr*1.47,h*.75,0),(-rr*.72,h,0)],.006,w,GRÈS)
        beam((rr*.7,.044,0),(rr*1.26,h*.78,0),.012,iv,GRÈS)
        trim(0,.040,0,rr+.001,.005,.003,a,ÉMAIL)
    elif kind=='hingedboxes':
        C.crate(m,W*s,D*s,.057*s,w)
        box(0,.065,-D*.28,W*.94,.016,D*.33,d)
        for x in (-W*.29,W*.29):
            beam((x,.073,-D*.41),(x,.073,-D*.15),.005,w,LAITON)
        for j in range(n):
            x=(j-(n-1)/2)*W*.71/n;box(x,.067,D*.12,.028,.021,.045,iv,ÉTOFFE,.004)
        box(0,.038,D*.51,.026,.018,.006,a,LAITON,.002)
    else:return Old.stock(m,k,s)

def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old
