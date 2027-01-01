"""Wave28.1 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r27 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='footedgoblets':
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.073+.008*f
            vessel(x,0,0,[(0,rr*.75),(.006,rr*.80),(.013,rr*.32),(.03,rr*.23),(.038,rr*.58),(h,rr),(h+.004,rr),(h+.004,rr*.86),(.044,rr*.42)],iv,GRÈS)
            trim(x,h+.002,0,rr+.001,.005,.002,a,ÉMAIL)
    elif kind=='blottingpads':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40
            box(x,.034,0,ww,.028,D*.83,iv,ÉTOFFE,.007)
            box(x,.052,0,ww*.85,.012,D*.71,d)
            beam((x,.058,-D*.18),(x,.058,D*.18),.011,w,BOIS)
            ball(x,.066,0,.013,.008,.013,a,BOIS)
    elif kind=='driedclothflowers':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;hh=.032+.009*f
            beam((x,.022,0),(x,.022+hh,0),.0025,d,BOIS)
            for i in range(5):q=tau*i/5;ball(x+.009*cos(q),.024+hh,.009*sin(q),.009,.004,.009,iv,ÉTOFFE)
            ball(x,.028+hh,0,.006,.003,.006,a,ÉTOFFE)
    elif kind=='ringednapkinholders':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.030+.004*f
            cord([(x+rr*cos(tau*i/20),.020+rr+rr*sin(tau*i/20),0)for i in range(21)],.006,d,BOIS)
            for z in (-.023,.023):
                cord([(x+rr*.90*cos(tau*i/18),.020+rr+rr*.90*sin(tau*i/18),z)for i in range(19)],.003,w,BOIS)
            beam((x,.020+rr,-D*.40),(x,.020+rr,D*.40),rr*.70,iv,ÉTOFFE)
    elif kind=='stackedlabelboxes':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40
            for i in range(2+f):
                y=.020+i*.024
                box(x,y+.010,0,ww,.020,D*.80,w,BOIS,.004)
                box(x,y+.022,0,ww*1.03,.004,D*.84,d)
                box(x,y+.010,D*.40+.003,ww*.70,.012,.005,iv,ÉTOFFE,.002)
    elif kind=='embroideredhoops':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.003*f
            vessel(x,0,.020,[(0,rr*.92),(.004,rr*.92)],iv,ÉTOFFE)
            trim(x,.029,0,rr,.018,.005,w,BOIS)
            for i in range(n):
                q=tau*i/n;cord([(x,.026,0),(x+rr*.40*cos(q),.030,rr*.40*sin(q)),(x+rr*.68*cos(q),.026,rr*.68*sin(q))],.002,a)
    elif kind=='decorativecupstands':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.030+.004*f;h=.030+.006*f
            vessel(x,0,.020,[(0,rr*.83),(.011,rr*.84),(h,rr*.64),(h+.006,rr)],d,BOIS)
            vessel(x,0,.020+h+.006,[(0,rr*.69),(.013,rr*.83),(.033,rr*.94),(.038,rr*.93),(.038,rr*.79),(.012,rr*.54)],iv,GRÈS)
    elif kind=='triangularpastries':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.003*f
            for i in range(3):
                q=tau*i/3;qq=tau*(i+1)/3;beam((x+rr*cos(q),.030,rr*sin(q)),(x+rr*cos(qq),.030,rr*sin(qq)),.012,w,ÉMAIL)
            ball(x,.034,0,rr*.45,.014,rr*.45,iv,ÉMAIL)
            for i in range(n):q=tau*i/n;ball(x+rr*.38*cos(q),.049,rr*.38*sin(q),.004,.003,.004,a,ÉMAIL)
    elif kind=='ribbonspoolcases':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;rr=.014+.002*f
            vessel(x,0,.051,[(0,rr*.83),(.005,rr),(.010,rr*.48),(.037,rr*.48),(.042,rr),(.047,rr*.83)],d,BOIS)
            for i in range(3+f):trim(x,.062+i*.004,0,rr*.75,.003,.002,a,ÉTOFFE)
    elif kind=='paintedstonebeads':
        C.crate(m,W*s,D*s,.048*s,w)
        for j in range(n+2):
            x=(j%3-1)*W*.24;z=(j//3-.5)*D*.41;rr=.011+.002*f
            ball(x,.051+rr,z,rr,rr,rr,iv,GRÈS)
            trim(x,.051+rr,z,rr*.98,.004,.002,a,ÉMAIL)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_compartiment','atelier_plateau_haut','atelier_rack_outil_bas'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_compartiment':
        for x in (-w*.29,w*.29):
            with m.repere(x,y,-d*.13):
                C.crate(m,w*.48,d*.67,.12,C.WARM)
                C.stock_row(m,w*.40,.064,0,2,C.V+int(x*10),.69)
        C.stock_row(m,w*.56,y+.001,d*.25,2,C.V+2,.75)
    elif typ=='atelier_plateau_haut':
        for x in (-w*.35,w*.35):C.plank(m,x,y+.10,-d*.28,.08,.20,.12,C.DARK,BOIS,.006)
        C.plank(m,0,y+.23,-d*.28,w*.82,.06,.22,C.WARM,BOIS,.009)
        C.stock_row(m,w*.65,y+.261,-d*.28,3,C.V+1,.65)
        C.stock_row(m,w*.62,y+.001,d*.19,3,C.V+4,.72)
    else:
        C.plank(m,0,y+.10,-d*.31,w*.84,.20,.07,C.DARK,BOIS,.006)
        for i in range(4):
            x=(i-1.5)*w*.19
            m.poutre((x,y+.17,-d*.28),(x,y+.17,-d*.14),.008,C.WARM,BOIS)
            m.poutre((x,y+.17,-d*.14),(x,y+.20,-d*.14),.008,C.WARM,BOIS)
        C.stock_row(m,w*.68,y+.001,d*.15,3,C.V,.75)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
