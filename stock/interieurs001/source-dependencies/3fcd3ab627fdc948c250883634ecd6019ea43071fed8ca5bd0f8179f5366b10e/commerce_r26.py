"""Wave26 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r25 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='spoutedpitchers':
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.080+.008*f
            vessel(x,0,0,[(0,rr*.63),(.025,rr),(h*.72,rr*.83),(h,rr*.65),(h+.004,rr*.65),(h+.004,rr*.51),(.012,rr*.51)],iv,GRÈS)
            cord([(x-rr*.61,h*.8,0),(x-rr*1.25,h*.68,0),(x-rr*1.28,h*.4,0),(x-rr*.77,h*.28,0)],.005,w,GRÈS)
            cord([(x+rr*.61,h,0),(x+rr*.94,h+.005,0),(x+rr*1.16,h+.012,0)],.006,a,GRÈS)
    elif kind=='leatherfolios':
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.032+.009*f
            box(x,h/2,0,ww,h,D*.85,iv,ÉTOFFE)
            box(x,.004,0,ww*1.06,.008,D*.92,d)
            box(x,h+.005,0,ww*1.06,.010,D*.92,w)
            for i in range(2+f):box(x,h+.011,-.025+.015*i,ww*.75,.003,.008,a,ÉTOFFE,.001)
            cord([(x-ww*.42,h+.01,-D*.36),(x-ww*.42,h+.01,D*.36)],.002,a)
    elif kind=='wovenbottlebaskets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.038+.003*f
            vessel(x,0,.020,[(0,rr*.66),(.045,rr),(.066+.006*f,rr*.88)],iv,GRÈS)
            for i in range(n):
                y=.035+.007*i;trim(x,y,0,rr*.93,.004,.004,w,ÉTOFFE)
            cord([(x-rr,.065,0),(x,.115+.006*f,0),(x+rr,.065,0)],.004,d)
    elif kind=='spoonracks':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n
            beam((x,.023,-D*.37),(x,.023,D*.19),.004,w)
            ball(x,.023,D*.26,.012,.007,.023,a,BOIS)
        box(0,.031,-D*.17,W*.92,.022,.021,d)
    elif kind=='waxsealboxes':
        C.crate(m,W*s,D*s,.054*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.65/n;rr=.014+.002*f
            vessel(x,0,.055,[(0,rr),(.011,rr),(.014,rr*.90)],a,ÉMAIL)
            ball(x,.069,0,rr*.40,.002,rr*.45,iv,ÉMAIL)
        box(0,.065,-D*.37,W*.80,.022,.012,d)
    elif kind=='rollednapkins':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.023+.004*f
            beam((x,.020+rr,-D*.37),(x,.020+rr,D*.37),rr,iv,ÉTOFFE)
            for z in (-D*.22,D*.22):cord([(x+rr*cos(tau*i/12),.020+rr+rr*sin(tau*i/12),z)for i in range(13)],.002,a)
            cord([(x,.020+2*rr,0),(x+.018,.025+2*rr,.012),(x+.024,.022+rr,.015)],.002,w)
    elif kind=='woodenmeasures':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.004*f;h=.045+.006*f
            vessel(x,0,.020,[(0,rr*.85),(h,rr),(h+.005,rr),(h+.005,rr*.86),(.009,rr*.75)],w,BOIS)
            for i in range(n):q=tau*i/n;box(x+rr*.7*cos(q),.020+h*.85,rr*.7*sin(q),.005,.006,.005,d)
            cord([(x+rr*.80,.020+h*.8,0),(x+rr*1.40,.020+h*.65,0),(x+rr*1.25,.020+h*.22,0),(x+rr*.85,.020+h*.22,0)],.004,d,BOIS)
    elif kind=='stackedtiletrays':
        C.crate(m,W*s,D*s,.048*s,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40
            for i in range(n):
                box(x,.049+.012*i,0,ww,.012,D*.77,iv if i%2 else a,GRÈS,.002)
            box(x,.051+.012*n,0,ww*.66,.003,D*.52,d,ÉMAIL,.001)
    elif kind=='lacebobbins':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.76/n;rr=.009+.0015*f
            beam((x,.020+rr,-D*.35),(x,.020+rr,D*.35),rr,w,BOIS)
            ball(x,.020+rr,-D*.26,rr*1.4,rr*1.4,.011,d,BOIS)
            ball(x,.020+rr,D*.26,rr*1.4,rr*1.4,.011,d,BOIS)
            for z in (-.014,0,.014):cord([(x+rr*1.05*cos(tau*i/10),.020+rr+rr*1.05*sin(tau*i/10),z)for i in range(11)],.0018,iv)
    elif kind=='herbrollboxes':
        C.crate(m,W*s,D*s,.054*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n
            beam((x,.060,-D*.36),(x,.060,D*.36),.009,d,ÉTOFFE)
            for z in (-D*.22,D*.22):ball(x,.065,z,.011,.008,.015,a,ÉTOFFE)
        box(0,.080,-D*.39,W*.76,.012,.026,iv,ÉTOFFE)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_ecran_encadre','atelier_tri_rainures','atelier_bac_rapport'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_ecran_encadre':
        for x in (-w*.39,w*.39):C.plank(m,x,y+.31,-d*.35,.055,.62,.06,C.DARK,BOIS,.008)
        for yy in (y+.10,y+.56):C.plank(m,0,yy,-d*.35,w*.82,.045,.06,C.WARM,BOIS,.006)
        C.plank(m,0,y+.34,-d*.35,w*.74,.43,.025,C.WOOD,BOIS,.007)
        for x in (-w*.24,0,w*.24):m.poutre((x,y+.40,-d*.33),(x,y+.40,-d*.22),.008,C.WARM,BOIS)
        C.stock_row(m,w*.65,y+.001,d*.15,3,C.V,.75)
    elif typ=='atelier_tri_rainures':
        C.plank(m,0,y+.018,-d*.16,w*.78,.035,d*.53,C.WARM,BOIS,.009)
        for x in (-w*.35,-w*.12,w*.12,w*.35):C.plank(m,x,y+.050,-d*.16,.026,.034,d*.51,C.DARK,BOIS,.004)
        C.stock_row(m,w*.62,y+.035,-d*.16,3,C.V+5,.67)
        C.stock_row(m,w*.59,y+.001,d*.24,2,C.V+1,.78)
    else:
        with m.repere(-w*.26,y,-d*.12):
            C.crate(m,w*.36,d*.62,.14,C.WARM)
            C.stock_row(m,w*.31,.07,0,2,C.V+7,.76)
        C.plank(m,w*.20,y+.04,-d*.10,w*.48,.08,d*.60,C.DARK,BOIS,.009)
        C.stock_row(m,w*.40,y+.081,-d*.10,2,C.V,.82)
        C.stock_row(m,w*.62,y+.001,d*.24,2,C.V+3,.73)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
