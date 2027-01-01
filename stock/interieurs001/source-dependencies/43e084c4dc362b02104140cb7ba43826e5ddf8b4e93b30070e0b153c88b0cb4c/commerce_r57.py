"""Wave57 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r56 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='ceramicnarrowflasktrays':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.030+.003*f;hh=.084+.008*f
            vessel(x,0,.020,[(0,rr*.74),(.008,rr*.86),(.044,rr),(hh*.78,rr*.40),(hh,rr*.46)],iv if jj<0 else a,GRÈS)
            ball(x,.023+hh,0,rr*.30,.007,rr*.30,d,BOIS)
            trim(x,.060,0,rr*.90,.005,.002,w,GRÈS)
    elif kind=='littlefilledbreadrolls':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.032+.003*f
            ball(x,.039,0,rr,.019,D*.29,iv,ÉMAIL)
            ball(x,.052,0,rr*.82,.011,D*.25,a,ÉMAIL)
            ball(x,.065,0,rr*.89,.012,D*.27,w,ÉMAIL)
            for k in range(n):
                xx=x+(k-(n-1)/2)*rr*.74/n
                ball(xx,.075,0,.004,.003,.006,iv,ÉMAIL)
    elif kind=='threadcardswithlittleloops':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40
            box(x,.029,0,ww,.018,D*.74,iv,ÉTOFFE,.003)
            for i in range(n):
                xx=x+(i-(n-1)/2)*ww*.65/n;rr=.010+.001*f
                cord([(xx+rr*cos(tau*j/24),.040,rr*sin(tau*j/24))for j in range(25)],.002,a if jj<0 else d)
    elif kind=='littlecopperbowlswithtabs':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.035+.003*f
            vessel(x,0,.020,[(0,rr*.76),(.007,rr*.92),(.025,rr),( .028,rr),( .028,rr*.84),(.007,rr*.65)],w,LAITON)
            for sg in (-1,1):box(x,.041,sg*rr*.96,.022,.010,.025,d,LAITON,.002)
    elif kind=='foldednotebookandbookmark':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40
            box(x,.028,0,ww,.016,D*.75,d,BOIS,.004)
            box(x,.043,0,ww*.91,.014,D*.68,iv,ÉTOFFE,.002)
            box(x,.052,0,ww*.88,.005,D*.73,a,BOIS,.001)
            cord([(x+ww*.25,.055,-D*.12),(x+ww*.25,.055,D*.25),(x+ww*.24,.039,D*.42)],.003,w)
    elif kind=='clayjarandmeasureladle':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.034+.003*f
        vessel(x,0,.020,[(0,rr*.72),(.013,rr*.91),(.047,rr),( .051,rr),( .051,rr*.80),(.011,rr*.62)],a,GRÈS)
        x=W*.24;rr=.024+.002*f
        vessel(x,-D*.14,.020,[(0,rr*.78),(.006,rr),(.018,rr),( .020,rr),( .020,rr*.81),(.006,rr*.59)],d,BOIS)
        beam((x,.032,D*.03),(x,.034,D*.36),.005,w,BOIS)
    elif kind=='woodreelsandfabriccases':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.024+.002*f
            vessel(x,0,.020,[(0,rr),(.007,rr),(.014,rr*.59),(.050,rr*.59),(.057,rr),(.064,rr)],d,BOIS)
            for i in range(4+f):trim(x,.034+i*.0048,0,rr*.67,.004,.003,a if jj<0 else iv)
            box(x,.027,-D*.32,rr*1.80,.014,D*.23,w,ÉTOFFE,.003)
    elif kind=='littlebowlwithwoodmeasures':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.036+.003*f
        vessel(x,0,.020,[(0,rr*.76),(.010,rr*.93),(.039,rr),( .043,rr),( .043,rr*.84),(.009,rr*.62)],d,BOIS)
        x=W*.24
        for k in range(n):
            z=(k-(n-1)/2)*D*.72/n
            box(x,.029,z,W*.34,.018,.012,w,BOIS,.002)
            box(x+W*.15,.039,z,.022,.008,.015,a,BOIS,.002)
    elif kind=='figsandberrytray':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.036+.003*f
            vessel(x,0,.020,[(0,rr*.77),(.006,rr),(.015,rr),( .018,rr),( .018,rr*.85),(.006,rr*.69)],d,GRÈS)
            for i in range(n):
                q=tau*i/n;xx=x+rr*.47*cos(q);z=rr*.47*sin(q)
                ball(xx,.047,z,.011,.014,.011,a if i%2 else iv,ÉMAIL)
                ball(xx,.060,z,.006,.003,.006,w,ÉMAIL)
    elif kind=='woodenwaxdisplays':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.035+.003*f
            vessel(x,0,.020,[(0,rr*.82),(.006,rr),(.016,rr*.67),(.025,rr*.46),(.049,rr*.75)],d,BOIS)
            vessel(x,0,.069,[(0,rr*.55),(.009,rr*.60),(.039+.006*f,rr*.50)],iv,ÉMAIL)
            beam((x,.107+.006*f,0),(x+.002,.119+.006*f,0),.002,w,ÉTOFFE)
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
