"""Wave29 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r28_1 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='coveredinkpots':
        for j in (-1,1):
            x=j*W*.24;rr=.036+.004*f;h=.048+.005*f
            vessel(x,0,0,[(0,rr*.75),(.016,rr),(h,rr*.78),(h+.006,rr*.77)],a,GRÈS)
            vessel(x,0,h+.006,[(0,rr*.80),(.009,rr*.76),(.017,rr*.43),(.022,rr*.13)],iv,GRÈS)
            ball(x,h+.033,0,.009,.006,.009,w,BOIS)
    elif kind=='domedbreadbaskets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.037+.003*f
            vessel(x,0,.020,[(0,rr*.65),(.010,rr*.83),(.021,rr)],d,ÉTOFFE)
            ball(x,.045,0,rr*.86,.025+.003*f,rr*.80,iv,ÉMAIL)
            for i in range(2+f):cord([(x-.020,.060+.003*f,-.012+.009*i),(x,.069+.003*f,-.012+.009*i),(x+.019,.060+.003*f,-.012+.009*i)],.0015,w,ÉMAIL)
    elif kind=='sewingnotions':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n
            ball(x,.066,0,.014,.015,.013,iv,ÉTOFFE)
            for i in (-1,1):beam((x+i*.004,.075,-.01),(x+i*.006,.096,.008),.0014,d,FER)
        box(0,.061,-D*.36,W*.80,.022,.010,d)
    elif kind=='miniaturepitchertrays':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;rr=.014+.0015*f;h=.046+.006*f
            vessel(x,0,.020,[(0,rr*.73),(.010,rr),(h*.72,rr*.73),(h,rr*.49),(h+.004,rr*.55)],iv,GRÈS)
            cord([(x-rr*.61,.020+h*.74,0),(x-rr*1.14,.020+h*.55,0),(x-rr*.81,.020+h*.19,0)],.003,w,GRÈS)
    elif kind=='simplepaneltiles':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.060+.009*f
            box(x,.020+h/2,-D*.10,ww,h,.014,iv,GRÈS,.004)
            for i in range(n):q=tau*i/n;ball(x+ww*.29*cos(q),.020+h*.53+h*.31*sin(q),-D*.086,.006,.006,.003,a,ÉMAIL)
            box(x,.020+h*.48,-D*.083,ww*.30,.017,.004,d,ÉMAIL)
    elif kind=='wovenstocktrays':
        for j in (-1,1):
            x=j*W*.24;rr=.039+.003*f
            vessel(x,0,0,[(0,rr*.78),(.025,rr),(.030,rr)],w,ÉTOFFE)
            for y in (.006,.014,.022):trim(x,y,0,rr*(.81+y*6),.003,.003,d,ÉTOFFE)
            for i in range(n):q=tau*i/n;ball(x+rr*.45*cos(q),.018,rr*.45*sin(q),.008,.005,.009,iv,ÉTOFFE)
    elif kind=='carvedwoodtokens':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n+1):
            x=(j%3-1)*W*.25;z=(j//3-.5)*D*.41;rr=.014+.002*f
            vessel(x,z,.051,[(0,rr*.85),(.004,rr),(.009,rr*.85)],d,BOIS)
            for i in range(3):q=tau*i/3;ball(x+rr*.43*cos(q),.061,z+rr*.43*sin(q),.003,.0015,.003,a,BOIS)
    elif kind=='bottlestopperstands':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;rr=.009+.0015*f
            vessel(x,0,.020,[(0,rr*.76),(.021,rr*.82),(.025,rr*1.34),(.030,rr*1.17)],a,BOIS)
            ball(x,.052,0,rr*1.12,.007,rr*1.12,d,BOIS)
    elif kind=='layeredlinenpacks':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40
            for i in range(n):
                y=.020+i*.012;box(x,y+.006,0,ww*(1-.025*i),.012,D*.82,iv if i%2 else w,ÉTOFFE,.004)
            for z in (-D*.22,D*.22):cord([(x-ww*.46,.020+n*.012,z),(x,.023+n*.012,z),(x+ww*.46,.020+n*.012,z)],.002,a)
    elif kind=='ceramicspindles':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.77/n;rr=.010+.001*f
            vessel(x,0,.020,[(0,rr*.74),(.012,rr*.96),(.02,rr*.46),(.038,rr*.43),(.046,rr*.82),(.055,rr*.48)],iv,GRÈS)
            trim(x,.036,0,rr*.46,.004,.002,a,ÉMAIL)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_avec_tiroirs','atelier_table_plaque','atelier_etable_surelevee'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_avec_tiroirs':
        for x in (-w*.27,w*.27):
            C.plank(m,x,y-.20,0,w*.40,.20,d*.82,C.DARK,BOIS,.014)
            C.plank(m,x,y-.20,d*.42,w*.37,.16,.025,C.WARM,BOIS,.006)
            m.poutre((x-.06,y-.20,d*.44),(x+.06,y-.20,d*.44),.008,C.WARM,LAITON)
        C.stock_row(m,w*.64,y+.001,-d*.20,3,C.V,.75)
        C.stock_row(m,w*.57,y+.001,d*.22,2,C.V+3,.68)
    elif typ=='atelier_table_plaque':
        C.plank(m,-w*.22,y+.025,0,w*.49,.05,d*.75,C.DARK,BOIS,.009)
        with m.repere(-w*.22,y+.051,0):C.stock_row(m,w*.42,.001,0,2,C.V,.72)
        with m.repere(w*.24,y+.001,0):C.stock_row(m,w*.38,.001,0,2,C.V+5,.76)
        C.plank(m,0,y+.016,-d*.40,w*.78,.031,.061,C.WARM,BOIS,.006)
    else:
        for x in (-w*.37,w*.37):
            C.plank(m,x,y+.095,-d*.25,.09,.19,.16,C.DARK,BOIS,.01)
        C.plank(m,0,y+.218,-d*.25,w*.86,.056,.28,C.WARM,BOIS,.012)
        C.plank(m,0,y+.28,-d*.39,w*.86,.068,.07,C.DARK,BOIS,.007)
        C.stock_row(m,w*.66,y+.247,-d*.25,3,C.V+7,.71)
        C.stock_row(m,w*.62,y+.001,d*.22,2,C.V,.73)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
