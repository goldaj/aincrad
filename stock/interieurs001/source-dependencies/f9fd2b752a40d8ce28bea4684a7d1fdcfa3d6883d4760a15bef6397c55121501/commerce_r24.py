"""Wave24 original stock and differentiated workshop apparatus silhouettes."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r23 as Old, commerce_r17 as Trim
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
    if kind=='wovenrondels':
        rr=r*1.35;h=.041+.008*f
        vessel(0,0,0,[(0,rr*.75),(.009,rr*.83),(h,rr),(h+.004,rr),(h+.004,rr*.89),(.013,rr*.70)],w,BOIS)
        for j in range(3):trim(0,.015+j*(h-.012)/3,0,rr*(.86+.06*j),.006,.0025,d)
        trim(0,h+.004,0,rr,.006,.003,a)
    elif kind=='booktabs':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            y=.025+j*.012;box(0,y,-.002*j,W*.81,.011,D*.74,iv,ÉTOFFE,.002)
            x=(-.18+.36*(j%3)/2)*W;box(x,y+.005,D*.39,.018,.004,.021,a if j%2 else d,ÉTOFFE,.001)
        box(0,.025+n*.012,0,W*.87,.010,D*.78,w,BOIS,.003)
    elif kind=='candleplates':
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f
            vessel(x,0,0,[(0,rr*.75),(.008,rr),(.012,rr*.95)],d,GRÈS)
            vessel(x,0,.011,[(0,rr*.39),(.036+.011*f,rr*.36)],iv,ÉTOFFE)
            beam((x,.047+.011*f,0),(x,.055+.011*f,.002),.0014,w)
            trim(x,.011,0,rr*.98,.004,.002,a,ÉMAIL)
    elif kind=='woodlids':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.036+.003*f
            vessel(x,0,.020,[(0,rr*.85),(.006,rr),(.019,rr),(.024,rr*.84)],d,BOIS)
            ball(x,.050,0,.012,.008,.012,w,BOIS)
            trim(x,.043,0,rr*.80,.004,.003,a,ÉMAIL)
    elif kind=='embroiderystacks':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.040+.007*f
            box(x,.020+h/2,0,ww,h,D*.82,iv,ÉTOFFE,.008)
            for i in range(3+f):
                z=(i-(2+f)/2)*D*.63/(2+f)
                cord([(x-ww*.35,.022+h,z),(x,.028+h,z+.004),(x+ww*.35,.022+h,z)],.0018,a)
            box(x,.021+h,D*.24,ww*.75,.003,.012,w,ÉTOFFE,.001)
    elif kind=='smalldippingcups':
        for j in (-1,1):
            x=j*W*.24;rr=.035+.003*f;h=.037+.008*f
            vessel(x,0,0,[(0,rr*.66),(.010,rr*.84),(h,rr),(h+.006,rr),(h+.006,rr*.89),(.011,rr*.65)],iv,GRÈS)
            for i in range(n):q=tau*i/n;ball(x+rr*.46*cos(q),.016,rr*.46*sin(q),.005,.004,.006,w,ÉMAIL)
            trim(x,h+.002,0,rr+.001,.005,.002,a,ÉMAIL)
    elif kind=='threadpegs':
        box(0,.010,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;rr=.015+.001*f;h=.060+.007*f
            vessel(x,0,.020,[(0,rr),(.009,rr),(.018,rr*.67),(h,rr*.55),(h+.006,rr*.75)],d,BOIS)
            for i in range(3+f):trim(x,.039+i*.008,0,rr*.70,.006,.002,a if j%2 else iv)
    elif kind=='decorativecupsleeves':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.033+.004*f;h=.052+.008*f
            vessel(x,0,.020,[(0,rr*.65),(.010,rr*.85),(h,rr),(h+.006,rr),(h+.006,rr*.88),(.013,rr*.62)],iv,GRÈS)
            for i in range(2+f):trim(x,.033+i*.008,0,rr*.93,.005,.002,w)
            trim(x,.020+h-.007,0,rr,.006,.003,a,ÉMAIL)
    elif kind=='wovenbindings':
        C.crate(m,W*s,D*s,.045*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.78/n;ww=W*.66/n;box(x,.050,0,ww,.016,D*.75,iv,ÉTOFFE,.003)
            for i in range(3+f):box(x,.060,-D*.27+i*.012,ww*.76,.003,.005,a,ÉTOFFE,.001)
    elif kind=='grainscoops':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.031+.003*f
            vessel(x,.025,.020,[(0,rr*.57),(.008,rr*.73),(.023,rr),(.026,rr),(.026,rr*.87),(.011,rr*.61)],w,BOIS)
            beam((x,.039,-.002),(x,.042,-D*.44),.005,d)
            for q in range(n):angle=tau*q/n;ball(x+rr*.43*cos(angle),.037,.025+rr*.43*sin(angle),.006,.005,.007,iv if q%2 else w,ÉMAIL)
            box(x,.048,-D*.29,.011,.003,.014,a,ÉTOFFE,.001)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_tiroirs','atelier_cadre_travail','atelier_tri_double'):return original(m,w,d,h,typ)
    y=.82
    # Common real four-legged support, varying silhouette of work surface and function.
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_tiroirs':
        # Tool drawers on one side, preparatory tray and two inactive stock samples.
        x=-w*.31
        C.plank(m,x,y-.26,-d*.06,w*.30,.32,d*.67,C.DARK,BOIS,.017)
        for i in range(2):
            yy=y-.36+.145*i;C.plank(m,x,yy,d*.30,w*.27,.12,.038,C.WARM,BOIS,.009)
            m.boule((x,yy,d*.329),(.027,.018,.018),C.ACC,LAITON,10,5)
        C.plank(m,w*.14,y+.018,0,w*.45,.036,d*.70,C.DARK,BOIS,.012)
        with m.repere(w*.14,y+.037,0):C.stock_row(m,w*.38,.001,0,2,C.V+2,.85)
        with m.repere(-w*.28,y+.001,-d*.16):C.stock_row(m,w*.26,.001,0,1,C.V+4,.81)
    elif typ=='atelier_cadre_travail':
        # Independent side frame and fabric sample; front workbench remains accessible.
        for x in (-w*.40,w*.40):C.plank(m,x,y+.31,-d*.30,.075,.62,.075,C.DARK,BOIS,.012)
        C.plank(m,0,y+.61,-d*.30,w*.88,.06,.065,C.WARM,BOIS,.012)
        C.plank(m,0,y+.32,-d*.29,w*.62,.44,.012,C.IVORY,ÉTOFFE,.002)
        for j in range(4):C.plank(m,0,y+.16+j*.07,-d*.279,w*.58,.011,.004,C.ACC,ÉTOFFE,.001)
        C.stock_row(m,w*.76,y+.001,d*.14,3,C.V,.75)
    else:
        # Distinct half-raised preparation surface beside open sorting tray.
        x=-w*.23
        C.plank(m,x,y+.095,-d*.08,w*.43,.19,d*.66,C.WARM,BOIS,.016)
        with m.repere(x,y+.191,-d*.08):C.stock_row(m,w*.36,.001,0,2,C.V,.77)
        with m.repere(w*.24,y,0):C.crate(m,w*.43,d*.75,.10,C.DARK);C.stock_row(m,w*.35,.058,.01,2,C.V+5,.75)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Old.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
