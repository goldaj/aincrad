"""Wave46 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r45 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='woodenbottledrains':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.026+.003*f;hh=.068+.008*f
            vessel(x,0,.020,[(0,rr*.8),(.010,rr),(.037,rr*.94),(hh*.76,rr*.49),(hh,rr*.45)],a if jj<0 else iv,ÉMAIL)
            ball(x,.023+hh,0,.008,.008,.008,d,BOIS)
        for z in (-D*.39,D*.39):box(0,.035,z,W*.90,.030,.018,d,BOIS,.003)
        for x in (-W*.42,W*.42):beam((x,.020,-D*.35),(x,.078,-D*.35),.006,w)
        beam((-W*.42,.072,-D*.35),(W*.42,.072,-D*.35),.006,w)
    elif kind=='pastrymouldchests':
        C.crate(m,W*s,D*s,.040*s,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.031+.003*f;hh=.037+.006*f
            vessel(x,0,.040,[(0,rr*.75),(.007,rr),(hh,rr),(hh+.004,rr*.98),(hh+.004,rr*.83),(.009,rr*.61)],d,GRÈS)
            for i in range(n):q=tau*i/n;ball(x+rr*.95*cos(q),.044+hh*.72,rr*.95*sin(q),.0035,.010,.0035,w,LAITON)
    elif kind=='tiedribbonbooklets':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40
            box(x,.034,0,ww,.028,D*.73,iv,ÉTOFFE,.005)
            for i in range(n):
                xx=x+(i-(n-1)/2)*ww*.65/n
                box(xx,.050,0,ww*.52/n,.005,D*.60,a if i%2 else d,ÉTOFFE,.001)
            cord([(x-ww*.40,.052,D*.26),(x,.055,D*.28),(x+ww*.40,.052,D*.26)],.0025,w)
    elif kind=='roundmetalplatesamples':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.038+.003*f
            vessel(x,0,.020,[(0,rr*.70),(.006,rr*.85),(.012,rr),(.017,rr*.99),(.017,rr*.85),(.008,rr*.61)],w,LAITON)
            for i in range(5+f*2):q=tau*i/(5+f*2);ball(x+rr*.75*cos(q),.036,rr*.75*sin(q),.003,.002,.003,d,LAITON)
    elif kind=='openbookcasesamples':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40;hh=.040+.006*f
            box(x,.020+hh*.5,0,ww,hh,D*.74,iv,ÉTOFFE,.006)
            for z in (-D*.38,D*.38):box(x,.020+hh*.5,z,ww*.94,hh*.95,.005,a,ÉTOFFE,.002)
            beam((x-ww*.47,.020+hh*.5,-D*.34),(x-ww*.47,.020+hh*.5,D*.34),hh*.45,d,ÉTOFFE)
            for k in range(n):box(x,.022+k*.006,D*.382,ww*.75,.003,.003,w,ÉTOFFE,.001)
    elif kind=='liddedspiceurns':
        for jj in (-1,1):
            x=jj*W*.24;rr=.034+.003*f;hh=.069+.008*f
            vessel(x,0,0,[(0,rr*.69),(.013,rr*.93),(.037,rr),(hh*.84,rr*.66),(hh,rr*.69)],iv if jj<0 else a,GRÈS)
            vessel(x,0,hh,[(0,rr*.70),(.009,rr*.67),(.017,rr*.23)],w,BOIS)
            ball(x,hh+.020,0,.008,.006,.008,d,BOIS)
            trim(x,.037,0,rr*.99,.004,.002,a,ÉMAIL)
    elif kind=='woodenclothespegs':
        box(0,.01,0,W,.020,D,w)
        for i in range(n):
            x=(i-(n-1)/2)*W*.73/n
            box(x,.030,0,.025,.022,D*.73,iv,ÉTOFFE,.004)
            for j in (-1,1):box(x+j*.006,.044,0,.010,.009,D*.41,w,BOIS,.002)
            beam((x-.010,.046,0),(x+.010,.046,0),.0025,d,LAITON)
    elif kind=='raisedservingdishes':
        for jj in (-1,1):
            x=jj*W*.24;rr=.039+.003*f;hh=.032+.006*f
            vessel(x,0,0,[(0,rr*.65),(.007,rr*.69),(.017,rr*.28),(hh,rr*.40)],d,BOIS)
            vessel(x,0,hh,[(0,rr*.44),(.009,rr*.80),(.027,rr),(.031,rr),( .031,rr*.86),(.009,rr*.56)],iv if jj<0 else a,GRÈS)
            for i in range(n):q=tau*i/n;ball(x+rr*.45*cos(q),hh+.018,rr*.45*sin(q),.006,.007,.006,w,ÉMAIL)
    elif kind=='smallbowlwovenrims':
        for jj in (-1,1):
            x=jj*W*.24;rr=.036+.003*f;hh=.036+.005*f
            vessel(x,0,0,[(0,rr*.74),(.010,rr*.86),(hh,rr),(hh+.004,rr),(hh+.004,rr*.86),(.012,rr*.56)],w,BOIS)
            for k in range(2+f):trim(x,hh-.005*k,0,rr*(.98-.03*k),.003,.002,d,BOIS)
            cord([(x+rr*cos(tau*i/32),hh+.006+.003*sin(tau*i*n/32),rr*sin(tau*i/32))for i in range(33)],.0025,a,BOIS)
    elif kind=='fruitandnutboxes':
        C.crate(m,W*s,D*s,.040*s,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.022+.002*f
            for i in range(n):
                q=tau*i/n;ball(x+rr*.60*cos(q),.052,rr*.60*sin(q),.010,.012,.010,a if i%2 else iv,ÉMAIL)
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
