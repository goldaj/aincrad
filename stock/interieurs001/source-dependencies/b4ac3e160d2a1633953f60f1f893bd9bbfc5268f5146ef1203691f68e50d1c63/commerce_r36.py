"""Wave36 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r35 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='doublebowlservice':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.041+.005*f
            vessel(x,0,.020,[(0,rr*.70),(.012,rr*.84),(h,rr),(h+.005,rr),(h+.005,rr*.86),(.013,rr*.58)],iv,GRÈS)
            for i in range(n):q=tau*i/n;ball(x+rr*.46*cos(q),.039,rr*.46*sin(q),.009,.008,.010,w if j<0 else a,ÉMAIL)
        beam((-W*.42,.026,D*.39),(W*.40,.026,D*.39),.006,d,BOIS)
    elif kind=='miniatureritualchests':
        C.crate(m,W*s,D*s,.056*s,w)
        box(0,.065,-D*.26,W*.92,.014,D*.42,d)
        for j in (-1,1):
            x=j*W*.23;rr=.020+.003*f
            vessel(x,D*.16,.057,[(0,rr*.80),(.015,rr),( .029,rr*.68)],iv,GRÈS)
            ball(x,.091,D*.16,.008,.005,.008,a,BOIS)
        for x in (-W*.31,W*.31):box(x,.073,-D*.27,.015,.003,D*.35,a,LAITON,.001)
    elif kind=='worktextileframes':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.42,W*.42):box(x,.040,0,.018,.040,D*.82,d)
        for z in (-D*.39,D*.39):box(0,.040,z,W*.84,.040,.016,w)
        for i in range(n+4):
            x=(i-(n+3)/2)*W*.72/(n+3)
            cord([(x,.058,-D*.37),(x,.047,0),(x,.058,D*.37)],.0018,iv)
        C.plank(m,0,.043,0,W*.70,.016,D*.25,a,ÉTOFFE,.003)
    elif kind=='breadandbowlsets':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;rr=.036+.003*f
        ball(x,.042,0,rr,.022+.004*f,rr*.83,iv,ÉMAIL)
        x=W*.24;rr2=.033+.003*f;h=.035+.006*f
        vessel(x,0,.020,[(0,rr2*.70),(.010,rr2*.86),(h,rr2),(h+.004,rr2),(h+.004,rr2*.85),(.010,rr2*.6)],a,GRÈS)
        for i in range(n):q=tau*i/n;ball(x+rr2*.47*cos(q),.040,rr2*.47*sin(q),.007,.006,.008,iv,ÉMAIL)
    elif kind=='layeredrollboxes':
        C.crate(m,W*s,D*s,.054*s,w)
        for j in (-1,1):
            x=j*W*.24;rr=.021+.002*f
            beam((x,.056+rr,-D*.32),(x,.056+rr,D*.32),rr,iv,ÉTOFFE)
            for z in (-D*.21,D*.21):cord([(x+rr*1.03*cos(tau*i/12),.056+rr+rr*1.03*sin(tau*i/12),z)for i in range(13)],.002,a)
    elif kind=='seatedpotstands':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f;h=.048+.005*f
            for i in range(3):q=tau*i/3;beam((x+rr*.8*cos(q),.020,rr*.8*sin(q)),(x+rr*.6*cos(q),.020+h,rr*.6*sin(q)),.005,d)
            vessel(x,0,.020+h,[(0,rr*.75),(.005,rr),(.010,rr),(.010,rr*.76),(.004,rr*.72)],w,BOIS)
            vessel(x,0,.025+h,[(0,rr*.67),(.013,rr*.82),(.036,rr*.79)],iv,GRÈS)
    elif kind=='paintedtwinstones':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.74/n;rr=.014+.0017*f
            ball(x,.052+rr,0,rr,.85*rr,rr,iv,GRÈS)
            for i in range(4):q=tau*i/4;ball(x+rr*.65*cos(q),.052+rr*1.58,rr*.65*sin(q),.004,.003,.004,a,ÉMAIL)
    elif kind=='potteryutensilstands':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f;h=.046+.006*f
            vessel(x,0,.020,[(0,rr*.67),(.012,rr*.82),(h,rr),(h+.004,rr),(h+.004,rr*.85),(.012,rr*.6)],iv,GRÈS)
            for i in range(2+f):beam((x-.009+.010*i,.034,0),(x-.013+.012*i,.020+h+.035,.012),.0025,w,BOIS)
    elif kind=='lacedboxlids':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;h=.044+.008*f
            box(x,.020+h*.5,0,ww,h,D*.8,w,BOIS,.005)
            box(x,.020+h+.006,0,ww*.96,.012,D*.82,iv,ÉTOFFE,.003)
            for i in range(3+f):
                z=-D*.27+i*D*.50/(2+f);cord([(x-ww*.40,.020+h+.013,z),(x,.022+h+.013,z+.008),(x+ww*.40,.020+h+.013,z)],.0018,a)
    elif kind=='hangingtinytools':
        box(0,.01,0,W,.020,D,w)
        for x in (-W*.41,W*.41):box(x,.072,-D*.15,.018,.104,.018,d)
        beam((-W*.41,.117,-D*.15),(W*.41,.117,-D*.15),.005,w,BOIS)
        for j in range(n):
            x=(j-(n-1)/2)*W*.74/n
            cord([(x,.117,-D*.15),(x,.095,-D*.13)],.0018,a)
            beam((x,.095,-D*.13),(x,.039,-D*.13),.0035,w,BOIS)
            ball(x,.037,-D*.13,.007,.010,.006,iv,BOIS)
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
    if typ not in ('atelier_banc_avec_caissettes','atelier_table_marquages','atelier_etable_double_rail'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82;rich_legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_avec_caissettes':
        for j,x in enumerate((-w*.24,w*.24)):
            with m.repere(x,y,-d*.20):
                C.crate(m,w*.43,d*.48,.10,C.WARM);readable_row(m,w*.35,.060,0,1,C.V+7*j,1.52)
        readable_row(m,w*.67,y,d*.23,2,C.V+4,1.14)
    elif typ=='atelier_table_marquages':
        C.plank(m,0,y+.024,-d*.20,w*.87,.048,d*.53,C.WARM,BOIS,.01)
        for x in (-w*.29,w*.29):C.plank(m,x,y+.05,-d*.20,.026,.008,d*.46,C.DARK,BOIS,.003)
        readable_row(m,w*.72,y+.048,-d*.20,2,C.V+4,1.58)
        readable_row(m,w*.67,y,d*.22,2,C.V,1.22)
    else:
        for x in (-w*.40,w*.40):C.plank(m,x,y+.135,-d*.25,.085,.27,.12,C.DARK,BOIS,.009)
        for j,z in enumerate((-d*.36,-d*.18)):C.plank(m,0,y+.15+.09*j,z,w*.86,.04,.08,C.WARM,BOIS,.006)
        C.plank(m,0,y+.27,-d*.26,w*.84,.06,.22,C.DARK,BOIS,.008)
        readable_row(m,w*.74,y+.30,-d*.26,2,C.V+2,1.21)
        readable_row(m,w*.70,y,d*.20,2,C.V,1.5)
    for x in (-w*.26,w*.26):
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
