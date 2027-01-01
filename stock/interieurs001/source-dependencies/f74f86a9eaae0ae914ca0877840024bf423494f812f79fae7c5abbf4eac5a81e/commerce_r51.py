"""Wave51 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r50 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='copperbowlandladle':
        box(0,.01,0,W,.020,D,w)
        rr=.037+.003*f;x=-W*.25
        vessel(x,0,.020,[(0,rr*.69),(.013,rr*.89),(.044+.006*f,rr),(.048+.006*f,rr),(.048+.006*f,rr*.85),(.010,rr*.57)],w,LAITON)
        x=W*.25;vessel(x,-D*.20,.020,[(0,.017),(.007,.026),(.014,.025),(.014,.021),(.005,.014)],d,LAITON)
        beam((x,.032,-D*.02),(x,.034,D*.38),.005,w,BOIS)
        for k in range(n):q=tau*k/n;ball(-W*.25+rr*.90*cos(q),.050+.006*f,rr*.90*sin(q),.003,.002,.003,a,LAITON)
    elif kind=='pastrypetalforms':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;rr=.037+.003*f
            vessel(x,0,.020,[(0,rr*.71),(.006,rr),(.012,rr*.94)],d,GRÈS)
            for i in range(5+f):
                q=tau*i/(5+f);ball(x+rr*.49*cos(q),.044,rr*.49*sin(q),.012,.013,.012,iv,ÉMAIL)
            ball(x,.045,0,.012,.014,.012,a,ÉMAIL)
    elif kind=='tiedlinenboardsets':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40
            for i in range(2+f):box(x,.028+i*.013,0,ww*(1-.025*i),.014,D*.75,iv if i%2 else a,ÉTOFFE,.005)
            cord([(x-ww*.38,.041+(1+f)*.013,D*.21),(x,.044+(1+f)*.013,D*.23),(x+ww*.38,.041+(1+f)*.013,D*.21)],.0025,d)
    elif kind=='woodenclosedpotstands':
        for jj in (-1,1):
            x=jj*W*.24;rr=.033+.003*f;hh=.046+.006*f
            vessel(x,0,0,[(0,rr*.73),(.008,rr*.86),(.014,rr*.53),(.025,rr*.67),(hh,rr*.93)],d,BOIS)
            vessel(x,0,hh-.0002,[(0,rr*.93),(.007,rr*.84),(.015,rr*.19)],w,BOIS)
            ball(x,hh+.019,0,.008,.006,.008,a,BOIS)
    elif kind=='miniscrollandpaperweights':
        box(0,.01,0,W,.020,D,w)
        x=-W*.25;rr=.020+.003*f
        beam((x,.020+rr,-D*.34),(x,.020+rr,D*.34),rr,iv,ÉTOFFE)
        for z in (-D*.22,D*.22):cord([(x+rr*cos(tau*k/24),.020+rr+rr*sin(tau*k/24),z)for k in range(25)],.0025,a)
        x=W*.25;vessel(x,0,.020,[(0,rr*.80),(.009,rr*1.35),(.015,rr*1.1)],d,BOIS);ball(x,.050,0,rr*1.10,.020,rr*.91,a,ÉMAIL)
    elif kind=='bottleandclothholders':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.028+.003*f;hh=.069+.008*f
        vessel(x,0,.020,[(0,rr*.76),(.012,rr*.93),(.037,rr),(hh*.78,rr*.48),(hh,rr*.50)],iv,GRÈS)
        vessel(x,0,.0198+hh,[(0,rr*.50),(.009,rr*.43),(.015,rr*.30)],d,BOIS)
        x=W*.24;ww=W*.40;box(x,.035,0,ww,.030,D*.75,a,ÉTOFFE,.006)
        for k in range(n):box(x,.051,-D*.28+k*.018,ww*.75,.003,.006,iv,ÉTOFFE,.001)
    elif kind=='weavingornamentcards':
        box(0,.01,0,W,.020,D,w)
        for jj in (-1,1):
            x=jj*W*.24;ww=W*.40
            box(x,.025,0,ww,.012,D*.78,iv,ÉTOFFE,.003)
            for k in range(n):q=tau*k/n;ball(x+ww*.30*cos(q),.034,D*.25*sin(q),.004,.003,.004,a,BOIS)
            cord([(x-ww*.33,.033,0),(x,.035,D*.23),(x+ww*.33,.033,0)],.002,d)
    elif kind=='deepclaycupssets':
        for jj in (-1,1):
            x=jj*W*.24;rr=.032+.003*f;hh=.062+.006*f
            vessel(x,0,0,[(0,rr*.72),(.013,rr*.85),(hh,rr),(hh+.004,rr),(hh+.004,rr*.87),(.011,rr*.56)],iv if jj<0 else a,GRÈS)
            for k in range(2+f):trim(x,.022+k*.006,0,rr*(.88+k*.025),.003,.002,d,ÉMAIL)
            cord([(x-rr*.82,.018,0),(x-rr*1.26,.040,0),(x-rr*.91,hh*.81,0)],.004,w,GRÈS)
    elif kind=='wovenfruitcups':
        for jj in (-1,1):
            x=jj*W*.24;rr=.039+.003*f
            vessel(x,0,0,[(0,rr*.73),(.009,rr*.85),(.041,rr),(.046,rr*.99),(.046,rr*.85),(.011,rr*.59)],w,BOIS)
            for k in range(2+f):trim(x,.015+k*.008,0,rr*(.86+k*.05),.003,.002,d,BOIS)
            for i in range(n):q=tau*i/n;ball(x+rr*.46*cos(q),.038,rr*.46*sin(q),.011,.013,.011,a if i%2 else iv,ÉMAIL)
    elif kind=='woodsealhangingracks':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.42,W*.42):beam((x,.020,-D*.22),(x,.099,-D*.22),.005,d)
        beam((-W*.42,.095,-D*.22),(W*.42,.095,-D*.22),.006,w)
        for i in range(n):
            x=(i-(n-1)/2)*W*.69/n;rr=.018+.002*f
            cord([(x,.095,-D*.22),(x,.070,-D*.22),(x,.060,-D*.16)],.002,a)
            vessel(x,-D*.15,.028,[(0,rr*.80),(.009,rr),(.018,rr*.45),(.030,rr*.40)],d,BOIS)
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
