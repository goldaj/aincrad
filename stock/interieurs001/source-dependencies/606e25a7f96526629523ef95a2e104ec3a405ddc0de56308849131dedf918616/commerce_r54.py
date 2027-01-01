"""Wave54 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r53 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='clayjugandwoodtray':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.038+.003*f
        vessel(x,0,.020,[(0,rr*.70),(.012,rr*.85),(.038,rr),(.070,rr*.51),(.075,rr*.60),(.075,rr*.45),(.014,rr*.45)],iv,GRÈS)
        cord([(x-rr*.82,.052,0),(x-rr*1.35,.065,0),(x-rr*1.22,.080,0),(x-rr*.52,.082,0)],.005,a,GRÈS)
        vessel(W*.24,0,.020,[(0,rr*.84),(.007,rr),(.012,rr),(.012,rr*.88),(.005,rr*.75)],d,BOIS)
    elif kind=='littlebreadfans':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24
            for i in range(3+f):
                z=(i-(2+f)/2)*D*.63/(3+f)
                ball(x,.042+i*.002,z,.030+.002*f,.022,.021,iv,ÉMAIL)
                ball(x,.062+i*.002,z,.005,.006,.007,a,ÉMAIL)
    elif kind=='ribbonandtallspool':
        box(0,.01,0,W,.020,D,w)
        rr=.027+.003*f;x=-W*.24
        vessel(x,0,.020,[(0,rr),(.007,rr),(.013,rr*.65),(.065,rr*.65),(.071,rr),(.078,rr)],d,BOIS)
        for i in range(n+3):trim(x,.036+i*.0057,0,rr*.70,.005,.003,a)
        x=W*.24
        for i in range(3):box(x,.028+i*.0098,0,W*.35,.010,D*(.75-i*.08),iv if i!=1 else a,ÉTOFFE,.002)
        cord([(x-W*.17,.052,0),(x,.055,0),(x+W*.17,.052,0)],.004,d)
    elif kind=='smallringbracketboards':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.025+.003*f
            box(x,.038,-D*.18,rr*1.85,.036,.018,d,BOIS,.004)
            cord([(x+rr*cos(tau*i/28),.046+rr*sin(tau*i/28),-.006)for i in range(29)],.0037,a,LAITON)
            for u in (-rr*.5,rr*.5):ball(x+u,.035,-D*.168,.005,.005,.005,w,LAITON)
    elif kind=='scrollandledgertray':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;ww=W*.40
        box(x,.033,0,ww,.026,D*.72,d,BOIS,.004)
        box(x,.050,0,ww*.91,.010,D*.66,iv,ÉTOFFE,.001)
        for k in range(n+1):box(x,.056,-D*.23+k*.012,ww*.72,.002,.003,a,ÉTOFFE,.0005)
        x=W*.24;rr=.018+.002*f
        beam((x,.020+rr,-D*.33),(x,.020+rr,D*.33),rr,iv,ÉTOFFE)
        for z in (-D*.22,D*.22):cord([(x+rr*1.01*cos(tau*i/24),.020+rr+rr*1.01*sin(tau*i/24),z)for i in range(25)],.002,d)
    elif kind=='smallcruetstands':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.026+.004*f;hh=.057+.006*f
            vessel(x,0,.020,[(0,rr*.73),(.010,rr),(.043,rr*.88),(hh,rr*.48),(hh+.006,rr*.52)],iv if jj<0 else a,GRÈS)
            ball(x,.028+hh,0,rr*.39,.006,rr*.39,d,BOIS)
            box(x,.047,-rr*.85,rr*.9,.014,.006,w,ÉTOFFE,.001)
    elif kind=='wovenclothsachetlabel':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.030+.003*f
            vessel(x,0,.020,[(0,rr*.76),(.016,rr),(.035,rr*.94),(.053,rr*.52),(.062,rr*.42)],iv if jj<0 else a,ÉTOFFE)
            cord([(x+rr*.53*cos(tau*i/24),.074,rr*.53*sin(tau*i/24))for i in range(25)],.0025,d)
            box(x,.052,rr*.95,.023,.020,.005,w,ÉTOFFE,.002)
    elif kind=='woodenservingpestles':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.037+.003*f
        vessel(x,0,.020,[(0,rr*.79),(.012,rr),(.039,rr),(.039,rr*.77),(.011,rr*.65)],d,BOIS)
        beam((x,.034,0),(x+.012,.096,-D*.16),.011,w,BOIS)
        x=W*.24;box(x,.027,0,W*.38,.014,D*.72,iv,BOIS,.003)
        for k in range(n):ball(x+(k-(n-1)/2)*W*.30/n,.038,0,.007,.006,.010,a,ÉMAIL)
    elif kind=='applecrateswithdividers':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.46,0,W*.46):box(x,.039,0,.012,.040,D,d)
        for z in (-D*.46,D*.46):box(0,.039,z,W,.040,.012,w)
        for jj in (-1,1):
            x=jj*W*.24
            for k in range(2+f):
                z=(k-(1+f)/2)*D*.72/(2+f)
                rr=.020+.001*f;ball(x,.020+rr,z,rr,rr,rr,a if k%2 else iv,ÉMAIL)
                beam((x,.020+rr*1.93,z),(x+.003,.020+rr*2.15,z),.002,d)
    elif kind=='claywaxstampstands':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.026+.003*f
            vessel(x,0,.020,[(0,rr*.89),(.006,rr),(.016,rr*.67),(.042,rr*.43),(.050,rr*.62)],d,BOIS)
            ball(x,.076,0,rr*.63,.009,rr*.63,w,BOIS)
            box(x,.050,rr*.62,rr*.80,.019,.004,a,ÉMAIL,.001)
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
