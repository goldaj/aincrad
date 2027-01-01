"""Wave49 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r48 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='herbjarclaylabels':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.033+.003*f;hh=.066+.008*f
            vessel(x,0,.020,[(0,rr*.76),(.012,rr*.93),(.035,rr),(hh*.78,rr*.50),(hh,rr*.48)],iv,GRÈS)
            vessel(x,0,.0198+hh,[(0,rr*.48),(.009,rr*.43),(.015,rr*.30)],d,BOIS)
            box(x,.050,rr*.98,.020,.023,.005,a,ÉTOFFE,.001)
            for i in range(2+f):box(x,.043+i*.005,rr*1.04,.012,.002,.001,w,BOIS,.0002)
    elif kind=='pastrymoundclayplates':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.038+.003*f
            vessel(x,0,.020,[(0,rr*.71),(.006,rr),(.012,rr*.93)],d,GRÈS)
            ball(x,.054,0,rr*.73,.024,rr*.69,w,ÉMAIL)
            for i in range(n):q=tau*i/n;ball(x+rr*.43*cos(q),.071,rr*.43*sin(q),.006,.005,.006,a,ÉMAIL)
    elif kind=='weavingthreadframes':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.42,W*.42):beam((x,.020,0),(x,.086,0),.005,d)
        for y in (.038,.082):beam((-W*.42,y,0),(W*.42,y,0),.006,w)
        for i in range(7+f*2):
            x=(i-(6+f*2)/2)*W*.72/(7+f*2);cord([(x,.039,0),(x,.060,.002),(x,.081,0)],.0018,iv if i%2 else a)
        for k in range(3+f):
            z=-D*.32+k*.016;beam((-W*.33,.024,z),(W*.33,.024,z),.004,w)
    elif kind=='brassbowlhandles':
        for jj in (-1,1):
            x=jj*W*.24;rr=.034+.003*f;hh=.043+.006*f
            vessel(x,0,0,[(0,rr*.68),(.012,rr*.87),(hh,rr),(hh+.004,rr),(hh+.004,rr*.84),(.010,rr*.56)],w,LAITON)
            for sg in (-1,1):cord([(x+sg*rr*.96,.029,0),(x+sg*rr*1.24,.038,.007),(x+sg*rr*1.24,.042,-.007),(x+sg*rr*.96,.038,0)],.005,d,LAITON)
    elif kind=='bookspinepatterns':
        C.crate(m,W*s,D*s,.040*s,w)
        for i in range(n):
            x=(i-(n-1)/2)*W*.72/n;ww=W*.58/n;hh=.052+.006*f
            box(x,.040+hh*.50,0,ww,hh,.053,iv,ÉTOFFE,.004)
            box(x,.040+hh*.50,.028,ww*.96,hh*.95,.005,a,ÉTOFFE,.001)
            for k in range(3):box(x,.047+k*.014,.031,ww*.70,.003,.003,d,BOIS,.001)
    elif kind=='woodenbottlestacks':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.027+.003*f;hh=.075+.008*f
            vessel(x,0,.020,[(0,rr*.8),(.010,rr),(.042,rr*.95),(hh*.78,rr*.45),(hh,rr*.43)],a,ÉMAIL)
            ball(x,.023+hh,0,.010,.009,.010,d,BOIS)
            for z in (-D*.30,D*.30):beam((x-.027,.030,z),(x+.027,.030,z),.005,w)
    elif kind=='linenpouchandthread':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.032+.003*f
        vessel(x,0,.020,[(0,rr*.74),(.010,rr*.91),(.031,rr),( .048+.006*f,rr*.58),(.055+.006*f,rr*.40)],a,ÉTOFFE)
        trim(x,.073+.006*f,0,rr*.54,.004,.002,d)
        x=W*.23;rr=.022+.002*f
        vessel(x,0,.020,[(0,rr),(.006,rr),(.010,rr*.64),(.049,rr*.64),(.053,rr),(.059,rr)],w,BOIS)
        for k in range(4+f):trim(x,.035+k*.004,0,rr*.69,.003,.002,iv)
    elif kind=='smallspicepotswithscoops':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.035+.003*f
        vessel(x,0,.020,[(0,rr*.74),(.012,rr*.90),(.041+.004*f,rr),(.045+.004*f,rr),(.045+.004*f,rr*.86),(.011,rr*.56)],iv,GRÈS)
        vessel(x,0,.032,[(0,rr*.56),(.016,rr*.78)],a,ÉMAIL)
        x=W*.24;rr=.024+.003*f;vessel(x,-D*.19,.020,[(0,rr*.68),(.007,rr),(.014,rr*.94),(.014,rr*.80),(.005,rr*.56)],d,BOIS)
        beam((x,.029,-D*.03),(x,.029,D*.36),.005,w)
    elif kind=='woodenbeadedbaskets':
        for jj in (-1,1):
            x=jj*W*.24;rr=.039+.003*f;hh=.038+.005*f
            vessel(x,0,0,[(0,rr*.72),(.010,rr*.84),(hh,rr),(hh+.004,rr),(hh+.004,rr*.85),(.010,rr*.54)],w,BOIS)
            for i in range(6+f*2):q=tau*i/(6+f*2);ball(x+rr*.93*cos(q),hh*.74,rr*.93*sin(q),.004,.005,.004,d,BOIS)
            trim(x,hh,0,rr*.98,.003,.002,a,BOIS)
    elif kind=='fruitbreadrings':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.034+.003*f
            vessel(x,0,.020,[(0,rr*.70),(.006,rr),(.011,rr*.94)],d,GRÈS)
            cord([(x+rr*.62*cos(tau*k/32),.040,rr*.62*sin(tau*k/32))for k in range(33)],.009,iv,ÉMAIL)
            for i in range(n):q=tau*i/n;ball(x+rr*.62*cos(q),.049,rr*.62*sin(q),.004,.004,.004,a,ÉMAIL)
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
    if kind not in ('rich_central_tray','rich_ladder_back','rich_wing_shelf'):return Old.rich_display(m,w,d,h,kind)
    y=.91;rich_legs(m,w,d,y-.12,C.V%3);C.plank(m,0,y-.06,0,w,.12,d,C.WOOD,BOIS,.025)
    if kind=='rich_central_tray':
        for x in (-w*.30,w*.30):
            C.plank(m,x,y+.095,-d*.20,w*.32,.19,d*.43,C.WARM,BOIS,.014)
            with m.repere(x,y+.19,-d*.20):readable_row(m,w*.26,0,0,1,C.V,1.58)
        readable_row(m,w*.82,y,d*.20,2,C.V+7,1.70)
        C.plank(m,0,.48,-d*.15,w*.84,.09,d*.52,C.DARK,BOIS,.012)
        readable_row(m,w*.72,.525,-d*.15,2,C.V+5,1.24)
    elif kind=='rich_ladder_back':
        for x in (-w*.42,w*.42):C.plank(m,x,y+.32,-d*.40,.07,.64,.08,C.DARK,BOIS,.007)
        for hh in (.26,.57):C.plank(m,0,y+hh,-d*.23,w*.88,.06,d*.41,C.WARM,BOIS,.009)
        for hh in (.29,.60):readable_row(m,w*.76,y+hh,-d*.23,2,C.V+round(hh*10),1.35)
        readable_row(m,w*.79,y,d*.19,2,C.V,1.65)
    else:
        for x in (-w*.31,w*.31):
            C.plank(m,x,y+.12,-d*.19,w*.29,.24,d*.44,C.WARM,BOIS,.012)
            with m.repere(x,y+.24,-d*.19):readable_row(m,w*.22,0,0,1,C.V,1.45)
        readable_row(m,w*.82,y,d*.19,2,C.V+4,1.70)
        for x in (-w*.25,w*.25):
            C.plank(m,x,.49,d*.28,w*.40,.51,.10,C.DARK,BOIS,.012)
            C.plank(m,x,.49,d*.339,w*.35,.43,.018,C.WARM,BOIS,.008)
    for x in (-w*.44,w*.44):
        if kind!='rich_ladder_back':C.plank(m,x,y+.38,-d*.40,.07,.76,.08,C.DARK,BOIS,.007)
    C.plank(m,0,y+.72,-d*.40,w*.90,.18,.075,C.WARM,BOIS,.012)
    sign_panel(m,w,y+.72,d,kind)
    C.plank(m,0,.21,d*.28,w*.85,.065,.09,C.DARK,BOIS,.008)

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
