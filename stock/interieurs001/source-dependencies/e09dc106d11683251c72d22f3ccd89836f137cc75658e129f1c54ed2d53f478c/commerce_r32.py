"""Wave32 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r31 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='paircandlesholders':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f;h=.073+.008*f
            vessel(x,0,.020,[(0,rr*.83),(.009,rr),(.014,rr*.45),(.031,rr*.30),(.040,rr*.70),(.044,rr*.70)],d,LAITON)
            vessel(x,0,.064,[(0,rr*.35),(h,rr*.29),(h+.006,rr*.20)],iv,ÉMAIL)
            beam((x,.064+h+.006,0),(x,.064+h+.019,0),.0016,d,ÉTOFFE)
    elif kind=='bookribbonpackets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.044+.008*f
            box(x,.020+h*.50,0,ww,h,D*.80,iv,ÉTOFFE,.006)
            box(x,.020+h+.006,0,ww*.96,.012,D*.86,d)
            for z in (-D*.22,D*.22):cord([(x-ww*.45,.020+h+.012,z),(x,.024+h+.012,z),(x+ww*.45,.020+h+.012,z)],.0025,a)
    elif kind=='wovenbowldivided':
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f
            vessel(x,0,0,[(0,rr*.70),(.017,rr*.88),(.035,rr),( .039,rr)],w,ÉTOFFE)
            box(x,.019,0,.006,.035,rr*1.67,d)
            for i in range(n):
                q=tau*i/n;ball(x+rr*.46*cos(q),.025,rr*.46*sin(q),.007,.010,.008,iv if i%2 else a,ÉTOFFE)
            trim(x,.039,0,rr,.005,.003,d,ÉTOFFE)
    elif kind=='broochcards':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;ww=W*.63/n;h=.052+.008*f
            box(x,.020+h*.50,-D*.12,ww,h,.014,iv,BOIS,.004)
            rr=ww*.30
            cord([(x+rr*cos(tau*k/16),.020+h*.66+rr*sin(tau*k/16),-D*.105)for k in range(17)],.0025,a,LAITON)
            ball(x,.020+h*.66,-D*.099,.004,.004,.003,d,ÉMAIL)
    elif kind=='squarecanapes':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.028+.004*f
            box(x,.020+h*.50,0,ww,h,D*.65,w,ÉMAIL,.006)
            box(x,.020+h+.006,0,ww*.82,.012,D*.54,iv,ÉMAIL,.003)
            for i in range(n):
                xx=x+(i-(n-1)/2)*ww*.75/n
                ball(xx,.020+h+.015,0,.006,.005,.007,a,ÉMAIL)
    elif kind=='littlebrushsets':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.75/n
            beam((x,.025,-D*.36),(x,.025,D*.12),.004,w)
            ball(x,.026,D*.25,.010,.008,.024,d,ÉTOFFE)
            trim(x,.025,D*.14,.005,.005,.002,a,LAITON)
    elif kind=='potterytestcones':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;rr=.014+.0015*f;h=.044+.006*f
            vessel(x,0,.051,[(0,rr*.84),(.013,rr),(h,rr*.24),(h+.004,rr*.16)],iv,GRÈS)
            trim(x,.051+h*.32,0,rr*.76,.003,.002,a,ÉMAIL)
    elif kind=='littlewoodtripods':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.030+.003*f;h=.057+.006*f
            for i in range(3):q=tau*i/3;beam((x+rr*cos(q),.020,rr*sin(q)),(x+rr*.22*cos(q),.020+h,rr*.22*sin(q)),.004,d)
            vessel(x,0,.020+h,[(0,rr*.70),(.011,rr*.89),(.014,rr*.89)],iv,GRÈS)
    elif kind=='tiedlabelrolls':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;rr=.010+.0015*f
            beam((x,.051+rr,-D*.35),(x,.051+rr,D*.35),rr,iv,ÉTOFFE)
            for z in (-D*.15,D*.15):cord([(x+rr*cos(tau*i/12),.051+rr+rr*sin(tau*i/12),z)for i in range(13)],.0018,a)
            box(x,.051+2*rr+.002,0,.022,.004,.026,d,ÉTOFFE,.001)
    elif kind=='tinywoodencaddies':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.43
            with m.repere(x*s,.020*s,0):C.crate(m,ww*s,D*s,.046*s,w)
            for z in (-D*.33,D*.33):box(x,.086,z,.020,.064,.017,d)
            beam((x,.120,-D*.33),(x,.120,D*.33),.007,w)
            box(x,.071,D*.11,ww*.59,.009,D*.30,iv,ÉTOFFE,.002)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_boites','atelier_table_lames','atelier_banc_compagnon'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_boites':
        for x in (-w*.27,w*.27):
            with m.repere(x,y,-d*.20):
                C.crate(m,w*.44,d*.48,.10,C.WARM)
                C.stock_row(m,w*.36,.052,0,2,C.V+int(x*10),.73)
        C.stock_row(m,w*.65,y+.001,d*.23,3,C.V,.75)
    elif typ=='atelier_table_lames':
        C.plank(m,0,y+.024,-d*.16,w*.82,.048,d*.58,C.WARM,BOIS,.009)
        for i in range(5):
            z=-d*.35+i*d*.09
            C.plank(m,0,y+.054,z,w*.77,.012,.015,C.DARK,BOIS,.004)
        C.stock_row(m,w*.66,y+.049,-d*.18,3,C.V+2,.65)
        C.stock_row(m,w*.57,y+.001,d*.24,2,C.V,.72)
    else:
        x=-w*.27
        C.plank(m,x,y+.155,-d*.29,w*.42,.31,.06,C.DARK,BOIS,.009)
        C.plank(m,x,y+.203,-d*.16,w*.42,.045,.22,C.WARM,BOIS,.006)
        with m.repere(x,y+.227,-d*.16):C.stock_row(m,w*.33,.001,0,2,C.V+7,.67)
        with m.repere(w*.24,y+.001,0):C.stock_row(m,w*.39,.001,0,2,C.V,.72)
        C.stock_row(m,w*.52,y+.001,d*.24,2,C.V+2,.72)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
