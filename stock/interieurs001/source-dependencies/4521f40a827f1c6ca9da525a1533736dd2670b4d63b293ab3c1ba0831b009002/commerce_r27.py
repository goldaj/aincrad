"""Wave27 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r26 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='liddedtureen':
        rr=r*1.35;h=.048+.007*f
        vessel(0,0,0,[(0,rr*.6),(.018,rr*.93),(h,rr),(h+.006,rr*.92)],iv,GRÈS)
        vessel(0,0,h+.006,[(0,rr*.91),(.014,rr*.69),(.024,rr*.28),(.031,rr*.12)],a,GRÈS)
        ball(0,h+.039,0,.012,.008,.012,d,BOIS)
        for j in (-1,1):cord([(j*rr*.88,h*.45,0),(j*rr*1.33,h*.55,0),(j*rr*1.30,h*.23,0),(j*rr*.86,h*.2,0)],.005,w,GRÈS)
    elif kind=='biscuitstacks':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.030+.003*f
            for i in range(n):vessel(x,0,.020+i*.012,[(0,rr*.88),(.004,rr),(.012,rr*.90)],iv,ÉMAIL)
            for i in range(3):q=tau*i/3;ball(x+rr*.45*cos(q),.020+n*.012,rr*.45*sin(q),.006,.002,.006,d,ÉMAIL)
    elif kind=='woodenlettertrays':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.43,W*.43):box(x,.038,0,.018,.036,D*.90,d)
        for j in range(n):
            x=(j-(n-1)/2)*W*.68/n;yy=.031+.007*j
            box(0,yy,x*.40,W*.64,.008,D*.68,iv,ÉTOFFE,.002)
        box(0,.048,-D*.40,W*.76,.038,.016,d)
    elif kind=='porcelainknobs':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.74/n;rr=.014+.002*f
            vessel(x,0,.020,[(0,rr*.55),(.009,rr*.55),(.014,rr*.84)],d,FER)
            ball(x,.034,0,rr,rr*.67,rr,iv,GRÈS)
            ball(x,.034+rr*.63,0,rr*.30,.003,rr*.30,a,ÉMAIL)
    elif kind=='seedpaperpackets':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;ww=W*.65/n;h=.070+.006*f
            box(x,.050+h/2,0,ww,h,.026,iv,ÉTOFFE,.006)
            box(x,.060+h*.63,.014,ww*.72,.020,.003,a,ÉTOFFE,.001)
            for k in range(2+f):ball(x,.063+k*.007,.017,.003,.002,.001,d,ÉTOFFE)
    elif kind=='smallbellsets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.004*f;h=.060+.005*f
            vessel(x,0,.020,[(0,rr),(.009,rr*.8),(h*.78,rr*.39),(h,rr*.27),(h+.006,rr*.23)],a,LAITON)
            cord([(x-.009,.020+h,0),(x-.013,.038+h,0),(x+.013,.038+h,0),(x+.009,.020+h,0)],.003,d,BOIS)
    elif kind=='braidedcoasters':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.033+.004*f
            vessel(x,0,.020,[(0,rr),(.009,rr)],iv,ÉTOFFE)
            for i in range(3+f):
                r2=rr*(.25+.68*i/(2+f));trim(x,.029,0,r2,.003,.002,a,ÉTOFFE)
            for i in range(n):q=tau*i/n;beam((x+rr*.15*cos(q),.030,rr*.15*sin(q)),(x+rr*.92*cos(q),.030,rr*.92*sin(q)),.0016,w,ÉTOFFE)
    elif kind=='oillampcups':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f;h=.035+.005*f
            vessel(x,0,.020,[(0,rr*.64),(.010,rr),(h,rr*.89),(h+.003,rr*.88),(h+.003,rr*.72),(.013,rr*.62)],a,GRÈS)
            cord([(x,.030,rr*.50),(x,.040+h,rr*.68),(x,.040+h,rr*1.10)],.003,iv)
            cord([(x,.020+h,-rr*.85),(x,.020+h,-rr*1.22),(x,.032,-rr*1.18),(x,.032,-rr*.78)],.004,w,GRÈS)
    elif kind=='braidcards':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;ww=W*.64/n
            box(x,.036,0,ww,.032,D*.84,iv,BOIS,.005)
            for i in range(3):
                pts=[(x+ww*.25*sin(tau*k/8+i*tau/3),.054,-D*.30+k*D*.60/16)for k in range(17)]
                cord(pts,.002,a if i==1 else w)
    elif kind=='wovenpouches':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.39;h=.064+.008*f
            ball(x,.020+h*.43,0,ww*.50,h*.43,D*.28,iv,ÉTOFFE)
            trim(x,.020+h*.76,0,ww*.34,.006,.003,a,ÉTOFFE)
            cord([(x-ww*.32,.020+h*.77,0),(x,.025+h*.81,0),(x+ww*.32,.020+h*.77,0),(x+ww*.42,.020+h*.56,.015)],.002,w)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_rebord','atelier_table_traverses','atelier_rangement_paneau'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_rebord':
        for x in (-w*.45,w*.45):C.plank(m,x,y+.05,0,.06,.10,d*.94,C.DARK,BOIS,.01)
        C.plank(m,0,y+.045,-d*.42,w*.93,.09,.07,C.WARM,BOIS,.009)
        C.stock_row(m,w*.67,y+.001,-d*.13,3,C.V,.75)
        C.stock_row(m,w*.56,y+.001,d*.23,2,C.V+3,.69)
    elif typ=='atelier_table_traverses':
        for z in (-d*.22,-d*.02):C.plank(m,0,y+.045,z,w*.82,.09,.055,C.DARK,BOIS,.009)
        for x in (-w*.38,w*.38):C.plank(m,x,y+.025,-d*.12,.07,.05,d*.45,C.WARM,BOIS,.007)
        C.stock_row(m,w*.65,y+.001,d*.21,3,C.V+4,.72)
        C.stock_row(m,w*.64,y+.001,-d*.33,2,C.V+2,.65)
    else:
        for x in (-w*.39,w*.39):C.plank(m,x,y+.25,-d*.33,.045,.50,.05,C.DARK,BOIS,.007)
        C.plank(m,0,y+.24,-d*.35,w*.75,.42,.045,C.WARM,BOIS,.010)
        for i in range(3):
            xx=(i-1)*w*.22
            C.plank(m,xx,y+.28,-d*.29,w*.18,.026,.13,C.DARK,BOIS,.006)
            with m.repere(xx,y+.294,-d*.29):C.stock_row(m,w*.15,.001,0,1,C.V+i,.52)
        C.stock_row(m,w*.70,y+.001,d*.13,3,C.V,.72)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
