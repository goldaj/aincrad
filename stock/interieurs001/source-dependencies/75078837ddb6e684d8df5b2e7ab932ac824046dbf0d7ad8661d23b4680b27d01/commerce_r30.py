"""Wave30 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r29 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='nestedbowls':
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f
            vessel(x,0,0,[(0,rr*.62),(.012,rr*.82),(.032,rr),( .036,rr),( .036,rr*.88),(.013,rr*.58)],w,GRÈS)
            rr2=rr*.69
            vessel(x,0,.013,[(0,rr2*.70),(.008,rr2*.90),(.026,rr2),(.030,rr2),(.030,rr2*.86),(.010,rr2*.58)],iv,GRÈS)
            trim(x,.043,0,rr2,.004,.002,a,ÉMAIL)
    elif kind=='bookstands':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.080+.008*f
            box(x,.020+h*.50,-D*.12,ww,h,.024,d)
            box(x,.020+h*.55,-D*.09,ww*.84,h*.77,.017,iv,ÉTOFFE,.003)
            for i in range(3+f):box(x,.028+i*.009,-D*.078,ww*.65,.002,.003,a,ÉTOFFE,.001)
            beam((x,.020,-D*.37),(x,.020+h*.75,-D*.15),.005,w)
    elif kind=='strapbucklepacks':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;ww=W*.63/n
            box(x,.024,0,ww,.008,D*.80,d,ÉTOFFE,.002)
            for z in (-D*.30,D*.30):
                for xx in (-ww*.38,ww*.38):box(x+xx,.031,z,.004,.006,.034,a,LAITON,.001)
                for zz in (-.014,.014):box(x,.031,z+zz,ww*.75,.006,.004,a,LAITON,.001)
    elif kind=='decorativeknottedcords':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.025+.004*f
            for i in range(2+f):
                r2=rr*(.60+.12*i);cord([(x+r2*cos(tau*k/24),.025+i*.004,r2*sin(tau*k/24))for k in range(25)],.003,w)
            cord([(x,.030,rr*.60),(x-rr*.38,.036,rr*.95),(x+rr*.44,.027,rr*1.14)],.003,a)
    elif kind=='stackedwaferplates':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.032+.003*f
            for i in range(n):vessel(x,0,.020+i*.010,[(0,rr*.87),(.003,rr),(.010,rr*.88)],iv,ÉMAIL)
            for i in range(3):q=tau*i/3;beam((x,.020+n*.010,0),(x+rr*.68*cos(q),.020+n*.010,rr*.68*sin(q)),.0016,a,ÉMAIL)
    elif kind=='scentboxes':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;ww=W*.62/n
            box(x,.071,0,ww,.041,D*.71,iv,ÉTOFFE,.008)
            cord([(x-ww*.40,.093,0),(x,.097,.022),(x+ww*.40,.093,0),(x,.094,-.018)],.002,a)
    elif kind=='smallclothfans':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.040+.004*f
            for i in range(n+2):
                q=-.96+1.92*i/(n+1)
                beam((x,.024,-D*.22),(x+rr*sin(q),.024,-D*.22+rr*cos(q)),.003,d,BOIS)
                ball(x+rr*.82*sin(q),.027,-D*.22+rr*.82*cos(q),.006,.003,.008,iv,ÉTOFFE)
            ball(x,.027,-D*.22,.009,.005,.009,a,BOIS)
    elif kind=='thimbletrays':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.75/n;rr=.013+.001*f;h=.030+.004*f
            vessel(x,0,.020,[(0,rr*.90),(h*.70,rr),(h,rr*.63),(h+.004,rr*.35)],a,LAITON)
            for i in range(5):q=tau*i/5;ball(x+rr*.88*cos(q),.030,rr*.88*sin(q),.002,.002,.002,d,LAITON)
    elif kind=='glazedcarafes':
        for j in (-1,1):
            x=j*W*.24;rr=.040+.003*f;h=.095+.006*f
            vessel(x,0,0,[(0,rr*.68),(.021,rr),(.055,rr*.88),(.067,rr*.37),(h,rr*.31),(h+.005,rr*.41),(h+.005,rr*.31),(.067,rr*.26)],iv,GRÈS)
            trim(x,.052,0,rr*.88,.005,.002,a,ÉMAIL)
    elif kind=='layeredpaintpalettes':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40
            box(x,.031,0,ww,.022,D*.78,d)
            for i in range(n):q=tau*i/n;ball(x+ww*.27*cos(q),.047,D*.28*sin(q),.008,.005,.007,a if i%2 else iv,ÉMAIL)
            beam((x,.044,-D*.29),(x,.044,D*.30),.0028,w,BOIS)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_mortaises','atelier_table_fentes','atelier_banc_vitrine'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_mortaises':
        for x in (-w*.36,w*.36):
            C.plank(m,x,y+.095,-d*.24,.12,.19,.16,C.WARM,BOIS,.01)
            C.plank(m,x,y+.201,-d*.24,.15,.022,.18,C.DARK,BOIS,.005)
        C.plank(m,0,y+.045,-d*.25,w*.65,.09,.13,C.DARK,BOIS,.008)
        C.stock_row(m,w*.68,y+.001,d*.18,3,C.V,.75)
    elif typ=='atelier_table_fentes':
        C.plank(m,0,y+.025,-d*.18,w*.84,.05,d*.59,C.WARM,BOIS,.010)
        for i in range(5):
            x=(i-2)*w*.15
            C.plank(m,x,y+.056,-d*.18,.024,.012,d*.52,C.DARK,BOIS,.004)
        C.stock_row(m,w*.68,y+.051,-d*.18,3,C.V+1,.70)
        C.stock_row(m,w*.55,y+.001,d*.25,2,C.V+3,.72)
    else:
        for x in (-w*.40,w*.40):C.plank(m,x,y+.27,-d*.30,.055,.54,.065,C.DARK,BOIS,.006)
        C.plank(m,0,y+.25,-d*.36,w*.77,.46,.045,C.WARM,BOIS,.009)
        C.plank(m,0,y+.23,-d*.23,w*.77,.045,.24,C.DARK,BOIS,.006)
        C.stock_row(m,w*.66,y+.253,-d*.23,3,C.V+6,.68)
        C.stock_row(m,w*.65,y+.001,d*.21,3,C.V,.70)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
