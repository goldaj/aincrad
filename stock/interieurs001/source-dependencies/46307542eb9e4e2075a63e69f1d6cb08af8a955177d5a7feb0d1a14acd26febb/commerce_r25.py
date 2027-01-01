"""Wave25 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r24 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='pottagsets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.073+.009*f
            vessel(x,0,.020,[(0,rr*.70),(.015,rr),(h,rr*.84),(h+.006,rr*.84)],iv,GRÈS)
            trim(x,.020+h,0,rr*.86,.005,.003,a,ÉMAIL)
            cord([(x,.020+h+.005,rr*.80),(x,.048,rr*.97)],.0018,w)
            box(x,.043,rr+.001,.026,.018,.004,d,ÉTOFFE,.001)
    elif kind=='threadcaseslid':
        C.crate(m,W*s,D*s,.054*s,w)
        box(0,.061,-D*.23,W*.93,.014,D*.40,d)
        for x in (-W*.29,W*.29):beam((x,.069,-D*.41),(x,.069,-D*.12),.004,w,LAITON)
        for j in range(n):
            x=(j-(n-1)/2)*W*.72/n;box(x,.061,D*.15,W*.60/n,.016,D*.33,iv,ÉTOFFE,.004)
            box(x,.071,D*.15,W*.49/n,.003,.018,a,ÉTOFFE,.001)
    elif kind=='shallowserving':
        rr=r*1.50;h=.027+.006*f
        vessel(0,0,0,[(0,rr*.74),(.006,rr*.88),(h,rr),(h+.004,rr),(h+.004,rr*.92),(.011,rr*.58)],iv,GRÈS)
        trim(0,h+.002,0,rr+.001,.005,.002,a,ÉMAIL)
        for j in range(n):q=tau*j/n;ball(rr*.51*cos(q),.016,rr*.51*sin(q),.007,.004,.008,w,ÉMAIL)
    elif kind=='clothcards':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;ww=W*.67/n;h=.052+.009*f
            box(x,.020+h/2,-D*.10,ww,h,.013,d)
            box(x,.020+h/2,-D*.089,ww*.81,h*.80,.007,iv,ÉTOFFE,.002)
            for i in range(2+f):box(x,.027+i*.009,-D*.084,ww*.75,.003,.002,a,ÉTOFFE,.001)
    elif kind=='spicebowls':
        for j in (-1,1):
            x=j*W*.24;rr=.036+.003*f;h=.038+.007*f
            vessel(x,0,0,[(0,rr*.67),(.010,rr*.82),(h,rr),(h+.005,rr),(h+.005,rr*.89),(.012,rr*.64)],w,GRÈS)
            for i in range(n+2):q=tau*i/(n+2);ball(x+rr*.45*cos(q),.016,rr*.45*sin(q),.007,.005,.006,a if j>0 else iv,ÉMAIL)
            trim(x,h+.002,0,rr+.001,.005,.002,d,ÉMAIL)
    elif kind=='carvedlabelbars':
        box(0,.010,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;ww=W*.66/n
            box(x,.031,0,ww,.021,D*.77,d)
            box(x,.043,0,ww*.78,.003,D*.62,iv,ÉTOFFE,.001)
            for q in range(3+f):box(x,.045,-D*.24+.010*q,ww*.62,.002,.003,a,ÉTOFFE,.001)
    elif kind=='stitchfolds':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.048+.008*f
            box(x,.020+h/2,0,ww,h,D*.82,iv,ÉTOFFE,.009)
            for i in range(3+f):
                z=(i-(2+f)/2)*D*.63/(2+f)
                box(x,.022+h,z,ww*.75,.003,.003,a,ÉTOFFE,.001)
            for xx in (-ww*.33,ww*.33):cord([(x+xx,.023+h,-D*.30),(x+xx,.028+h,0),(x+xx,.023+h,D*.30)],.0018,w)
    elif kind=='decorativewoodclamps':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;h=.06+.01*f
            for z in (-D*.22,D*.22):box(x,.020+h/2,z,.020,h,.018,d)
            box(x,.020+h,0,.024,.016,D*.63,w)
            beam((x,.020,-D*.22),(x,.020,D*.22),.004,d)
            ball(x,.034+h,0,.009,.006,.009,a,LAITON)
    elif kind=='bakingmolds':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.037+.003*f
            trim(x,.036,0,rr,.032,.006,d,FER)
            for q in range(n):ang=tau*q/n;box(x+rr*.67*cos(ang),.023,rr*.67*sin(ang),.011,.006,.008,iv,ÉMAIL,.001)
            box(x,.040,rr+.006,.028,.010,.015,w,BOIS,.003)
    elif kind=='basketlabels':
        C.crate(m,W*s,D*s,.048*s,w)
        for j in range(n+1):
            x=(j%3-1)*W*.26;z=(j//3-.5)*D*.37
            box(x,.052,z,.031,.016,.028,iv,ÉTOFFE,.004)
            box(x,.062,z,.021,.003,.016,a,ÉTOFFE,.001)
        box(0,.034,D*.51,W*.35,.021,.004,d,BOIS,.001)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_porteoutils','atelier_table_casiers','atelier_double_table'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_porteoutils':
        x=-w*.26
        C.plank(m,x,y+.31,-d*.33,w*.43,.48,.06,C.DARK,BOIS,.012)
        for i in range(3):
            xx=x+(i-1)*w*.12;m.poutre((xx,y+.32,-d*.29),(xx,y+.32,-d*.21),.006,C.WARM,BOIS)
        C.plank(m,x,y+.11,-d*.28,w*.42,.055,.14,C.WARM,BOIS,.009)
        with m.repere(w*.20,y+.001,0):C.stock_row(m,w*.43,.001,0,2,C.V+3,.83)
        with m.repere(x,y+.001,d*.20):C.stock_row(m,w*.36,.001,0,2,C.V,.75)
    elif typ=='atelier_table_casiers':
        # A three small-bay parts tray on rear half, front working plane clear.
        for j in (-1,0,1):
            x=j*w*.29
            with m.repere(x,y,-d*.20):
                C.crate(m,w*.27,d*.43,.11,C.WARM)
                C.stock_row(m,w*.23,.058,0,2,C.V+j,.67)
        C.plank(m,0,y+.016,d*.21,w*.69,.031,d*.31,C.DARK,BOIS,.008)
        C.stock_row(m,w*.65,y+.032,d*.21,3,C.V+9,.69)
    else:
        # Side wings with different preparation heights, visibly joined to main table.
        for x,hh in ((-w*.31,.11),(w*.31,.20)):
            C.plank(m,x,y+hh/2,-d*.14,w*.29,hh,d*.65,C.WARM,BOIS,.014)
            with m.repere(x,y+hh,-d*.14):C.stock_row(m,w*.24,.001,0,2,C.V+int(x*10),.73)
        C.plank(m,0,y+.014,d*.20,w*.28,.027,d*.37,C.DARK,BOIS,.006)
        C.stock_row(m,w*.24,y+.029,d*.20,2,C.V,.69)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
