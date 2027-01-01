"""Wave22 original low-cost trade meshes and three primary furniture silhouettes."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r21 as Old, commerce_r17 as Trim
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
    if kind=='stackedcoasters':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f
            for i in range(2+f):
                vessel(x,0,.020+i*.012,[(0,rr*.92),(.004,rr),(.011,rr),(.012,rr*.93)],d if i%2 else w,BOIS)
            trim(x,.020+(2+f)*.012,0,rr,.004,.003,a,ÉMAIL)
    elif kind=='lacedbundles':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.048+.008*f
            box(x,.020+h/2,0,ww,h,D*.82,iv,ÉTOFFE,.009)
            for i in range(n):
                z=(i-(n-1)/2)*D*.63/n
                cord([(x-ww*.40,.023+h,z),(x+ww*.40,.026+h,z+.005)],.0025,a)
                ball(x-ww*.40,.025+h,z,.003,.003,.003,d,BOIS)
    elif kind=='herbcrates':
        C.crate(m,W*s,D*s,.053*s,w)
        for j in range(n+2):
            x=(j%3-1)*W*.26;z=(j//3-.5)*D*.36
            beam((x,.050,z),(x,.069+.007*f,z+.012),.0025,d,ÉTOFFE)
            ball(x,.073+.007*f,z+.012,.012,.008,.018,a if j%2 else iv,ÉTOFFE)
        box(0,.036,D*.51,W*.35,.021,.004,iv,ÉTOFFE,.001)
    elif kind=='saucestands':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f;h=.052+.008*f
            vessel(x,0,.020,[(0,rr*.64),(.010,rr*.82),(h,rr)],iv,GRÈS)
            vessel(x,0,h+.018,[(0,rr*1.04),(.010,rr*1.04),(.016,rr*.90)],w,BOIS)
            ball(x,h+.043,0,.012,.010,.012,d,BOIS)
            trim(x,h+.021,0,rr*1.05,.004,.002,a,ÉMAIL)
    elif kind=='reedpenkits':
        box(0,.010,0,W,.020,D,w)
        for j in range(n+1):
            x=(j-n/2)*W*.76/(n+1)
            beam((x,.024,-D*.40),(x,.029,D*.36),.0035,w)
            box(x,.030,-D*.27,.009,.003,.016,a,ÉTOFFE,.001)
        box(0,.026,-D*.40,W*.89,.012,.018,d)
    elif kind=='spindleboards':
        box(0,.011,0,W,.022,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.026+.002*f;h=.071+.008*f
            vessel(x,0,.022,[(0,rr),(.009,rr),(.014,rr*.66),(h,rr*.66),(h+.007,rr),(h+.015,rr)],d,BOIS)
            for i in range(n):trim(x,.039+i*.008,0,rr*.72,.006,.003,a if j>0 else iv)
            beam((x,h+.036,0),(x,h+.059,0),.003,w)
    elif kind=='patternplates':
        C.crate(m,W*s,D*s,.044*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;ww=W*.66/n
            box(x,.048,0,ww,.016,D*.72,iv,GRÈS,.004)
            for q in range(2+f):box(x,.058,-D*.27+.012*q,ww*.75,.003,.005,a,ÉMAIL,.001)
    elif kind=='sealedboxes':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.046+.008*f
            box(x,.020+h/2,0,ww,h,D*.81,d,BOIS,.010)
            box(x,.025+h,0,ww*.99,.011,D*.83,w,BOIS,.004)
            box(x,.031+h,-D*.20,.018,.006,.021,a,LAITON,.002)
            for q in (-1,1):box(x+q*ww*.35,.031+h,D*.25,.005,.004,.016,iv,ÉMAIL,.001)
    elif kind=='cupboardsamples':
        box(0,.010,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;ww=W*.65/n;h=.057+.010*f
            box(x,.020+h/2,-D*.08,ww,h,D*.63,w)
            box(x,.020+h/2,D*.247,ww*.79,h*.76,.007,iv,BOIS,.002)
            ball(x+ww*.23,.020+h*.52,D*.26,.006,.006,.004,a,LAITON)
        beam((-W*.45,.021,D*.30),(W*.45,.021,D*.30),.004,d)
    elif kind=='baskettrays':
        C.crate(m,W*s,D*s,.051*s,w)
        for x in (-W*.42,W*.42):cord([(x,.041,-.020),(x,.067,-.012),(x,.067,.012),(x,.041,.020)],.003,d)
        for j in range(n+2):
            x=(j%3-1)*W*.26;z=(j//3-.5)*D*.36
            ball(x,.064,z,.012+.002*f,.013,.012,a if j%2 else iv,ÉTOFFE)
    else:return Old.stock(m,k,s)

def new_display(original,m,w,d,h,kind):
    if kind not in ('etal_croisillons','comptoir_encadre','table_bacs_asym'):return Old.new_display(original,m,w,d,h,kind)
    C.legs(m,w,d,h-.11,C.V%3)
    C.plank(m,0,h-.055,0,w,.11,d,C.WOOD,BOIS,.027)
    if kind=='etal_croisillons':
        # open divided bays: visible low shelf and raised display with side diagonals
        C.plank(m,0,h+.18,-d*.20,w*.87,.055,d*.46,C.WARM,BOIS,.012)
        for x in (-w*.43,w*.43):
            m.poutre((x,h-.001,-d*.42),(x,h+.18,d*.01),.025,C.DARK,BOIS)
            m.poutre((x,h-.001,d*.01),(x,h+.18,-d*.42),.023,C.WOOD,BOIS)
        C.stock_row(m,w*.8,h+.001,d*.22,4,C.V,.75)
        C.stock_row(m,w*.77,h+.209,-d*.20,4,C.V+7,.70)
    elif kind=='comptoir_encadre':
        for x in (-w*.43,w*.43):
            C.plank(m,x,h+.19,-d*.36,.065,.38,.07,C.DARK,BOIS,.013)
        C.plank(m,0,h+.34,-d*.36,w*.88,.07,.07,C.WARM,BOIS,.013)
        for x in (-w*.28,w*.28):
            C.plank(m,x,h+.285,-d*.35,.29,.12,.028,C.DARK,BOIS,.006)
            C.plank(m,x,h+.285,-d*.33,.235,.085,.006,C.IVORY,ÉTOFFE,.002)
        C.stock_row(m,w*.78,h+.001,d*.11,4,C.V,.76)
        C.plank(m,0,h*.36,-d*.12,w*.82,.065,d*.55,C.WARM,BOIS,.014)
        C.stock_row(m,w*.72,h*.36+.033,-d*.10,3,C.V+3,.67)
    else:
        for x,ww,hh in ((-w*.24,w*.44,.17),(w*.24,w*.40,.095)):
            with m.repere(x,h,0):
                C.crate(m,ww,d*.80,hh,C.WARM); C.stock_row(m,ww*.81,.058,.01,3,C.V+int(x*10),.75)
        C.plank(m,0,h-.08,d*.51,w*.82,.03,.021,C.DARK,BOIS,.004)
    for x in (-w*.25,w*.25):
        C.plank(m,x,h-.056,d*.50+.008,.26,.04,.016,C.DARK,BOIS,.004)
        C.plank(m,x,h-.056,d*.50+.018,.2,.027,.005,C.IVORY,ÉTOFFE,.002)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:new_display(disp,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp
