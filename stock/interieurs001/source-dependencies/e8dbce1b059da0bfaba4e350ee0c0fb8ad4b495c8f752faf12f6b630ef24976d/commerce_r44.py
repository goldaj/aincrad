"""Wave44 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r43 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='glazedspigotpots':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.032+.003*f;hh=.066+.008*f
            vessel(x,0,.020,[(0,rr*.75),(.013,rr),(hh*.65,rr*.94),(hh*.84,rr*.57),(hh,rr*.55),(hh+.004,rr*.56),(hh+.004,rr*.44),(.013,rr*.61)],iv if jj<0 else a,GRÈS)
            cord([(x,.020+hh*.53,rr*.92),(x,.020+hh*.61,rr*1.22),(x,.020+hh*.85,rr*1.31)],.006,w,GRÈS)
            trim(x,.020+hh*.40,0,rr*.98,.004,.002,d,ÉMAIL)
    elif kind=='twistbreadtrays':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.032+.003*f
            for ph in (0,pi):
                cord([(x+rr*.42*sin(ph+tau*(2+f*.4)*k/40),.032+.007*cos(ph+tau*(2+f*.4)*k/40),-D*.36+2*D*.36*k/40)for k in range(41)],.010,iv if ph else a,ÉMAIL)
    elif kind=='wovenpincards':
        box(0,.01,0,W,.020,D,d)
        for i in range(n):
            x=(i-(n-1)/2)*W*.73/n;ww=W*.58/n
            box(x,.026,0,ww,.014,D*.77,w,BOIS,.003)
            for k in range(2+f):
                z=(k-(1+f)/2)*D*.58/(2+f);cord([(x-ww*.38,.034,z-.007),(x,.035,z+.006),(x+ww*.38,.034,z-.007)],.0025,a)
    elif kind=='brasscupscases':
        C.crate(m,W*s,D*s,.038*s,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.029+.003*f;hh=.046+.006*f
            vessel(x,0,.038,[(0,rr*.73),(.010,rr*.83),(hh,rr),(hh+.005,rr),(hh+.005,rr*.87),(.011,rr*.55)],w,LAITON)
            trim(x,.040+hh,0,rr*.98,.003,.002,d,LAITON)
    elif kind=='carvedwritingblocks':
        box(0,.01,0,W,.020,D,w)
        x=-W*.25;rr=.027+.003*f
        vessel(x,0,.020,[(0,rr*.8),(.008,rr),(.034+.004*f,rr*.94),(.038+.004*f,rr*.92),(.038+.004*f,rr*.77),(.009,rr*.53)],d,GRÈS)
        x=W*.22;box(x,.031,0,W*.35,.022,D*.74,iv,BOIS,.003)
        for k in range(n):
            xx=x+(k-(n-1)/2)*W*.24/n;beam((xx,.046,-D*.31),(xx+.004,.046,D*.29),.0025,w,BOIS)
    elif kind=='ceramicflowerpots':
        for jj in (-1,1):
            x=jj*W*.24;rr=.034+.003*f
            vessel(x,0,0,[(0,rr*.75),(.011,rr*.85),(.044+.005*f,rr),(.048+.005*f,rr),(.048+.005*f,rr*.86),(.011,rr*.55)],a if jj<0 else iv,GRÈS)
            vessel(x,0,.033,[(0,rr*.61),(.008,rr*.83)],d,BOIS)
            for i in range(n):
                q=tau*i/n;xx=x+rr*.52*cos(q);z=rr*.52*sin(q);hh=.085+.009*(i%3)
                beam((x,.041,0),(xx,hh,z),.0028,w,BOIS)
                for k in range(4):t=tau*k/4;ball(xx+.008*cos(t),hh,z+.008*sin(t),.007,.004,.007,iv if jj<0 else a,ÉTOFFE)
    elif kind=='travelclothwrapsets':
        box(0,.01,0,W,.020,D,d)
        for jj in (-1,1):
            x=jj*W*.24;rr=.026+.004*f
            beam((x,.020+rr,-D*.34),(x,.020+rr,D*.34),rr,iv,ÉTOFFE)
            for z in (-D*.22,D*.22):cord([(x+rr*cos(tau*k/24),.020+rr+rr*sin(tau*k/24),z)for k in range(25)],.0035,a)
            box(x,.026+2*rr,0,.018,.012,.028,w,BOIS,.003)
    elif kind=='honeyjarsets':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.032+.003*f;hh=.047+.006*f
            vessel(x,0,.020,[(0,rr*.78),(.010,rr*.91),(.026,rr),(hh,rr*.75)],a,GRÈS)
            vessel(x,0,.020+hh,[(0,rr*.77),(.008,rr*.70),(.013,rr*.17)],iv,BOIS)
            ball(x,.036+hh,0,.008,.006,.008,d,BOIS)
            trim(x,.020+hh*.52,0,rr,.004,.002,w,ÉMAIL)
    elif kind=='smallwoodenhandledtrays':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.38,W*.38):cord([(x,.024,-D*.28),(x,.041,-D*.20),(x,.041,D*.20),(x,.024,D*.28)],.004,d,BOIS)
        for i in range(n):
            x=(i-(n-1)/2)*W*.56/n;rr=.024+.002*f
            vessel(x,0,.020,[(0,rr*.68),(.008,rr*.85),(.027,rr),(.031,rr),(.031,rr*.86),(.008,rr*.58)],iv if i%2 else a,GRÈS)
    elif kind=='foldednotesandseals':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40
            box(x,.028,0,ww,.016,D*.72,iv,ÉTOFFE,.003)
            for k in range(2+f):box(x,.037+k*.004,0,ww*(.91-k*.02),.004,D*(.61-k*.02),iv,ÉTOFFE,.001)
            ball(x,.038+(2+f)*.004,D*.13,.012,.004,.012,a,ÉMAIL)
    else:return Old.stock(m,k,s)

def rich_legs(m,w,d,h,kind):
    if kind%3!=2:return C.legs(m,w,d,h,kind)
    # Explicit foot pads rather than bevel/canted beam penetrating floor.
    for x in (-w*.37,w*.37):
        for z in (-d*.36,d*.36):
            C.plank(m,x,.029,z,.19,.060,.18,C.DARK,BOIS,.010)
            m.poutre((x,.052,z),(x*.95,h,z*.95),.075,C.WARM,BOIS)
    if h>.40:C.plank(m,0,h*.36,0,w*.75,.11,.12,C.DARK,BOIS,.018)

def readable_row(m,w,y,z,count,seed,scale):
    # Keep physical row spacing and shelf depth bounded. Deliberately large products, no uniform repeated tiny clutter.
    C.stock_row(m,w,y+.001,z,count,seed,scale)

def sign_panel(m,w,h,d,kind):
    # Attach a hand-carved shop sign into the actual back panel/rail (furniture-local).
    x=0.;z=-d*.43
    C.plank(m,x,h,z,w*.55,.24,.055,C.DARK,BOIS,.012)
    C.plank(m,x,h,z+.030,w*.48,.18,.009,C.WARM,BOIS,.005)
    for sx in (-w*.20,w*.20):m.boule((sx,h,z+.038),(.008,.008,.005),C.SEC,LAITON,10,5)
    # Abstract design by family, no lettering or borrowed symbols.
    if C.V%3==0:
        for i in range(3):C.plank(m,(i-1)*w*.12,h,z+.038,w*.075,.055,.009,C.ACC,ÉTOFFE,.006)
    elif C.V%3==1:
        m.courbe([(-w*.16,h,z+.038),(-w*.09,h+.045,z+.038),(0,h-.030,z+.038),(w*.09,h+.045,z+.038),(w*.16,h,z+.038)],.009,C.ACC,BOIS,6)
    else:
        for sx in (-w*.12,w*.12):m.boule((sx,h,z+.044),(.045,.039,.008),C.ACC,ÉMAIL,12,6)

def rich_shelf(m,w,d,h,kind):
    rich_legs(m,w,d,.18,C.V%3)
    for x in (-w*.43,w*.43):
        C.plank(m,x,h*.52,-d*.35,.075,h-.12,.06,C.DARK,BOIS,.008)
        C.plank(m,x,h*.52,d*.36,.052,h-.13,.055,C.WOOD,BOIS,.006)
    for j,y in enumerate((.27,.82,1.35)):
        C.plank(m,0,y-.045,0,w,.09,d,C.WOOD,BOIS,.014)
        C.plank(m,0,y-.037,d*.50+.003,w*.96,.035,.012,C.DARK,BOIS,.004)
        readable_row(m,w*.80,y,0,3 if w>=1.9 else 2,C.V+7*j,1.30 if w>=1.9 else 1.50)
        # Rear vertical paneled stock bays, slight bevel and wood strips.
        if j<2:
            C.plank(m,0,y+.17,-d*.35,w*.87,.32,.045,C.WARM,BOIS,.008)
            for x in (-w*.24,0,w*.24):C.plank(m,x,y+.17,-d*.323,.028,.29,.012,C.DARK,BOIS,.003)
        else:
            C.plank(m,0,y+.12,-d*.35,w*.87,.07,.07,C.WARM,BOIS,.006)
    C.plank(m,0,h-.06,-d*.33,w*.94,.11,.08,C.DARK,BOIS,.010)
    sign_panel(m,w,h-.14,d,kind)
    # Segmented front lip and labels remain directly joined to shelves.
    for x in (-w*.29,w*.29):
        C.plank(m,x,.783,d*.50+.010,.20,.030,.018,C.DARK,BOIS,.003)
        C.plank(m,x,.783,d*.50+.021,.15,.020,.004,C.IVORY,ÉTOFFE,.001)

def rich_display(m,w,d,h,kind):
    if kind in ('casiers','tiroirs','rayonnage','cabinet'):return rich_shelf(m,w,d,min(1.95,max(1.82,h)),kind)
    if kind not in ('rich_highbay','rich_widebench','rich_stepside','rich_lattice','rich_counterarc','rich_splitfront'):
        return Old.rich_display(m,w,d,h,kind) if kind.startswith('rich_') else Display.new_display(Finish.display,m,w,d,h,kind)
    variant={'rich_highbay':0,'rich_widebench':1,'rich_stepside':2,'rich_lattice':3,'rich_counterarc':4,'rich_splitfront':5}[kind]
    base=.91;rich_legs(m,w,d,base-.12,variant%3)
    C.plank(m,0,base-.06,0,w,.12,d,C.WOOD,BOIS,.026)
    if variant in (0,3):
        for x in (-w*.43,w*.43):C.plank(m,x,.49,d*.28,.070,.57,.10,C.DARK,BOIS,.008)
        C.plank(m,0,.48,-d*.20,w*.87,.09,d*.47,C.WARM,BOIS,.012)
        readable_row(m,w*.75,.525,-d*.20,2,C.V+8,1.25)
    else:
        for x in (-w*.24,w*.24):
            C.plank(m,x,.49,d*.28,w*.42,.51,.10,C.DARK,BOIS,.012)
            C.plank(m,x,.49,d*.339,w*.37,.45,.018,C.WARM,BOIS,.008)
            m.poutre((x-.052,.55,d*.352),(x+.052,.55,d*.352),.008,C.SEC,LAITON)
    readable_row(m,w*.80,base,d*.19,2,C.V,1.75)
    if variant in (0,1,4):
        C.plank(m,0,base+.09,-d*.22,w*.87,.18,d*.42,C.WARM,BOIS,.014)
        readable_row(m,w*.74,base+.18,-d*.22,2,C.V+6,1.58)
    else:
        for j,x in enumerate((-w*.24,w*.24)):
            hh=.15+.11*((variant+j)%2)
            C.plank(m,x,base+hh*.50,-d*.21,w*.39,hh,d*.43,C.DARK,BOIS,.012)
            with m.repere(x,base+hh,-d*.21):readable_row(m,w*.32,0,0,1,C.V+5*j,1.44)
    for x in (-w*.43,w*.43):C.plank(m,x,base+.37,-d*.43,.075,.74,.075,C.DARK,BOIS,.009)
    C.plank(m,0,base+.59,-d*.43,w*.91,.24,.075,C.WARM,BOIS,.012)
    sign_panel(m,w,base+.59,d,kind)
    if variant in (0,2):
        for x in (-w*.37,w*.37):C.plank(m,x,base+.72,-d*.43,.070,.22,.075,C.WARM,BOIS,.008)
        C.plank(m,0,base+.80,-d*.43,w*.88,.06,.085,C.DARK,BOIS,.010)
    elif variant in (1,4):
        m.courbe([(-w*.44,base+.75,-d*.43),(-w*.26,base+.87,-d*.43),(0,base+.91,-d*.43),(w*.26,base+.87,-d*.43),(w*.44,base+.75,-d*.43)],.031,C.WARM,BOIS,8)
    else:
        for x in (-w*.28,w*.28):C.plank(m,x,base+.36,-d*.43,.04,.32,.07,C.DARK,BOIS,.004)
        C.plank(m,0,base+.75,-d*.43,w*.91,.08,.08,C.WARM,BOIS,.014)
    C.plank(m,0,.20,d*.29,w*.86,.06,.07,C.DARK,BOIS,.008)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_marqueurs','atelier_table_trois_niveaux','atelier_comptoir_caisse'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82;rich_legs(m,w,d,y-.11,C.V%3);C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_marqueurs':
        C.plank(m,0,y+.024,-d*.20,w*.87,.048,d*.53,C.WARM,BOIS,.01)
        for i in range(3):C.plank(m,(i-1)*w*.25,y+.050,-d*.37,.075,.004,.020,C.DARK,BOIS,.001)
        readable_row(m,w*.75,y+.048,-d*.20,2,C.V+2,1.56)
        readable_row(m,w*.67,y,d*.25,2,C.V+6,1.17)
    elif typ=='atelier_table_trois_niveaux':
        for j,x in enumerate((-w*.29,0,w*.29)):
            hh=.08+.08*j
            C.plank(m,x,y+hh/2,-d*.15,w*.26,hh,d*.57,C.WARM,BOIS,.009)
            with m.repere(x,y+hh,-d*.15):readable_row(m,w*.22,0,0,1,C.V+5*j,1.06)
        readable_row(m,w*.65,y,d*.25,2,C.V,1.24)
    else:
        for j,x in enumerate((-w*.24,w*.24)):
            with m.repere(x,y,-d*.19):
                C.crate(m,w*.44,d*.49,.10,C.WARM);readable_row(m,w*.35,.060,0,1,C.V+j*9,1.51)
        readable_row(m,w*.70,y,d*.22,2,C.V+5,1.20)
    for x in (-w*.26,w*.26):
        C.plank(m,x,y-.22,d*.39,w*.40,.20,.10,C.DARK,BOIS,.010)
        C.plank(m,x,y-.22,d*.449,w*.37,.16,.017,C.WARM,BOIS,.006)
        m.poutre((x-.055,y-.22,d*.461),(x+.055,y-.22,d*.461),.008,C.SEC,LAITON)

def rich_private(m,original):
    if not m.sommets:return False
    top=max(v[2]for v in m.sommets);xs=[v[0]for v in m.sommets];zs=[-v[1]for v in m.sommets];cx=(min(xs)+max(xs))/2;cz=(min(zs)+max(zs))/2
    done=original(m)
    # Add a second clearly different personal artifact only after footprint/top witness, away from center object.
    for x,z in ((cx-.32,cz),(cx+.32,cz),(cx-.25,cz+.12),(cx+.25,cz+.12)):
        ys=[Finish.top_at(m,x+u,z+v)for u in (-.10,0,.10)for v in (-.065,0,.065)]
        if any(v is None for v in ys)or max(ys)-min(ys)>.002 or abs(top-max(ys))>.025:continue
        y=min(ys)-.001
        C.plank(m,x,y+.020,z,.20,.040,.13,C.WARM,BOIS,.008);C.plank(m,x,y+.046,z,.198,.012,.128,C.ACC,BOIS,.005)
        C.plank(m,x,y+.025,z+.068,.047,.015,.006,C.SEC,LAITON,.002)
        return True
    return done

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;priv=Finish.private_top;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:rich_display(m,w,d,h,kind) if kind.startswith('rich_') or kind in ('casiers','tiroirs','rayonnage','cabinet') else Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    Finish.private_top=lambda m:rich_private(m,priv)
    try:
        d=Finish.with_finish(V6.construire,row,profile,cle)
        v=int(profile['variant'])%3
        d.plan['eclairage']['energie']=(.22,.25,.19)[v]
        # Same actual fixtures, slightly more contrasted lighting on each floor.
        for i,light in enumerate(d.plan['lumieres']):
            light[3]=('f6d79e','f4c989','ffe2b7')[(v+i%2)%3]
            light[5]=round(float(light[5])*(1.15 if i%2==0 else .92),5)
        return d
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app;Finish.private_top=priv
