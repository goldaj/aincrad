"""Wave21 trade props and distinct compact display structures; neutral materials."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r20 as Old, commerce_r17 as Trim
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
    if kind=='jamjars':
        for j in (-1,1):
            x=j*W*.24;rr=.038+.002*f;h=.073+.012*f
            vessel(x,0,0,[(0,rr*.71),(.015,rr),(h,rr),(h+.006,rr*.90)],iv,GRÈS)
            vessel(x,0,h+.004,[(0,rr*1.04),(.012,rr*1.04),(.018,rr*.93)],d,BOIS)
            trim(x,h+.014,0,rr*1.05,.004,.002,a)
            box(x,.043,rr+.001,.05,.024,.004,w,ÉTOFFE,.001)
    elif kind=='carvedslats':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.78/n;ww=W*.66/n
            box(x,.028,0,ww,.016,D*.81,d)
            for i in range(3+f):box(x,.038,-D*.29+i*D*.58/(2+f),ww*.78,.003,.006,a,ÉMAIL,.001)
    elif kind=='liddedurns':
        rr=r*1.37;h=.095+.017*f
        vessel(0,0,0,[(0,rr*.70),(.020,rr*.85),(.044,rr),(h,rr*.72),(h+.009,rr*.79)],w,GRÈS)
        vessel(0,0,h+.004,[(0,rr*.80),(.009,rr*.82),(.023,rr*.63)],iv,GRÈS)
        ball(0,h+.033,0,.014,.010,.014,d,BOIS)
        for i in range(n):q=tau*i/n;ball(rr*.93*cos(q),.061,rr*.93*sin(q),.006,.010,.006,a,ÉMAIL)
    elif kind=='patchrolls':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.027+.003*f
            beam((x,.020+rr,-D*.38),(x,.020+rr,D*.38),rr,iv,ÉTOFFE)
            cord([(x+rr*cos(tau*q/16),.020+rr+rr*sin(tau*q/16),0)for q in range(17)],.003,a)
            box(x,.023+rr*2,.012,.018,.004,.029,w,ÉTOFFE,.001)
    elif kind=='grainbags':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.063+.012*f
            vessel(x,0,.020,[(0,rr*.75),(.021,rr),(.054,rr*.87),(h,rr*.54),(h+.014,rr*.66)],iv,ÉTOFFE)
            trim(x,.020+h,0,rr*.62,.005,.002,d)
            for q in range(n):ang=tau*q/n;ball(x+rr*.50*cos(ang),.020+h+.014,rr*.50*sin(ang),.006,.005,.008,w,ÉMAIL)
            box(x,.050,rr+.001,.027,.014,.003,a,ÉTOFFE,.001)
    elif kind=='smallteaforms':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f;h=.052+.008*f
            vessel(x,0,.020,[(0,rr*.60),(.013,rr*.82),(h,rr),(h+.005,rr),(h+.005,rr*.86),(.015,rr*.55)],iv if j>0 else w,GRÈS)
            trim(x,.020+h-.007,0,rr,.005,.002,a,ÉMAIL)
            cord([(x+rr*.84,.046,0),(x+rr*1.36,.059,0),(x+rr*.86,.020+h,0)],.005,d,GRÈS)
    elif kind=='labeldrawers':
        C.crate(m,W*s,D*s,.057*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.76/n;box(x,.064,0,W*.67/n,.024,D*.69,iv,ÉTOFFE,.004)
            box(x,.078,0,W*.55/n,.002,.025,a,ÉTOFFE,.001)
        box(0,.044,D*.51,W*.35,.021,.004,d,BOIS,.001)
    elif kind=='linenpockets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.045+.007*f
            box(x,.020+h/2,0,ww,h,D*.82,iv,ÉTOFFE,.009)
            box(x,.024+h,.018,ww*.72,.004,D*.34,w,ÉTOFFE,.002)
            for q in range(3+f):box(x,.026+h,-D*.24+.008*q,ww*.78,.002,.002,a,ÉTOFFE,.001)
    elif kind=='crockrests':
        rr=r*1.52
        trim(0,.028,0,rr,.050,.012,d,BOIS)
        for q in range(n):
            ang=tau*q/n;xx=rr*.73*cos(ang);zz=rr*.73*sin(ang)
            beam((xx,.001,zz),(xx,.050,zz),.007,w)
            ball(xx,.053,zz,.009,.006,.009,a,ÉMAIL)
        trim(0,.054,0,rr+.003,.005,.003,w,BOIS)
    elif kind=='shallowbaskets':
        rr=r*1.45;h=.040+.008*f
        vessel(0,0,0,[(0,rr*.70),(.008,rr*.84),(h,rr),(h+.005,rr),(h+.005,rr*.90),(.012,rr*.71)],w,BOIS)
        trim(0,h+.004,0,rr+.001,.006,.003,d)
        for x in (-1,1):cord([(x*rr*.96,.030,-.016),(x*rr*1.12,h+.018,-.012),(x*rr*1.12,h+.018,.012),(x*rr*.96,.030,.016)],.004,w)
        for j in range(n):angle=tau*j/n;ball(rr*.45*cos(angle),.030,rr*.45*sin(angle),.011,.010,.015,a if j%2 else iv,ÉTOFFE)
    else:return Old.stock(m,k,s)

def new_display(original,m,w,d,h,kind):
    if kind not in ('comptoir_aile','etagere_arc','etal_trois_niveaux'):return Old.new_display(original,m,w,d,h,kind)
    C.legs(m,w,d,h-.11,C.V%3)
    if kind=='comptoir_aile':
        C.plank(m,0,h-.055,0,w,.11,d*.70,C.WOOD,BOIS,.024)
        for x in (-w*.35,w*.35):
            C.plank(m,x,h-.035,d*.31,w*.29,.07,d*.34,C.WARM,BOIS,.018)
            C.plank(m,x*.91,h-.18,-.018,.08,.23,d*.78,C.DARK,BOIS,.010)
            with m.repere(x,h+.001,0):C.stock_row(m,w*.24,.001,0,2,C.V+int(x*10),.73)
        C.stock_row(m,w*.30,h+.001,-d*.13,2,C.V+5,.76)
        C.plank(m,0,h*.36,-d*.13,w*.81,.065,d*.60,C.WARM,BOIS,.014)
    elif kind=='etagere_arc':
        C.plank(m,0,h-.055,0,w,.11,d,C.WOOD,BOIS,.027)
        for x in (-w*.42,w*.42):
            C.plank(m,x,h+.28,-d*.30,.075,.56,.075,C.DARK,BOIS,.013)
        C.plank(m,0,h+.32,-d*.23,w*.88,.06,d*.41,C.WARM,BOIS,.014)
        # rear arch shape supported by paired posts, no front obstruction
        pts=[(-w*.42,h+.53,-d*.30),(-w*.29,h+.65,-d*.30),(0,h+.70,-d*.30),(w*.29,h+.65,-d*.30),(w*.42,h+.53,-d*.30)]
        m.courbe(pts,.030,C.WARM,BOIS,6)
        C.stock_row(m,w*.80,h+.001,d*.16,4,C.V,.75)
        C.stock_row(m,w*.79,h+.352,-d*.23,4,C.V+7,.68)
    else:
        C.plank(m,0,h-.055,0,w,.11,d,C.WOOD,BOIS,.027)
        C.plank(m,0,h+.080,-d*.12,w*.86,.16,d*.55,C.WARM,BOIS,.015)
        C.plank(m,0,h+.230,-d*.29,w*.79,.14,d*.31,C.DARK,BOIS,.013)
        for x in (-w*.41,w*.41):C.plank(m,x,h+.10,-d*.18,.052,.20,d*.49,C.WARM,BOIS,.007)
        C.stock_row(m,w*.83,h+.001,d*.29,4,C.V,.68)
        C.stock_row(m,w*.79,h+.161,-d*.065,4,C.V+5,.67)
        C.stock_row(m,w*.72,h+.301,-d*.29,4,C.V+9,.65)
    for x in (-w*.25,w*.25):
        C.plank(m,x,h-.056,d*.50+.008,.26,.04,.016,C.DARK,BOIS,.004)
        C.plank(m,x,h-.056,d*.50+.018,.2,.027,.005,C.IVORY,ÉTOFFE,.002)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:new_display(disp,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp
