"""Wave33 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r32 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='fullservicetrays':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.041+.005*f
            vessel(x,0,.020,[(0,rr*.70),(.007,rr*.82),(h,rr),(h+.005,rr),(h+.005,rr*.85),(.012,rr*.58)],iv,GRÈS)
            for i in range(n):q=tau*i/n;ball(x+rr*.45*cos(q),.038,rr*.45*sin(q),.010,.007,.010,a if i%2 else d,ÉMAIL)
        box(0,.030,-D*.40,W*.79,.020,.012,d)
    elif kind=='bookandinksets':
        box(0,.01,0,W,.020,D,w)
        x=-W*.20;ww=W*.47
        box(x,.033,0,ww,.026,D*.84,iv,ÉTOFFE,.005)
        box(x,.050,0,ww*.96,.008,D*.84,d)
        for i in range(3+f):box(x,.055,-D*.28+i*.009,ww*.72,.002,.003,a,ÉTOFFE,.001)
        rr=.027+.003*f;x=W*.27
        vessel(x,-D*.15,.020,[(0,rr*.74),(.012,rr),(.048+.004*f,rr*.8),(.052+.004*f,rr*.78)],a,GRÈS)
        beam((x,.025,D*.19),(x+.015,.035,D*.38),.0035,w,BOIS)
    elif kind=='weavingframes':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.42,W*.42):box(x,.045,0,.020,.050,D*.90,d)
        for z in (-D*.39,D*.39):box(0,.045,z,W*.84,.050,.020,w)
        for i in range(n+3):
            x=(i-(n+2)/2)*W*.73/(n+2)
            cord([(x,.067,-D*.37),(x,.055,0),(x,.067,D*.37)],.0018,iv)
        for i in range(3+f):
            z=-D*.28+i*D*.50/(2+f)
            cord([(-W*.39,.062,z),(-W*.15,.057,z),(W*.15,.063,z),(W*.39,.062,z)],.002,a)
    elif kind=='smallteaassemblies':
        rr=r*1.12;h=.072+.007*f
        vessel(-W*.13,0,0,[(0,rr*.72),(.025,rr),(h*.77,rr*.91),(h,rr*.65),(h+.005,rr*.68)],iv,GRÈS)
        vessel(-W*.13,0,h+.005,[(0,rr*.70),(.011,rr*.58),(.018,rr*.16)],a,GRÈS)
        cord([(-W*.13-rr*.82,h*.63,0),(-W*.13-rr*1.25,h*.51,0),(-W*.13-rr*.82,h*.25,0)],.005,w,GRÈS)
        cord([(-W*.13+rr*.83,h*.36,0),(-W*.13+rr*1.25,h*.57,0),(-W*.13+rr*1.48,h*.88,0)],.009,iv,GRÈS)
        rr2=.023+.002*f;x=W*.34
        vessel(x,0,0,[(0,rr2*.72),(.027,rr2),(.031,rr2),(.031,rr2*.82),(.008,rr2*.53)],w,GRÈS)
    elif kind=='smallbakersboards':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.036+.003*f
            ball(x,.042,0,rr,.022+.004*f,rr*.83,iv,ÉMAIL)
            for i in range(3+f):
                z=-.019+.010*i;cord([(x-.020,.054+.003*f,z),(x,.065+.003*f,z),(x+.020,.054+.003*f,z)],.0015,d,ÉMAIL)
        beam((W*.47,.029,-D*.35),(W*.47,.029,D*.25),.005,d,BOIS)
    elif kind=='scentandlinen':
        box(0,.01,0,W,.020,D,w)
        x=-W*.25;ww=W*.39
        for i in range(2+f):box(x,.020+.008+i*.013,0,ww,.014,D*.80,iv if i%2 else a,ÉTOFFE,.005)
        x=W*.22;rr=.033+.003*f
        vessel(x,-D*.08,.020,[(0,rr*.71),(.020,rr),(.065+.006*f,rr*.63),(.071+.006*f,rr*.56)],w,GRÈS)
        cord([(x-rr*.55,.020+.066+.006*f,-D*.08),(x,.020+.072+.006*f,-D*.08),(x+rr*.55,.020+.066+.006*f,-D*.08)],.002,d)
    elif kind=='carpenterstoolsimple':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24
            beam((x,.031,-D*.32),(x,.031,D*.32),.008,d,BOIS)
            box(x,.040,D*.15,.024,.016,.047,iv,BOIS,.004)
        box(0,.037,0,.050,.029,D*.66,a,BOIS,.007)
        box(0,.055,0,.025,.008,D*.55,w,BOIS,.003)
    elif kind=='ceramicdecortrays':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.25;ww=W*.42
            box(x,.034,0,ww,.028,D*.85,iv,GRÈS,.005)
            for i in range(3+f):
                zz=-D*.30+i*D*.60/(2+f);cord([(x-ww*.32,.049,zz),(x,.050,zz+.006),(x+ww*.32,.049,zz)],.002,a,ÉMAIL)
            for zz in (-D*.37,D*.37):box(x,.049,zz,ww*.86,.003,.006,d,ÉMAIL,.001)
    elif kind=='hangingtagforms':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.40,W*.40):box(x,.071,-D*.15,.018,.102,.016,d)
        beam((-W*.40,.116,-D*.15),(W*.40,.116,-D*.15),.005,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.7/n;ww=W*.61/n
            cord([(x,.116,-D*.15),(x,.089,-D*.12)],.0018,w)
            box(x,.065,-D*.12,ww,.048,.009,iv,BOIS,.003)
            box(x,.066,-D*.112,ww*.62,.018,.004,a,ÉTOFFE,.001)
    elif kind=='fittedcutlerytrays':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n
            beam((x,.060,-D*.33),(x,.060,D*.18),.004,w)
            ball(x,.060,D*.25,.009,.006,.020,iv,BOIS)
        for x in (-W*.35,W*.35):box(x,.059,0,.009,.020,D*.70,d)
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
    variant={'rich_arc':0,'rich_bays':1,'rich_dual':2,'rich_steps':3,'rich_panel':4,'rich_center':5}[kind]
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
    # Architectural element is attached to rear solid board. Signs and frame vary by display family.
    for x in (-w*.43,w*.43):C.plank(m,x,base+.42,-d*.43,.068,.84,.070,C.DARK,BOIS,.01)
    C.plank(m,0,base+.65,-d*.43,w*.91,.25,.070,C.WOOD,BOIS,.012)
    sign_panel(m,w,base+.66,d,kind)
    if variant in (0,3):
        m.courbe([(-w*.43,base+.82,-d*.43),(-w*.25,base+1.00,-d*.43),(0,base+1.06,-d*.43),(w*.25,base+1.00,-d*.43),(w*.43,base+.82,-d*.43)],.032,C.WARM,BOIS,8)
    elif variant in (1,4):
        for x in (-w*.36,w*.36):C.plank(m,x,base+.84,-d*.43,.06,.15,.07,C.WARM,BOIS,.008)
    else:C.plank(m,0,base+.87,-d*.43,w*.92,.11,.075,C.WARM,BOIS,.014)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_grand_trieur','atelier_etabli_actif','atelier_grand_bac'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    rich_legs(m,w,d,y-.11,C.V%3);C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    # Countertop division and work pieces placed at actual y support. Three distinct functional layouts.
    if typ=='atelier_grand_trieur':
        for x in (-w*.26,w*.26):
            with m.repere(x,y,-d*.17):
                C.crate(m,w*.44,d*.52,.12,C.WARM);readable_row(m,w*.36,.061,0,1,C.V+int(x*10),1.48)
        readable_row(m,w*.64,y,d*.23,2,C.V+6,1.12)
    elif typ=='atelier_etabli_actif':
        C.plank(m,-w*.22,y+.020,-d*.07,w*.49,.04,d*.62,C.DARK,BOIS,.01)
        with m.repere(-w*.22,y+.040,-d*.07):readable_row(m,w*.40,0,0,1,C.V,1.80)
        with m.repere(w*.23,y,0):readable_row(m,w*.40,0,0,1,C.V+4,1.55)
        C.plank(m,0,y+.02,-d*.42,w*.78,.040,.065,C.WARM,BOIS,.005)
    else:
        C.plank(m,0,y+.12,-d*.24,w*.88,.24,.11,C.DARK,BOIS,.01)
        C.plank(m,0,y+.26,-d*.24,w*.84,.040,.245,C.WARM,BOIS,.01)
        readable_row(m,w*.73,y+.28,-d*.24,2,C.V+4,1.20)
        readable_row(m,w*.74,y,d*.18,2,C.V,1.55)
    # Purposeful front plaque + tool at workbench edge, visibly placed on actual top.
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)
    # A joined tool rack at rear edge rather than a loose token on open floor.
    for x in (-w*.42,w*.42):C.plank(m,x,y+.095,-d*.41,.05,.19,.05,C.DARK,BOIS,.006)
    C.plank(m,0,y+.19,-d*.41,w*.88,.05,.06,C.WARM,BOIS,.007)
    for x in (-w*.28,w*.28):m.poutre((x,y+.19,-d*.38),(x,y+.19,-d*.29),.005,C.SEC,LAITON)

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
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app;Finish.private_top=priv
