"""Wave35 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r34 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='twinpotstands':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.037+.003*f
            vessel(x,0,.020,[(0,rr*.83),(.011,rr),(.017,rr*.95),(.017,rr*.65),(.010,rr*.53)],d,BOIS)
            vessel(x,0,.031,[(0,rr*.62),(.017,rr*.8),(.052+.006*f,rr*.72),( .058+.006*f,rr*.72),( .058+.006*f,rr*.58),(.016,rr*.51)],iv,GRÈS)
            trim(x,.031+.053+.006*f,0,rr*.72,.004,.002,a,ÉMAIL)
    elif kind=='bookandsealdesk':
        box(0,.01,0,W,.020,D,w)
        x=-W*.20;ww=W*.47
        box(x,.034,0,ww,.027,D*.83,iv,ÉTOFFE,.005)
        box(x,.050,0,ww*.96,.005,D*.84,w)
        for i in range(3+f):box(x,.054,-D*.25+i*.009,ww*.72,.002,.003,a,ÉTOFFE,.001)
        x=W*.25;rr=.018+.002*f
        vessel(x,-D*.13,.020,[(0,rr),(.009,rr),(.013,rr*.55),(.035,rr*.55),(.040,rr*.89)],d,BOIS)
        ball(x,.066,-D*.13,rr*.85,.010,rr*.85,w,BOIS)
        vessel(x,D*.25,.020,[(0,rr*.72),(.005,rr),(.009,rr*.89)],a,ÉMAIL)
    elif kind=='threadandribbontray':
        C.crate(m,W*s,D*s,.054*s,w)
        for j in (-1,1):
            x=j*W*.24;rr=.019+.003*f
            vessel(x,-D*.14,.055,[(0,rr),(.006,rr),(.011,rr*.5),(.040,rr*.5),(.046,rr),(.053,rr*.87)],d,BOIS)
            for i in range(3+f):trim(x,.065+i*.005,-D*.14,rr*.81,.003,.002,a,ÉTOFFE)
            cord([(x,.061,D*.11),(x+.012,.066,D*.23),(x-.012,.067,D*.30)],.003,iv)
    elif kind=='honeycupboards':
        box(0,.01,0,W,.020,D,w)
        x=-W*.22;rr=.036+.003*f;h=.065+.006*f
        vessel(x,-D*.12,.020,[(0,rr*.76),(.014,rr),(h,rr*.69),(h+.004,rr*.69)],a,GRÈS)
        vessel(x,-D*.12,.024+h,[(0,rr*.78),(.010,rr*.77)],w,BOIS)
        x=W*.24;rr2=.029+.003*f
        vessel(x,D*.08,.020,[(0,rr2*.70),(.020,rr2),(.024,rr2),(.024,rr2*.85),(.008,rr2*.60)],iv,GRÈS)
        beam((x,.035,-D*.22),(x+.015,.035,D*.26),.0035,w,BOIS)
    elif kind=='bakerbasketsmixed':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.037+.003*f
            vessel(x,0,.020,[(0,rr*.65),(.014,rr*.88),(.022,rr)],w,ÉTOFFE)
            trim(x,.042,0,rr,.004,.002,d,ÉTOFFE)
            if j<0:ball(x,.050,0,rr*.85,.025,rr*.82,iv,ÉMAIL)
            else:
                for i in range(n):q=tau*i/n;ball(x+.014*cos(q),.052,.014*sin(q),.013,.018,.012,iv if i%2 else a,ÉMAIL)
    elif kind=='clothtoolcollections':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;ww=W*.40
        box(x,.038,0,ww,.036,D*.80,iv,ÉTOFFE,.006)
        for z in (-D*.22,D*.22):cord([(x-ww*.42,.056,z),(x,.058,z),(x+ww*.42,.056,z)],.002,a)
        x=W*.24
        beam((x,.028,-D*.34),(x,.028,D*.25),.004,w)
        ball(x,.030,D*.33,.013,.008,.023,d,ÉTOFFE)
    elif kind=='carvedcandleboards':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;rr=.010+.0014*f;h=.043+.009*((j+f)%3)
            vessel(x,0,.020,[(0,rr*.83),(.006,rr),(h,rr*.76),(h+.006,rr*.60)],iv,ÉMAIL)
            beam((x,.020+h+.006,0),(x,.020+h+.014,0),.0014,d,ÉTOFFE)
        for x in (-W*.41,W*.41):box(x,.032,0,.017,.024,D*.83,w)
    elif kind=='glazedtileframes':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.068+.006*f
            box(x,.020+h*.50,-D*.16,ww,h,.018,d)
            box(x,.020+h*.50,-D*.149,ww*.82,h*.82,.008,iv,GRÈS,.003)
            for i in range(4+f):
                z=.020+h*.20+i*h*.6/(3+f)
                cord([(x-ww*.31,z,-D*.14),(x,z+.004,-D*.14),(x+ww*.31,z,-D*.14)],.0018,a,ÉMAIL)
    elif kind=='potandbrushtrays':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.035+.003*f;h=.042+.006*f
        vessel(x,0,.020,[(0,rr*.64),(.012,rr*.82),(h,rr),(h+.004,rr),(h+.004,rr*.86),(.014,rr*.59)],iv,GRÈS)
        x=W*.24
        for i in range(n):
            xx=x+(i-(n-1)/2)*.012
            beam((xx,.025,-D*.33),(xx,.025,D*.16),.0025,w)
            ball(xx,.026,D*.28,.004,.004,.019,a if i%2 else d,ÉTOFFE)
    elif kind=='stampedwoodtray':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f
            vessel(x,0,.020,[(0,rr*.88),(.007,rr),(.012,rr*.90)],d,BOIS)
            for i in range(n+2):
                q=tau*i/(n+2)
                ball(x+rr*.61*cos(q),.034,rr*.61*sin(q),.004,.002,.004,a,BOIS)
            ball(x,.034,0,.007,.002,.007,iv,BOIS)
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
    # Two distinct structures, three occupied levels. Main shelf positions within original depth/height envelope.
    rich_legs(m,w,d,.18,C.V%3)
    for x in (-w*.44,w*.44):
        C.plank(m,x,h*.52,-d*.33,.07,h-.12,.06,C.DARK,BOIS,.008)
        C.plank(m,x,h*.52,d*.36,.052,h-.13,.055,C.WOOD,BOIS,.006)
    for j,y in enumerate((.27,.82,1.35)):
        C.plank(m,0,y-.045,0,w,.09,d,C.WOOD,BOIS,.012)
        C.plank(m,0,y-.036,d*.50+.003,w*.96,.035,.012,C.DARK,BOIS,.004)
        readable_row(m,w*.80,y,0,3 if w>=1.9 else 2,C.V+7*j,1.30 if w>=1.9 else 1.50)
        # Rear stock label backed by a board, visible through open shelf.
        C.plank(m,0,y+.11,-d*.35,w*.87,.07,.07,C.WARM,BOIS,.006)
    C.plank(m,0,h-.06,-d*.33,w*.94,.11,.08,C.DARK,BOIS,.012)
    sign_panel(m,w,h-.14,d,kind)
    if C.V%2:
        for x in (-w*.38,w*.38):m.poutre((x,.30,-d*.34),(x,h-.15,d*.36),.022,C.WARM,BOIS)
    else:
        C.plank(m,0,.15,-d*.34,w*.90,.12,.07,C.WARM,BOIS,.006)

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
    if typ not in ('atelier_banc_multiplaques','atelier_banc_tiroirs_actifs','atelier_etabli_bac_haut'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82;rich_legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_multiplaques':
        for j,x in enumerate((-w*.24,w*.24)):
            C.plank(m,x,y+.022,0,w*.45,.044,d*.75,C.WARM if j==0 else C.DARK,BOIS,.009)
            with m.repere(x,y+.045,0):readable_row(m,w*.38,0,0,1,C.V+7*j,1.72)
    elif typ=='atelier_banc_tiroirs_actifs':
        C.plank(m,0,y+.024,-d*.22,w*.84,.048,d*.46,C.WARM,BOIS,.01)
        readable_row(m,w*.73,y+.048,-d*.22,2,C.V+2,1.56)
        C.plank(m,0,y+.016,d*.24,w*.77,.032,d*.31,C.DARK,BOIS,.008)
        readable_row(m,w*.66,y+.032,d*.24,2,C.V+7,1.12)
    else:
        for x in (-w*.39,w*.39):C.plank(m,x,y+.14,-d*.28,.09,.28,.14,C.DARK,BOIS,.009)
        C.plank(m,0,y+.30,-d*.28,w*.86,.04,.22,C.WARM,BOIS,.008)
        readable_row(m,w*.73,y+.32,-d*.28,2,C.V+4,1.28)
        readable_row(m,w*.70,y,d*.18,2,C.V,1.56)
    # Deliberately alternating front bay drawer and panel, with actual hardware.
    for j,x in enumerate((-w*.26,w*.26)):
        C.plank(m,x,y-.22,d*.39,w*.40,.20,.10,C.DARK,BOIS,.010)
        C.plank(m,x,y-.22,d*.449,w*.37,.16,.017,C.WARM,BOIS,.006)
        if j==0:m.poutre((x-.055,y-.22,d*.460),(x+.055,y-.22,d*.460),.008,C.SEC,LAITON)
        else:m.boule((x,y-.22,d*.47),(.026,.017,.013),C.SEC,LAITON,10,5)
    C.plank(m,w*.30,y-.038,d*.50+.012,.21,.028,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.020,.17,.018,.004,C.IVORY,ÉTOFFE,.001)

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
