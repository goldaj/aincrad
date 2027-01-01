"""Wave34 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r33 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='breadandjamtray':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.038+.004*f
        ball(x,.042,0,rr,.022+.004*f,rr*.83,iv,ÉMAIL)
        for i in range(3+f):
            z=-.019+.010*i;cord([(x-.020,.054+.003*f,z),(x,.065+.003*f,z),(x+.020,.054+.003*f,z)],.0015,d,ÉMAIL)
        x=W*.25;rr=.034+.003*f;h=.055+.006*f
        vessel(x,0,.020,[(0,rr*.72),(.015,rr),(h,rr*.83),(h+.006,rr*.83)],a,GRÈS)
        vessel(x,0,.026+h,[(0,rr*.89),(.011,rr*.86)],w,BOIS)
        box(x,.042,rr*.98,.029,.019,.004,iv,ÉTOFFE,.001)
    elif kind=='writingdesksets':
        box(0,.01,0,W,.020,D,w)
        x=-W*.18;ww=W*.42
        box(x,.032,0,ww,.024,D*.83,iv,ÉTOFFE,.003)
        box(x,.048,0,ww*.96,.008,D*.84,w)
        for i in range(4+f):box(x,.053,-D*.28+i*.009,ww*.72,.002,.003,a,ÉTOFFE,.001)
        box(W*.28,.033,-D*.16,.046,.026,.057,d,BOIS,.005)
        beam((W*.28,.026,D*.02),(W*.28,.032,D*.38),.0035,w,BOIS)
        ball(W*.28,.049,-D*.16,.016,.005,.017,a,ÉMAIL)
    elif kind=='raisedembroideryframes':
        box(0,.01,0,W,.020,D,w)
        rr=r*1.14;h=.062+.008*f
        for x in (-rr*.72,rr*.72):beam((x,.020,-D*.19),(x,.020+h,0),.005,d)
        vessel(0,0,.020+h,[(0,rr*.89),(.004,rr*.89)],iv,ÉTOFFE)
        trim(0,.027+h,0,rr,.013,.004,w,BOIS)
        for i in range(n+1):
            q=tau*i/(n+1);cord([(0,.026+h,0),(rr*.40*cos(q),.028+h,rr*.40*sin(q)),(rr*.71*cos(q),.026+h,rr*.71*sin(q))],.002,a)
    elif kind=='largecheesetrays':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.036+.004*f;h=.028+.006*f
            vessel(x,0,.020,[(0,rr*.92),(.004,rr),(h,rr),(h+.004,rr*.92)],iv,ÉMAIL)
            trim(x,.020+h*.44,0,rr,.005,.002,d,ÉMAIL)
        beam((-W*.41,.029,D*.36),(W*.38,.029,D*.36),.005,w,BOIS)
    elif kind=='smallclothcrates':
        C.crate(m,W*s,D*s,.054*s,w)
        for j in (-1,1):
            x=j*W*.23;ww=W*.37
            for i in range(2+f):
                box(x,.058+i*.013,D*.04,ww,.014,D*.68,iv if i%2 else a,ÉTOFFE,.004)
            cord([(x-ww*.42,.072+(1+f)*.013,D*.10),(x,.075+(1+f)*.013,D*.10),(x+ww*.42,.072+(1+f)*.013,D*.10)],.002,d)
    elif kind=='bowlwithspatula':
        rr=r*1.24;h=.046+.006*f
        vessel(-W*.10,0,0,[(0,rr*.68),(.012,rr*.82),(h,rr),(h+.005,rr),(h+.005,rr*.86),(.014,rr*.59)],iv,GRÈS)
        for i in range(n):q=tau*i/n;ball(-W*.10+rr*.45*cos(q),.022,rr*.45*sin(q),.008,.006,.007,a,ÉMAIL)
        beam((W*.20,.015,-D*.27),(W*.23,.016,D*.25),.005,w,BOIS)
        ball(W*.23,.018,D*.34,.012,.008,.023,w,BOIS)
    elif kind=='wrappedpotsets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.003*f;h=.067+.005*f
            vessel(x,0,.020,[(0,rr*.7),(.016,rr),(h,rr*.75)],iv,GRÈS)
            trim(x,.020+h*.68,0,rr*.82,.008,.003,a,ÉTOFFE)
            cord([(x-rr*.82,.020+h*.68,0),(x,.025+h*.68,.03),(x+rr*.82,.020+h*.68,0)],.002,d)
    elif kind=='carvedstamptray':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;rr=.012+.0015*f
            vessel(x,-D*.10,.020,[(0,rr),(.008,rr),(.013,rr*.43),(.042,rr*.43),(.046,rr*.86)],w,BOIS)
            ball(x,.071,-D*.10,rr*.90,.007,rr*.90,d,BOIS)
            box(x,.025,D*.25,.020,.010,.030,iv,ÉTOFFE,.002)
    elif kind=='letterribbonstands':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.42,W*.42):box(x,.069,-D*.18,.020,.098,.019,d)
        beam((-W*.42,.112,-D*.18),(W*.42,.112,-D*.18),.005,w,BOIS)
        for j in range(n):
            x=(j-(n-1)/2)*W*.75/n;ww=W*.66/n
            cord([(x,.111,-D*.18),(x,.081,-D*.11)],.002,w)
            box(x,.056,-D*.11,ww,.049,.008,iv,ÉTOFFE,.003)
            box(x,.056,-D*.105,.008,.040,.003,a,ÉTOFFE,.001)
    elif kind=='stackedwovenmats':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.004*f
            for i in range(2+f):
                r2=rr*(1-.055*i);vessel(x,0,.020+i*.007,[(0,r2),(.008,r2)],iv if i%2 else w,ÉTOFFE)
            for i in range(3):trim(x,.020+(1+f)*.007+.008,0,rr*(.25+.28*i),.003,.002,a,ÉTOFFE)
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
    if typ not in ('atelier_grande_table_service','atelier_etabli_double_tab','atelier_comptoir_reception'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82;rich_legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_grande_table_service':
        C.plank(m,0,y+.024,-d*.17,w*.85,.048,d*.60,C.DARK,BOIS,.012)
        readable_row(m,w*.75,y+.048,-d*.17,2,C.V+1,1.56)
        # Separate service board and working piece at front.
        C.plank(m,0,y+.018,d*.26,w*.76,.036,d*.29,C.WARM,BOIS,.007)
        readable_row(m,w*.64,y+.036,d*.26,2,C.V+7,1.08)
    elif typ=='atelier_etabli_double_tab':
        for j,x in enumerate((-w*.24,w*.24)):
            hh=.10+.09*j
            C.plank(m,x,y+hh/2,-d*.19,w*.43,hh,d*.57,C.WARM,BOIS,.01)
            with m.repere(x,y+hh,-d*.19):readable_row(m,w*.30,0,0,1,C.V+7*j,1.64)
        readable_row(m,w*.69,y,d*.23,2,C.V+2,1.25)
    else:
        for x in (-w*.37,w*.37):C.plank(m,x,y+.155,-d*.32,.085,.31,.07,C.DARK,BOIS,.008)
        C.plank(m,0,y+.34,-d*.30,w*.86,.06,.24,C.WARM,BOIS,.01)
        readable_row(m,w*.73,y+.37,-d*.30,2,C.V+4,1.28)
        readable_row(m,w*.70,y,d*.14,2,C.V,1.56)
    # Workbench face detailing: two drawers/handles, no bare broad slab.
    for x in (-w*.27,w*.27):
        C.plank(m,x,y-.22,d*.41,w*.40,.18,.10,C.DARK,BOIS,.01)
        C.plank(m,x,y-.22,d*.470,w*.37,.15,.018,C.WARM,BOIS,.006)
        m.poutre((x-.055,y-.22,d*.481),(x+.055,y-.22,d*.481),.008,C.SEC,LAITON)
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
