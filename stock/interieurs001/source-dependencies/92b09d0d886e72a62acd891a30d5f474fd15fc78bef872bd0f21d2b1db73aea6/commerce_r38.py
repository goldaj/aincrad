"""Wave38 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r37 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='threeceramicvessels':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,0,1):
            x=j*W*.27;rr=.026+.002*f;h=.035+.018*(j+1)+.004*f
            vessel(x,0,.020,[(0,rr*.7),(.012,rr),(h,rr*.75),(h+.005,rr*.76),(h+.005,rr*.62),(.013,rr*.54)],iv if j%2 else a,GRÈS)
            trim(x,.020+h,0,rr*.78,.004,.002,w,ÉMAIL)
    elif kind=='bookandpaperfolds':
        box(0,.01,0,W,.020,D,w)
        x=-W*.24;ww=W*.40
        box(x,.033,0,ww,.026,D*.8,iv,ÉTOFFE,.005);box(x,.050,0,ww*.96,.008,D*.84,w)
        for z in (-D*.22,D*.22):cord([(x-ww*.45,.055,z),(x,.058,z),(x+ww*.45,.055,z)],.002,a)
        x=W*.24
        for i in range(2+f):box(x,.023+i*.006,0,ww*(1-.025*i),.007,D*.75,iv if i%2 else w,ÉTOFFE,.002)
    elif kind=='linenandsoapcrate':
        C.crate(m,W*s,D*s,.054*s,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.37
            if j<0:
                for i in range(2+f):box(x,.058+i*.013,0,ww,.014,D*.68,iv,ÉTOFFE,.004)
            else:
                for i in range(n):
                    z=(i-(n-1)/2)*D*.63/n;box(x,.068,z,ww*.87,.022,D*.54/n,a,ÉMAIL,.006)
    elif kind=='mixedpastrycases':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f
            if j<0:
                for i in range(2+f):vessel(x,0,.051+i*.009,[(0,rr*.88),(.004,rr),(.010,rr*.88)],iv,ÉMAIL)
            else:
                ball(x,.073,0,rr,.022+.003*f,rr*.81,w,ÉMAIL)
                for i in range(n):q=tau*i/n;ball(x+rr*.45*cos(q),.096,rr*.45*sin(q),.004,.003,.004,a,ÉMAIL)
    elif kind=='woodenbrushcaddies':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.036+.003*f;h=.040+.005*f
            vessel(x,0,.020,[(0,rr*.72),(.013,rr*.86),(h,rr),(h+.004,rr),(h+.004,rr*.83),(.011,rr*.56)],d,BOIS)
            for i in range(2+f):
                xx=x-.010+.011*i;beam((xx,.034,0),(xx+.004,.020+h+.045,.012),.0032,w)
                ball(xx+.004,.020+h+.048,.012,.007,.013,.007,iv,ÉTOFFE)
    elif kind=='carvedornamenttray':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.003*f
            vessel(x,0,.020,[(0,rr*.83),(.007,rr),(.014,rr*.91)],d,BOIS)
            for i in range(n):
                q=tau*i/n;cord([(x,.034,0),(x+rr*.33*cos(q),.039,rr*.33*sin(q)),(x+rr*.70*cos(q),.034,rr*.70*sin(q))],.0025,a)
    elif kind=='fabricwrappedbottles':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.004*f;h=.082+.007*f
            vessel(x,0,.020,[(0,rr*.72),(.015,rr),(.052,rr*.86),(h,rr*.31),(h+.005,rr*.37)],iv,GRÈS)
            for i in range(3+f):trim(x,.036+i*.008,0,rr*.91,.006,.003,a,ÉTOFFE)
            cord([(x-rr*.43,.020+h*.85,0),(x,.023+h*.90,.014),(x+rr*.43,.020+h*.85,0)],.002,d)
    elif kind=='copperbowltrays':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.003*f;h=.035+.005*f
            vessel(x,0,.020,[(0,rr*.75),(.013,rr*.86),(h,rr),(h+.005,rr),(h+.005,rr*.85),(.010,rr*.59)],w,LAITON)
            for i in range(n):q=tau*i/n;ball(x+rr*.77*cos(q),.020+h*.74,rr*.77*sin(q),.003,.003,.003,d,LAITON)
            for xx in (-rr,rr):cord([(x+xx*.78,.020+h*.75,0),(x+xx*1.35,.020+h*.60,0),(x+xx*1.15,.020+h*.21,0)],.004,a,LAITON)
    elif kind=='solderlessdecorativehooks':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;rr=.014+.0013*f
            cord([(x,.026,-D*.27),(x,.026,-D*.04),(x+rr,.026,D*.08),(x,.026,D*.22),(x-rr,.026,D*.12)],.003,w,BOIS)
            box(x,.029,-D*.28,.016,.006,.019,d,BOIS,.003)
    elif kind=='tinycuttingboardsets':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40
            box(x,.034,0,ww,.025,D*.75,d,BOIS,.009)
            box(x,.049,-D*.29,ww*.48,.004,.019,a,BOIS,.002)
            for i in range(n):
                z=-D*.20+i*D*.40/(n-1);beam((x-ww*.36,.049,z),(x+ww*.36,.049,z),.0014,w,BOIS)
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
    if kind not in ('rich_highbay','rich_widebench','rich_stepside','rich_lattice','rich_counterarc','rich_splitfront'):
        return Old.rich_display(m,w,d,h,kind) if kind.startswith('rich_') else Display.new_display(Finish.display,m,w,d,h,kind)
    variant={'rich_highbay':0,'rich_widebench':1,'rich_stepside':2,'rich_lattice':3,'rich_counterarc':4,'rich_splitfront':5}[kind]
    base=.91;rich_legs(m,w,d,base-.12,variant%3)
    C.plank(m,0,base-.06,0,w,.12,d,C.WOOD,BOIS,.026)
    if variant in (0,3):
        for x in (-w*.43,w*.43):C.plank(m,x,.49,d*.28,.070,.57,.10,C.DARK,BOIS,.008)
        C.plank(m,0,.48,-d*.20,w*.87,.09,d*.47,C.WARM,BOIS,.012)
        readable_row(m,w*.75,.525,-d*.20,2,C.V+8,1.25)
    else:
        for x in (-w*.24,w*.24):
            C.plank(m,x,.49,d*.28,w*.42,.51,.10,C.DARK,BOIS,.012)
            C.plank(m,x,.49,d*.339,w*.37,.45,.018,C.WARM,BOIS,.008)
            m.poutre((x-.052,.55,d*.352),(x+.052,.55,d*.352),.008,C.SEC,LAITON)
    readable_row(m,w*.80,base,d*.19,2,C.V,1.75)
    if variant in (0,1,4):
        C.plank(m,0,base+.09,-d*.22,w*.87,.18,d*.42,C.WARM,BOIS,.014)
        readable_row(m,w*.74,base+.18,-d*.22,2,C.V+6,1.58)
    else:
        for j,x in enumerate((-w*.24,w*.24)):
            hh=.15+.11*((variant+j)%2)
            C.plank(m,x,base+hh*.50,-d*.21,w*.39,hh,d*.43,C.DARK,BOIS,.012)
            with m.repere(x,base+hh,-d*.21):readable_row(m,w*.32,0,0,1,C.V+5*j,1.44)
    for x in (-w*.43,w*.43):C.plank(m,x,base+.37,-d*.43,.075,.74,.075,C.DARK,BOIS,.009)
    C.plank(m,0,base+.59,-d*.43,w*.91,.24,.075,C.WARM,BOIS,.012)
    sign_panel(m,w,base+.59,d,kind)
    if variant in (0,2):
        for x in (-w*.37,w*.37):C.plank(m,x,base+.72,-d*.43,.070,.22,.075,C.WARM,BOIS,.008)
        C.plank(m,0,base+.80,-d*.43,w*.88,.06,.085,C.DARK,BOIS,.010)
    elif variant in (1,4):
        m.courbe([(-w*.44,base+.75,-d*.43),(-w*.26,base+.87,-d*.43),(0,base+.91,-d*.43),(w*.26,base+.87,-d*.43),(w*.44,base+.75,-d*.43)],.031,C.WARM,BOIS,8)
    else:
        for x in (-w*.28,w*.28):C.plank(m,x,base+.36,-d*.43,.04,.32,.07,C.DARK,BOIS,.004)
        C.plank(m,0,base+.75,-d*.43,w*.91,.08,.08,C.WARM,BOIS,.014)
    C.plank(m,0,.20,d*.29,w*.86,.06,.07,C.DARK,BOIS,.008)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_assemblages','atelier_table_exposition','atelier_comptoir_panneaux'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82;rich_legs(m,w,d,y-.11,C.V%3);C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_assemblages':
        C.plank(m,0,y+.024,-d*.17,w*.86,.048,d*.60,C.DARK,BOIS,.01)
        readable_row(m,w*.75,y+.048,-d*.17,2,C.V+2,1.58)
        for x in (-w*.27,w*.27):C.plank(m,x,y+.015,d*.22,w*.42,.03,d*.29,C.WARM,BOIS,.005)
        readable_row(m,w*.65,y+.03,d*.22,2,C.V,1.10)
    elif typ=='atelier_table_exposition':
        for j,x in enumerate((-w*.25,w*.25)):
            hh=.09+.10*j
            C.plank(m,x,y+hh/2,-d*.13,w*.44,hh,d*.58,C.WARM,BOIS,.01)
            with m.repere(x,y+hh,-d*.13):readable_row(m,w*.39,0,0,1,C.V+6*j,1.64)
        readable_row(m,w*.65,y,d*.25,2,C.V+2,1.18)
    else:
        for x in (-w*.37,w*.37):C.plank(m,x,y+.16,-d*.33,.070,.32,.075,C.DARK,BOIS,.006)
        C.plank(m,0,y+.32,-d*.28,w*.84,.04,.24,C.WARM,BOIS,.008)
        readable_row(m,w*.74,y+.34,-d*.28,2,C.V+7,1.26)
        readable_row(m,w*.70,y,d*.18,2,C.V,1.52)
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
