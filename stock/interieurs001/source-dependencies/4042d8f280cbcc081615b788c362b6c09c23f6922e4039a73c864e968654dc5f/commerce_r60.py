"""Wave60 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r59 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='littleflaredwoodcarafes':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.033+.003*f;hh=.069+.007*f
            vessel(x,0,.020,[(0,rr*.76),(.008,rr*.93),(.038,rr),(hh*.75,rr*.47),(hh,rr*.65),(hh,rr*.46),(.015,rr*.45)],d,BOIS)
            trim(x,.052,0,rr*.96,.004,.002,a)
    elif kind=='littlepastrypuffanddish':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.035+.003*f
            vessel(x,0,.020,[(0,rr*.85),(.006,rr),(.010,rr*.92)],d,GRÈS)
            ball(x,.050,0,rr*.77,.020,rr*.79,iv,ÉMAIL)
            for i in range(n):
                q=tau*i/n;ball(x+rr*.46*cos(q),.065,rr*.46*sin(q),.006,.006,.007,a,ÉMAIL)
            ball(x,.070,0,.006,.005,.006,w,ÉMAIL)
    elif kind=='littletextilebandloops':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40
            box(x,.031,0,ww,.022,D*.72,iv,ÉTOFFE,.003)
            for i in range(n):
                xx=x+(i-(n-1)/2)*ww*.75/n
                cord([(xx,.045,-D*.23),(xx+.004,.046,0),(xx,.045,D*.23)],.002,a if jj<0 else d)
            cord([(x-.014,.045,D*.16),(x,.055,D*.22),(x+.014,.045,D*.16)],.003,w)
    elif kind=='decorativewoodmetalknobs':
        box(0,.01,0,W,.020,D,w)
        for k in range(n):
            x=(k-(n-1)/2)*W*.75/n;rr=.013+.001*f
            vessel(x,0,.020,[(0,rr*.86),(.005,rr),(.015,rr*.57),(.029,rr*.84)],d,BOIS)
            ball(x,.052,0,rr*.85,.010,rr*.85,w,LAITON)
    elif kind=='paperswithsealcase':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;ww=W*.40
        box(x,.033,0,ww,.026,D*.72,d,BOIS,.004)
        for k in range(n):box(x,.048+k*.0038,0,ww*.88,.004,D*.65,iv,ÉTOFFE,.001)
        ball(x,.047+n*.0038,0,.012,.004,.012,a,ÉMAIL)
        x=W*.24
        box(x,.032,0,W*.35,.024,D*.64,w,BOIS,.004)
        box(x,.046,0,W*.32,.005,D*.61,d,BOIS,.001)
        ball(x,.050,0,.008,.004,.008,a,LAITON)
    elif kind=='stackedlittleceramicstrainers':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.033+.003*f
            vessel(x,0,.020,[(0,rr*.84),(.006,rr),(.023,rr),( .028,rr),( .028,rr*.84),(.006,rr*.64)],iv,GRÈS)
            for k in range(n):
                q=tau*k/n;ball(x+rr*.56*cos(q),.044,rr*.56*sin(q),.004,.003,.004,d,ÉMAIL)
    elif kind=='linenpoucheswithclasprolls':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.031+.003*f
        vessel(x,0,.020,[(0,rr*.75),(.013,rr),(.034,rr*.94),(.053,rr*.55),(.062,rr*.45)],iv,ÉTOFFE)
        cord([(x+rr*.53*cos(tau*i/24),.076,rr*.53*sin(tau*i/24))for i in range(25)],.002,d)
        x=W*.24;rr=.022+.002*f
        beam((x,.020+rr,-D*.28),(x,.020+rr,D*.28),rr,a,ÉTOFFE)
        for z in (-D*.20,D*.20):cord([(x+rr*1.01*cos(tau*i/24),.020+rr+rr*1.01*sin(tau*i/24),z)for i in range(25)],.0025,d)
    elif kind=='woodenbowlwithgrainbox':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.033+.003*f
        vessel(x,0,.020,[(0,rr*.76),(.010,rr*.91),(.030,rr),( .034,rr),( .034,rr*.84),(.007,rr*.61)],d,BOIS)
        x=W*.24
        for z in (-D*.33,D*.33):box(x,.039,z,W*.34,.038,.012,w)
        for xx in (x-W*.17,x+W*.17):box(xx,.039,0,.012,.038,D*.66,w)
        for i in range(n):ball(x+(i-(n-1)/2)*W*.25/n,.029,0,.007,.006,.009,a,ÉMAIL)
    elif kind=='fruitsandlittlewovenplates':
        for jj in (-1,1):
            x=jj*W*.24;rr=.040+.003*f
            vessel(x,0,0,[(0,rr*.74),(.006,rr*.96),(.018,rr),( .023,rr),( .023,rr*.83),(.006,rr*.65)],w,BOIS)
            for i in range(n):
                q=tau*i/n;ball(x+rr*.47*cos(q),.031,rr*.47*sin(q),.011,.013,.011,a if i%2 else iv,ÉMAIL)
            trim(x,.017,0,rr*.95,.003,.003,d,BOIS)
    elif kind=='pairedwaxstandstrays':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.033+.003*f
            vessel(x,0,.020,[(0,rr*.84),(.006,rr),(.016,rr*.72),(.025,rr*.46),(.040,rr*.66)],d,BOIS)
            vessel(x,0,.060-.0002,[(0,rr*.52),(.008,rr*.56),(.035+.006*f,rr*.44)],iv,ÉMAIL)
            beam((x,.094+.006*f,0),(x+.002,.106+.006*f,0),.002,w,ÉTOFFE)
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
    if kind not in ('rich_corner_tiers','rich_low_cabinets','rich_braced_back'):return Old.rich_display(m,w,d,h,kind)
    y=.91;rich_legs(m,w,d,y-.12,C.V%3)
    C.plank(m,0,y-.06,0,w,.12,d,C.WOOD,BOIS,.021)
    if kind=='rich_corner_tiers':
        # Two asymmetric product platforms at distinct heights.
        for x,hh in ((-w*.30,.20),(w*.30,.36)):
            C.plank(m,x,y+hh/2,-d*.20,w*.32,hh,d*.40,C.WARM,BOIS,.012)
            with m.repere(x,y+hh,-d*.20):readable_row(m,w*.26,0,0,1,C.V,1.52)
        readable_row(m,w*.80,y,d*.20,2,C.V+7,1.65)
        C.plank(m,0,.43,-d*.10,w*.84,.085,d*.46,C.DARK,BOIS,.012)
        readable_row(m,w*.70,.4725,-d*.10,2,C.V+4,1.22)
    elif kind=='rich_low_cabinets':
        for x in (-w*.29,w*.29):
            C.plank(m,x,.49,-d*.18,w*.36,.50,.40*d,C.WARM,BOIS,.014)
            C.plank(m,x,.49,.032*d,w*.31,.42,.019,C.DARK,BOIS,.010)
            m.boule((x,.50,.056*d),(.020,.016,.012),C.SEC,LAITON,10,5)
        C.plank(m,0,y+.12,-d*.20,w*.85,.24,d*.36,C.WARM,BOIS,.014)
        readable_row(m,w*.71,y+.24,-d*.20,2,C.V+7,1.48)
        readable_row(m,w*.81,y,d*.21,2,C.V,1.65)
    else:
        for x in (-w*.42,w*.42):
            C.plank(m,x,y+.35,-d*.39,.070,.70,.075,C.DARK,BOIS,.008)
        C.plank(m,0,y+.47,-d*.25,w*.86,.070,d*.34,C.WARM,BOIS,.009)
        for x in (-w*.29,w*.29):
            m.poutre((x,y+.05,-d*.20),(x,y+.435,-d*.35),.035,C.WARM,BOIS)
        readable_row(m,w*.74,y+.505,-d*.25,2,C.V,1.37)
        readable_row(m,w*.81,y,d*.20,2,C.V+5,1.68)
    for x in (-w*.44,w*.44):
        if kind!='rich_braced_back':C.plank(m,x,y+.38,-d*.40,.07,.76,.08,C.DARK,BOIS,.007)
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
