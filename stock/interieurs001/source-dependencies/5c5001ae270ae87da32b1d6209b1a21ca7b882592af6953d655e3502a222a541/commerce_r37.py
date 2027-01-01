"""Wave37 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r36 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='ceramicpitcherandbowl':
        box(0,.01,0,W,.020,D,w)
        rr=.038+.004*f;x=-W*.24;h=.080+.008*f
        vessel(x,0,.020,[(0,rr*.70),(.020,rr),(.055,rr*.80),(h,rr*.42),(h+.005,rr*.54),(h+.005,rr*.42),(.055,rr*.60)],iv,GRÈS)
        cord([(x-rr*.75,.020+h*.66,0),(x-rr*1.22,.020+h*.50,0),(x-rr*.80,.020+h*.18,0)],.005,w,GRÈS)
        x=W*.25;r2=.034+.003*f
        vessel(x,0,.020,[(0,r2*.74),(.015,r2*.86),(.032,r2),(.037,r2),(.037,r2*.85),(.010,r2*.58)],a,GRÈS)
    elif kind=='threadbobbinstack':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.020+.003*f
            vessel(x,0,.020,[(0,rr*.80),(.005,rr),(.010,rr*.48),(.043,rr*.48),(.048,rr),(.053,rr*.83)],d,BOIS)
            for i in range(3+f):trim(x,.033+i*.005,0,rr*.80,.004,.002,a if j<0 else iv,ÉTOFFE)
            cord([(x,.061,rr*.8),(x+rr,.057,rr*1.28),(x+rr*1.5,.024,rr*1.30)],.0018,w)
    elif kind=='stackedwoodencoasters':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f
            for i in range(2+f):
                r2=rr*(1-.05*i);vessel(x,0,.020+i*.008,[(0,r2*.89),(.004,r2),(.009,r2*.94)],d if i%2 else w,BOIS)
            for i in range(n):q=tau*i/n;ball(x+rr*.46*cos(q),.020+(1+f)*.008+.010,rr*.46*sin(q),.004,.002,.004,a,BOIS)
    elif kind=='smallclothsculpture':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.052+.006*f
            ball(x,.020+h*.48,0,ww*.49,h*.46,D*.22,iv,ÉTOFFE)
            trim(x,.020+h*.78,0,ww*.31,.006,.003,a,ÉTOFFE)
            cord([(x-ww*.31,.020+h*.78,0),(x,.023+h*.82,.009),(x+ww*.31,.020+h*.78,0),(x+ww*.39,.020+h*.56,.009)],.002,w)
    elif kind=='fruitbowlandbread':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.035+.003*f
        vessel(x,0,.020,[(0,rr*.69),(.013,rr*.85),(.030,rr),(.035,rr),(.035,rr*.84),(.012,rr*.56)],iv,GRÈS)
        for i in range(n):q=tau*i/n;ball(x+rr*.42*cos(q),.043,rr*.42*sin(q),.012,.013,.012,a,ÉMAIL)
        x=W*.24;ball(x,.044,0,rr,.024+.003*f,rr*.80,w,ÉMAIL)
    elif kind=='paintsampleboard':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;ww=W*.65/n;h=.065+.006*f
            box(x,.020+h*.5,-D*.12,ww,h,.018,d)
            box(x,.020+h*.5,-D*.109,ww*.82,h*.82,.008,iv,GRÈS,.003)
            for i in range(3):box(x,.035+i*.013,-D*.102,ww*.68,.008,.003,a if i%2 else w,ÉMAIL,.001)
    elif kind=='porcelainhandles':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;rr=.015+.0013*f
            cord([(x+rr*cos(tau*i/16),.020+rr+rr*sin(tau*i/16),0)for i in range(17)],.004,iv,GRÈS)
            box(x,.024,rr*.53,.018,.008,.018,d,BOIS,.003)
            ball(x,.020+2*rr,0,.005,.004,.005,a,ÉMAIL)
    elif kind=='doughmoldingboards':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.029+.003*f
            trim(x,.037,0,rr,.034,.005,d,FER)
            vessel(x,0,.020,[(0,rr*.76),(.007,rr*.82),(.011,rr*.72)],iv,ÉMAIL)
            for i in range(n):q=tau*i/n;ball(x+rr*.45*cos(q),.033,rr*.45*sin(q),.004,.003,.004,a,ÉMAIL)
    elif kind=='pairedstamps':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.022+.003*f
            vessel(x,0,.020,[(0,rr*.88),(.008,rr),(.014,rr*.42),(.039,rr*.42),(.045,rr*.79)],w,BOIS)
            ball(x,.020+.052,0,rr*.75,.010,rr*.75,d,BOIS)
            for i in range(3):q=tau*i/3;ball(x+rr*.4*cos(q),.032,rr*.4*sin(q),.003,.002,.003,a,BOIS)
    elif kind=='foldedparcelsets':
        C.crate(m,W*s,D*s,.054*s,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.39;h=.044+.009*f
            box(x,.056+h*.5,0,ww,h,D*.70,iv,ÉTOFFE,.007)
            for z in (-D*.22,D*.22):cord([(x-ww*.43,.056+h,z),(x,.058+h,z),(x+ww*.43,.056+h,z)],.002,a)
            box(x,.057+h,0,.025,.004,.022,d,ÉTOFFE,.001)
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
    if not kind.startswith('rich_'):return Display.new_display(Finish.display,m,w,d,h,kind)
    variant={'rich_oval':0,'rich_cupboard':1,'rich_dualrail':2,'rich_plinth':3,'rich_framebox':4,'rich_windowed':5}[kind]
    base=.91
    rich_legs(m,w,d,base-.12,variant%3)
    C.plank(m,0,base-.06,0,w,.12,d,C.WOOD,BOIS,.026)
    # Lower apron/cupboard fronts, visible from customer approach; handle stems in actual wood.
    if variant in (0,2,4):
        for x in (-w*.24,w*.24):
            C.plank(m,x,.50,d*.27,w*.43,.49,.11,C.DARK,BOIS,.015)
            C.plank(m,x,.50,d*.336,w*.39,.43,.023,C.WARM,BOIS,.008)
            m.poutre((x-.055,.56,d*.351),(x+.055,.56,d*.351),.009,C.SEC,LAITON)
    else:
        C.plank(m,0,.34,-d*.20,w*.85,.09,d*.48,C.WARM,BOIS,.012)
        readable_row(m,w*.72,.385,-d*.20,2,C.V+51,1.12)
    # A row displayed near edge, hero size > old tiny goods (1.5–1.9 scale).
    readable_row(m,w*.83,base,d*.19,2,C.V,1.75)
    if variant in (0,1,3):
        C.plank(m,0,base+.09,-d*.24,w*.84,.18,d*.42,C.DARK,BOIS,.014)
        readable_row(m,w*.72,base+.18,-d*.24,2,C.V+5,1.55)
    else:
        for j,x in enumerate((-w*.24,w*.24)):
            hh=.15+.10*((j+variant)%2)
            C.plank(m,x,base+hh*.50,-d*.24,w*.39,hh,d*.39,C.WARM,BOIS,.014)
            with m.repere(x,base+hh,-d*.24):readable_row(m,w*.29,0,0,1,C.V+7*j,1.42)
    # New structural top: shallower trim with distinct foot rail and display marker.
    for x in (-w*.43,w*.43):C.plank(m,x,base+.30,-d*.43,.070,.60,.075,C.DARK,BOIS,.010)
    C.plank(m,0,base+.48,-d*.43,w*.91,.22,.07,C.WOOD,BOIS,.012)
    sign_panel(m,w,base+.48,d,kind)
    if variant in (0,5):
        m.courbe([(-w*.44,base+.59,-d*.43),(-w*.32,base+.76,-d*.43),(0,base+.81,-d*.43),(w*.32,base+.76,-d*.43),(w*.44,base+.59,-d*.43)],.030,C.WARM,BOIS,8)
    elif variant in (1,3):
        for x in (-w*.36,w*.36):
            C.plank(m,x,base+.60,-d*.43,.075,.22,.08,C.WARM,BOIS,.008)
        C.plank(m,0,base+.71,-d*.43,w*.86,.06,.085,C.DARK,BOIS,.009)
    else:
        C.plank(m,0,base+.62,-d*.43,w*.93,.10,.08,C.WARM,BOIS,.014)
        for x in (-w*.27,w*.27):C.plank(m,x,base+.35,-d*.43,.035,.23,.069,C.DARK,BOIS,.005)
    # Front lower rail and drawer marker; actual attached to uprights.
    C.plank(m,0,.28,d*.30,w*.87,.08,.07,C.DARK,BOIS,.010)
    for x in (-w*.31,w*.31):C.plank(m,x,.60,d*.35,.055,.22,.035,C.WARM,BOIS,.004)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_grands_bacs','atelier_table_deballage','atelier_comptoir_petit_outil'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82;rich_legs(m,w,d,y-.11,C.V%3);C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_grands_bacs':
        for j,x in enumerate((-w*.24,w*.24)):
            with m.repere(x,y,-d*.16):
                C.crate(m,w*.44,d*.60,.12,C.WARM);readable_row(m,w*.36,.060,0,1,C.V+6*j,1.48)
        readable_row(m,w*.68,y,d*.27,2,C.V+2,1.16)
    elif typ=='atelier_table_deballage':
        C.plank(m,0,y+.021,-d*.18,w*.87,.042,d*.57,C.DARK,BOIS,.010)
        readable_row(m,w*.75,y+.042,-d*.18,2,C.V,1.60)
        C.plank(m,0,y+.016,d*.22,w*.66,.032,d*.29,C.WARM,BOIS,.007)
        readable_row(m,w*.60,y+.032,d*.22,2,C.V+3,1.07)
    else:
        for x in (-w*.38,w*.38):C.plank(m,x,y+.15,-d*.33,.070,.30,.080,C.DARK,BOIS,.007)
        C.plank(m,0,y+.31,-d*.27,w*.84,.04,.24,C.WARM,BOIS,.008)
        readable_row(m,w*.72,y+.33,-d*.27,2,C.V+4,1.25)
        readable_row(m,w*.71,y,d*.18,2,C.V,1.48)
    for j,x in enumerate((-w*.26,w*.26)):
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
