"""Wave20 original prop families and new low display furniture silhouettes.
All placement, collision boxes and route guards continue through pinned native tronc.
"""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r19 as Old, commerce_r17 as Trim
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
    if kind=='tieredbowls':
        for j in range(2+f):
            rr=.046+.003*f-.003*j;y=.029*j
            vessel(0,0,y,[(0,rr*.55),(.006,rr*.68),(.028,rr),(.032,rr),(.032,rr*.87),(.008,rr*.56)],iv if j%2 else w,GRÈS)
            trim(0,y+.031,0,rr+.001,.005,.002,a,ÉMAIL)
    elif kind=='threadcases':
        C.crate(m,W*s,D*s,.057*s,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n
            box(x,.064,0,.022,.024,D*.69,iv if j%2 else a,ÉTOFFE,.006)
            for q in range(3):box(x,.077,-.027+.027*q,.018,.002,.003,d,ÉTOFFE,.001)
    elif kind=='corktrays':
        C.crate(m,W*s,D*s,.050*s,w)
        for j in range(n+2):
            x=(j%3-1)*W*.26;z=(j//3-.5)*D*.37
            vessel(x,z,.050,[(0,.013),(.022+.003*f,.015),(.026+.003*f,.014)],w,BOIS)
            trim(x,.063+.001*f,z,.0155,.003,.002,a)
    elif kind=='brushsets':
        box(0,.01,0,W,.020,D,w)
        for j in range(2+f):
            x=(j-(1+f)/2)*W*.78/(2+f)
            beam((x,.025,-D*.40),(x,.029,D*.14),.005,w)
            box(x,.030,D*.20,.015,.017,.024,d)
            for i in range(4+f):
                z=D*.22+i*.009;beam((x,.030,z),(x+.003,.030,z+.011),.0025,iv)
            box(x,.036,-D*.18,.012,.003,.019,a,ÉTOFFE,.001)
    elif kind=='claspbundles':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.42;h=.041+.013*f
            box(x,.020+h/2,0,ww,h,D*.82,iv,ÉTOFFE,.008)
            cord([(x,.021,-D*.37),(x,.021+h,-D*.37),(x,.024+h,D*.37),(x,.021,D*.37)],.003,w)
            trim(x,.026+h,0,.012+.002*f,.004,.003,a,LAITON)
    elif kind=='measuringjugs':
        rr=r*1.25;h=.095+.016*f
        vessel(0,0,0,[(0,rr*.70),(.015,rr*.84),(.055,rr),(h,rr*.88),(h+.007,rr*.88),(h+.007,rr*.80),(.017,rr*.60)],iv,GRÈS)
        cord([(rr*.84,.03,0),(rr*1.34,.043,0),(rr*1.33,h*.78,0),(rr*.86,h-.004,0)],.006,w,GRÈS)
        for i in range(n+1):box(0,.035+i*(h-.04)/n,rr*.99,.024,.003,.004,a,ÉMAIL,.001)
    elif kind=='bookcorners':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            y=.025+j*.012;box(0,y,0,W*.82-j*.004,.011,D*.76,iv if j%2 else d,ÉTOFFE,.002)
        y=.027+n*.012;box(0,y,0,W*.89,.009,D*.83,w,BOIS,.003)
        for x in (-W*.37,W*.37):
            for z in (-D*.32,D*.32):box(x,y+.008,z,.023,.004,.022,a,LAITON,.002)
    elif kind=='spoonrest':
        vessel(0,0,0,[(0,.066+.004*f),(.009,.074+.004*f),(.022,.082+.004*f),(.026,.082+.004*f),(.026,.071+.004*f),(.010,.060+.004*f)],iv,GRÈS)
        for j in (-1,1):
            x=j*.029;beam((x,.024,-.062),(x,.031,.024),.005,d)
            ball(x,.034,.045,.014,.006,.020,w,BOIS)
        trim(0,.024,0,.082+.004*f,.004,.002,a,ÉMAIL)
    elif kind=='scentpouches':
        box(0,.010,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.083+.009*f
            vessel(x,0,.020,[(0,rr*.75),(.029,rr),(.058,rr*.86),(h,rr*.38),(h+.012,rr*.54)],iv,ÉTOFFE)
            trim(x,.020+h,0,rr*.43,.005,.002,a)
            box(x,.061,rr*.94,.032,.018,.004,w,ÉTOFFE,.001)
    elif kind=='potrests':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.035+.003*f
            trim(x,.038,0,rr,.036,.009,d,BOIS)
            for q in range(n):
                angle=tau*q/n;beam((x+rr*.72*cos(angle),.020,rr*.72*sin(angle)),(x+rr*.72*cos(angle),.050,rr*.72*sin(angle)),.003,w)
            trim(x,.055,0,rr+.002,.005,.003,a,BOIS)
    else:return Old.stock(m,k,s)

def new_display(original,m,w,d,h,kind):
    if kind not in ('gradins_lateraux','etable_paniers','baies_basses'):return original(m,w,d,h,kind)
    # Distinct primary forms, same real AABB/footing preflight and stock function.
    C.legs(m,w,d,h-.11,C.V%3)
    C.plank(m,0,h-.055,0,w,.11,d,C.WOOD,BOIS,.027)
    if kind=='gradins_lateraux':
        # Central lower display, two elevated end blocks, open clear view.
        for x in (-w*.32,w*.32):
            C.plank(m,x,h+.095,-d*.03,w*.28,.19,d*.75,C.WARM,BOIS,.022)
            C.plank(m,x,h+.012,d*.33,w*.25,.025,.02,C.DARK,BOIS,.003)
            with m.repere(x,h+.19,-d*.03):C.stock_row(m,w*.22,.001,0,2,C.V+int(x*10),.73)
        C.stock_row(m,w*.28,h+.001,d*.16,2,C.V,.75)
    elif kind=='etable_paniers':
        # Low three compartments with open fronts and differing heights.
        for x,y in ((-w*.31,.11),(0,.065),(w*.31,.10)):
            with m.repere(x,h,0):
                C.crate(m,w*.28,d*.81,y,C.WARM); C.stock_row(m,w*.23,.058,.01,2,C.V+int(x*10),.76)
        C.plank(m,0,h-.075,d*.51,w*.81,.02,.02,C.DARK,BOIS,.003)
    else:
        # Open back shelf on paired uprights, accessible front two rows.
        for x in (-w*.43,w*.43):
            C.plank(m,x,h+.23,-d*.30,.075,.46,.075,C.DARK,BOIS,.014)
        C.plank(m,0,h+.43,-d*.23,w*.88,.06,d*.45,C.WARM,BOIS,.012)
        for x in (-w*.40,w*.40):C.plank(m,x,h+.12,-d*.22,.052,.25,.06,C.WOOD,BOIS,.008)
        C.stock_row(m,w*.79,h+.001,d*.12,4,C.V,.75)
        C.stock_row(m,w*.78,h+.462,-d*.22,4,C.V+7,.68)
    for x in (-w*.25,w*.25):
        C.plank(m,x,h-.056,d*.50+.008,.26,.04,.016,C.DARK,BOIS,.004)
        C.plank(m,x,h-.056,d*.50+.018,.2,.027,.005,C.IVORY,ÉTOFFE,.002)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:new_display(disp,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp
