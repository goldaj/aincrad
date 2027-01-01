"""Wave23 original trade props and furniture display structures."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r22 as Old, commerce_r17 as Trim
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
    if kind=='tieredmugs':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.033+.004*f;h=.055+.010*f
            vessel(x,0,.020,[(0,rr*.67),(.010,rr*.83),(h,rr),(h+.006,rr),(h+.006,rr*.89),(.015,rr*.61)],iv,GRÈS)
            cord([(x+rr*.90,.038,0),(x+rr*1.35,.052,0),(x+rr*.91,.020+h,0)],.005,w,GRÈS)
            trim(x,.020+h-.005,0,rr,.006,.003,a,ÉMAIL)
    elif kind=='threadpackets':
        C.crate(m,W*s,D*s,.046*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;ww=W*.66/n
            box(x,.050,0,ww,.015,D*.72,iv,ÉTOFFE,.005)
            for i in range(3+f):box(x,.060,-D*.25+.011*i,ww*.75,.003,.006,a,ÉTOFFE,.001)
    elif kind=='berrybaskets':
        rr=r*1.33;h=.043+.008*f
        vessel(0,0,0,[(0,rr*.65),(.010,rr*.81),(h,rr),(h+.005,rr),(h+.005,rr*.88),(.013,rr*.64)],w,BOIS)
        trim(0,h+.004,0,rr+.001,.005,.003,d)
        for j in range(n+5):
            q=tau*j/(n+5);ball(rr*.51*cos(q),.028,rr*.51*sin(q),.012,.013,.012,a if j%2 else iv,ÉMAIL)
    elif kind=='wheelseals':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.76/n;rr=.016+.002*f
            vessel(x,0,.020,[(0,rr*.80),(.005,rr),(.014,rr*.83)],d,BOIS)
            trim(x,.036,0,rr*.84,.005,.003,a,LAITON)
            box(x,.038,0,.009,.005,.017,iv,ÉMAIL,.001)
    elif kind=='miniarches':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.25;ww=W*.37;h=.065+.012*f
            for q in (-1,1):box(x+q*ww*.40,.022+h/2,0,.012,h,D*.55,iv,GRÈS,.004)
            pts=[(x-ww*.40,.022+h,0),(x-ww*.27,.022+h+.018,0),(x,.022+h+.026,0),(x+ww*.27,.022+h+.018,0),(x+ww*.40,.022+h,0)]
            cord(pts,.008,w,BOIS)
            box(x,.022+h*.44,D*.22,ww*.72,.012,.008,a,BOIS,.001)
    elif kind=='wallhookcards':
        box(0,.011,0,W,.022,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.76/n;ww=W*.68/n;h=.071+.008*f
            box(x,.022+h/2,-D*.18,ww,h,.018,d)
            cord([(x,.032,-D*.16),(x,.047,-D*.02),(x,.062,D*.09),(x,.076,D*.005)],.004,w,LAITON)
            ball(x,.022+h*.78,-D*.166,.006,.006,.003,a,ÉMAIL)
    elif kind=='rolledclothsets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.029+.003*f
            beam((x,.020+rr,-D*.38),(x,.020+rr,D*.38),rr,iv,ÉTOFFE)
            for z in (-D*.22,D*.19):cord([(x+rr*cos(tau*q/16),.020+rr+rr*sin(tau*q/16),z)for q in range(17)],.0025,a)
    elif kind=='claydroppers':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,0,1):
            x=j*W*.26;rr=.024+.002*f;h=.068+.008*f
            vessel(x,0,.020,[(0,rr*.75),(.012,rr),(.044,rr),(h,rr*.50),(h+.006,rr*.52)],iv,GRÈS)
            vessel(x,0,.020+h,[(0,rr*.52),(.016,rr*.48)],w,BOIS)
            box(x,.052,rr+.001,.019,.016,.003,a,ÉTOFFE,.001)
    elif kind=='breadservings':
        box(0,.01,0,W,.020,D,w)
        for j in range(n+1):
            x=(j%3-1)*W*.27;z=(j//3-.5)*D*.37
            ball(x,.020+.017,z,.022,.017+.002*f,.020,'bd9b69',ÉMAIL)
            box(x,.052+.002*f,z,.014,.002,.003,iv,ÉMAIL,.001)
    elif kind=='insettrays':
        C.crate(m,W*s,D*s,.045*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.75/n;ww=W*.66/n
            box(x,.050,0,ww,.010,D*.70,d,BOIS,.003)
            box(x,.057,0,ww*.70,.004,D*.58,a,ÉMAIL,.001)
        for x in (-W*.42,W*.42):beam((x,.048,-D*.39),(x,.048,D*.39),.004,w)
    else:return Old.stock(m,k,s)

def new_display(original,m,w,d,h,kind):
    if kind not in ('socle_double','presentoir_bords','etal_divise_dos'):return Old.new_display(original,m,w,d,h,kind)
    C.legs(m,w,d,h-.11,C.V%3)
    C.plank(m,0,h-.055,0,w,.11,d,C.WOOD,BOIS,.027)
    if kind=='socle_double':
        # Wide low table and elevated pair of open display blocks on one side.
        for x,hh in ((-w*.24,.12),(w*.24,.22)):
            C.plank(m,x,h+hh/2,-d*.13,w*.42,hh,d*.57,C.WARM,BOIS,.018)
            with m.repere(x,h+hh,-d*.13):C.stock_row(m,w*.36,.001,0,2,C.V+int(x*10),.73)
        C.stock_row(m,w*.83,h+.001,d*.29,4,C.V+8,.68)
    elif kind=='presentoir_bords':
        # Three small low frames with lateral stiles and back ledges.
        for j in (-1,0,1):
            x=j*w*.30;ww=w*.28
            with m.repere(x,h,0):
                for xx in (-ww*.44,ww*.44):C.plank(m,xx,.055,-d*.03,.045,.11,d*.70,C.DARK,BOIS,.008)
                C.plank(m,0,.039,-d*.35,ww*.90,.075,.045,C.WARM,BOIS,.007)
                C.stock_row(m,ww*.76,.001,0,2,C.V+j,.75)
        C.plank(m,0,h*.36,-d*.12,w*.82,.065,d*.55,C.WARM,BOIS,.014)
        C.stock_row(m,w*.72,h*.36+.033,-d*.10,3,C.V+3,.67)
    else:
        # Split rear platform with a visible work/sample column at center.
        for x in (-w*.27,w*.27):
            C.plank(m,x,h+.19,-d*.23,w*.40,.06,d*.42,C.WARM,BOIS,.015)
            C.plank(m,x,h+.095,-d*.37,w*.40,.19,.055,C.DARK,BOIS,.008)
            with m.repere(x,h+.22,-d*.23):C.stock_row(m,w*.36,.001,0,2,C.V+int(x*10),.71)
        C.plank(m,0,h+.16,-d*.30,.065,.32,.075,C.DARK,BOIS,.008)
        C.plank(m,0,h+.29,-d*.30,w*.17,.14,.030,C.WARM,BOIS,.005)
        C.plank(m,0,h+.29,-d*.279,w*.14,.10,.006,C.IVORY,ÉTOFFE,.002)
        C.stock_row(m,w*.81,h+.001,d*.19,4,C.V,.75)
    for x in (-w*.25,w*.25):
        C.plank(m,x,h-.056,d*.50+.008,.26,.04,.016,C.DARK,BOIS,.004)
        C.plank(m,x,h-.056,d*.50+.018,.2,.027,.005,C.IVORY,ÉTOFFE,.002)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:new_display(disp,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp
