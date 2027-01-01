"""Wave48 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r47 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='coppertrayhandledpots':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.033+.003*f;hh=.046+.006*f
            vessel(x,0,.020,[(0,rr*.69),(.013,rr*.89),(hh,rr),(hh+.004,rr),(hh+.004,rr*.84),(.012,rr*.55)],w,LAITON)
            for sg in (-1,1):
                cord([(x,.020+hh*.76,sg*rr*.96),(x+.012,.020+hh*.76,sg*rr*1.25),(x-.012,.020+hh*.76,sg*rr*1.25),(x,.020+hh*.76,sg*rr*.96)],.003,d,LAITON)
    elif kind=='twinedbreadrolls':
        box(0,.01,0,W,.020,D,d)
        for jj in (-1,1):
            x=jj*W*.24;rr=.030+.003*f
            box(x,.025,0,rr*1.92,.010,D*.70,iv,ÉTOFFE,.003)
            ball(x,.050,0,rr*.89,.021,D*.31,w,ÉMAIL)
            for z in (-D*.16,D*.16):cord([(x+rr*.90*cos(tau*k/24),.049+.022*sin(tau*k/24),z)for k in range(25)],.0025,a)
    elif kind=='patternloomminiatures':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.42,W*.42):beam((x,.020,0),(x,.090,0),.005,d)
        for y in (.037,.090):beam((-W*.42,y,0),(W*.42,y,0),.005,w)
        for i in range(6+f*2):
            x=(i-(5+f*2)/2)*W*.72/(6+f*2)
            cord([(x,.038,0),(x,.065,.002*(-1 if i%2 else 1)),(x,.090,0)],.0018,iv if i%2 else a)
        for k in range(4+f):
            y=.043+k*.009;cord([(-W*.36+W*.72*j/28,y,.003*sin(tau*j*(2+f)/28))for j in range(29)],.002,d)
    elif kind=='sealedherbboxes':
        C.crate(m,W*s,D*s,.040*s,w)
        for x in (-W*.25,W*.25):
            for i in range(n):
                xx=x+(i-(n-1)/2)*.010
                beam((xx,.042,-D*.23),(xx,.049,D*.23),.0025,d)
                ball(xx,.055,D*.16,.008,.006,.016,a,ÉTOFFE)
            cord([(x+.014*cos(tau*k/24),.052+.012*sin(tau*k/24),-D*.12)for k in range(25)],.0025,iv)
    elif kind=='woodpenandscrollstands':
        box(0,.01,0,W,.020,D,w)
        x=-W*.25;rr=.021+.003*f
        beam((x,.020+rr,-D*.34),(x,.020+rr,D*.34),rr,iv,ÉTOFFE)
        for z in (-D*.19,D*.19):cord([(x+rr*cos(tau*k/24),.020+rr+rr*sin(tau*k/24),z)for k in range(25)],.0025,a)
        x=W*.25;box(x,.031,0,W*.35,.022,D*.74,d,BOIS,.004)
        for k in range(n):xx=x+(k-(n-1)/2)*W*.25/n;beam((xx,.045,-D*.31),(xx+.004,.045,D*.30),.0025,w,BOIS)
    elif kind=='carvedceramicjugs':
        for jj in (-1,1):
            x=jj*W*.24;rr=.035+.003*f;hh=.072+.008*f
            vessel(x,0,0,[(0,rr*.72),(.013,rr*.91),(.032,rr),(hh*.75,rr*.47),(hh,rr*.70),(hh+.005,rr*.68),(hh+.005,rr*.55),(.013,rr*.55)],a if jj<0 else iv,GRÈS)
            for k in range(3+f):
                q=tau*k/(3+f);beam((x+rr*.87*cos(q),.018,rr*.87*sin(q)),(x+rr*.88*cos(q),.039,rr*.88*sin(q)),.0025,w,GRÈS)
            cord([(x-rr*.76,.032,0),(x-rr*1.24,.050,0),(x-rr*.52,hh*.81,0)],.004,d,GRÈS)
    elif kind=='wovenbuttontrays':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40
            box(x,.026,0,ww,.014,D*.76,iv,ÉTOFFE,.003)
            for i in range(n):
                zz=(i-(n-1)/2)*D*.58/n
                vessel(x,zz,.033,[(0,.010+.001*f),(.004,.012+.001*f),(.008,.010+.001*f)],d,BOIS)
                for sg in (-1,1):ball(x+sg*.004,.041,zz,.002,.0015,.002,a,ÉTOFFE)
    elif kind=='stackedclaydippingbowls':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.036+.003*f
            for i in range(2+f):
                vessel(x,0,.020+.008*i,[(0,rr*.68),(.006,rr*.90),(.023,rr),(.027,rr),(.027,rr*.85),(.006,rr*.56)],iv if i%2 else a,GRÈS)
    elif kind=='liddednutbaskets':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.038+.003*f
            vessel(x,0,.020,[(0,rr*.73),(.010,rr*.85),(.037,rr),(.042,rr*.99),(.042,rr*.87),(.010,rr*.55)],w,BOIS)
            for k in range(2+f):trim(x,.032+.006*k,0,rr*(.87+.04*k),.003,.002,d,BOIS)
            vessel(x,0,.062,[(0,rr),(.007,rr*.91),(.016,rr*.28)],a,BOIS)
            ball(x,.080,0,.006,.006,.006,iv,BOIS)
    elif kind=='littlewovenlampbases':
        for jj in (-1,1):
            x=jj*W*.24;rr=.036+.003*f;hh=.052+.006*f
            vessel(x,0,0,[(0,rr*.83),(.009,rr),(.024,rr*.39),(hh,rr*.34)],w,BOIS)
            vessel(x,0,hh,[(0,rr*.40),(.012,rr*.51),(.026,rr*.80),(.030,rr*.77),(.030,rr*.66),(.010,rr*.36)],a,GRÈS)
            for k in range(2+f):trim(x,.012+k*.004,0,rr*(.85-k*.11),.003,.002,d,BOIS)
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
    if typ not in ('atelier_tiroirs_inclines','atelier_etagere_ouverte','atelier_banc_bordure'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82;rich_legs(m,w,d,y-.11,C.V%3);C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_tiroirs_inclines':
        for j,x in enumerate((-w*.24,w*.24)):
            with m.repere(x,y,-d*.20):
                C.crate(m,w*.43,d*.48,.10,C.WARM)
                readable_row(m,w*.32,.060,0,1,C.V+j*4,1.46)
        readable_row(m,w*.75,y,d*.23,2,C.V+7,1.21)
        for x in (-w*.27,w*.27):
            C.plank(m,x,y-.22,d*.39,w*.39,.18,.10,C.DARK,BOIS,.010)
            C.plank(m,x,y-.22,d*.449,w*.36,.14,.017,C.WARM,BOIS,.006)
            m.poutre((x-.055,y-.22,d*.461),(x+.055,y-.22,d*.461),.008,C.SEC,LAITON)
    elif typ=='atelier_etagere_ouverte':
        for x in (-w*.44,w*.44):
            C.plank(m,x,y+.17,-d*.32,.065,.34,.075,C.DARK,BOIS,.007)
        C.plank(m,0,y+.34,-d*.24,w*.89,.06,d*.43,C.WARM,BOIS,.010)
        readable_row(m,w*.74,y+.37,-d*.24,2,C.V+4,1.18)
        readable_row(m,w*.73,y,d*.22,2,C.V,1.42)
        C.plank(m,0,y-.36,-d*.20,w*.87,.08,d*.42,C.DARK,BOIS,.010)
        readable_row(m,w*.67,y-.32,-d*.20,2,C.V+8,1.12)
    else:
        C.plank(m,0,y+.028,-d*.38,w*.92,.058,.06,C.DARK,BOIS,.008)
        for x in (-w*.44,w*.44):C.plank(m,x,y+.028,0,.06,.058,d*.75,C.WARM,BOIS,.008)
        readable_row(m,w*.72,y,-d*.19,2,C.V+3,1.65)
        readable_row(m,w*.65,y,d*.22,2,C.V+5,1.20)
        C.plank(m,0,y-.23,d*.39,w*.86,.20,.10,C.DARK,BOIS,.010)
        for x in (-w*.25,w*.25):C.plank(m,x,y-.23,d*.449,w*.35,.14,.017,C.WARM,BOIS,.006)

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
