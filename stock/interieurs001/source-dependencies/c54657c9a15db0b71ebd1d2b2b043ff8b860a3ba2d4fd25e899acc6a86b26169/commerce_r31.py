"""Wave31 original props and distinct workshop stations; no gameplay or external assets."""
from math import tau,pi,sin,cos
import commerce_v1 as C, commerce_v6 as V6, commerce_finish_r1 as Finish, commerce_r30 as Old, commerce_r23 as Display, commerce_r17 as Trim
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
    if kind=='ceramicteacups':
        for j in (-1,1):
            x=j*W*.24;rr=.038+.004*f;h=.044+.006*f
            vessel(x,0,0,[(0,rr*.84),(.005,rr*.95),(.009,rr*.83)],w,GRÈS)
            rr2=rr*.69
            vessel(x,0,.009,[(0,rr2*.60),(.012,rr2*.80),(h,rr2),(h+.005,rr2),(h+.005,rr2*.84),(.011,rr2*.50)],iv,GRÈS)
            cord([(x+rr2*.83,.009+h*.77,0),(x+rr2*1.35,.009+h*.65,0),(x+rr2*1.30,.009+h*.25,0),(x+rr2*.80,.009+h*.19,0)],.004,a,GRÈS)
    elif kind=='bookpageweights':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40
            box(x,.031,0,ww,.021,D*.79,iv,ÉTOFFE,.004)
            box(x,.044,0,ww*.88,.005,D*.72,d,ÉTOFFE,.001)
            for i in range(3+f):box(x,.047,-D*.23+i*.010,ww*.75,.002,.003,a,ÉTOFFE,.001)
            ball(x,.054,-D*.20,.012,.008,.015,w,GRÈS)
    elif kind=='wovenfruitcups':
        for j in (-1,1):
            x=j*W*.24;rr=.039+.003*f
            vessel(x,0,0,[(0,rr*.67),(.014,rr*.81),(.029,rr),( .034,rr)],w,ÉTOFFE)
            for i in range(n):q=tau*i/n;ball(x+rr*.45*cos(q),.028,rr*.45*sin(q),.013,.018,.012,a if i%2 else iv,ÉMAIL)
            trim(x,.034,0,rr,.006,.003,d,ÉTOFFE)
    elif kind=='linenribbonbows':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.022+.003*f
            for sign in (-1,1):
                pts=[(x+sign*rr*(1-cos(tau*k/16)),.027+.009*sin(tau*k/16),.010*sin(tau*k/16))for k in range(17)]
                cord(pts,.004,a)
            ball(x,.028,0,.009,.006,.009,d,ÉTOFFE)
            beam((x,.025,0),(x-.014,.023,D*.30),.0035,iv,ÉTOFFE)
            beam((x,.026,0),(x+.014,.023,D*.29),.0035,w,ÉTOFFE)
    elif kind=='smalljamjars':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;rr=.034+.003*f;h=.066+.008*f
            vessel(x,0,.020,[(0,rr*.75),(.016,rr),(h,rr*.84),(h+.004,rr*.84)],a,GRÈS)
            vessel(x,0,.020+h+.004,[(0,rr*.93),(.010,rr*.93),(.014,rr*.76)],iv,BOIS)
            box(x,.020+h*.51,rr*.98,.045,.024,.004,iv,ÉTOFFE,.001)
            box(x,.020+h*.53,rr*1.04,.031,.004,.002,d,ÉTOFFE,.001)
    elif kind=='carvedblockstands':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;ww=W*.63/n;h=.042+.007*f
            box(x,.020+h*.5,0,ww,h,D*.50,d)
            box(x,.020+h+.005,0,ww*.94,.010,D*.66,w)
            for i in range(3):q=tau*i/3;ball(x+ww*.25*cos(q),.020+h+.011,D*.21*sin(q),.003,.002,.003,a,BOIS)
    elif kind=='laceedgecloths':
        box(0,.01,0,W,.020,D,w)
        for j in (-1,1):
            x=j*W*.24;ww=W*.40;dd=D*.80
            box(x,.032,0,ww,.024,dd,iv,ÉTOFFE,.006)
            for k in range(n+2):
                xx=x+(k-(n+1)/2)*ww*.82/(n+1)
                cord([(xx-.006,.039,dd*.48),(xx,.032,dd*.58),(xx+.006,.039,dd*.48)],.0018,a)
            box(x,.046,0,ww*.67,.004,dd*.57,d,ÉTOFFE,.001)
    elif kind=='doublehandledjugs':
        rr=r*1.30;h=.084+.008*f
        vessel(0,0,0,[(0,rr*.70),(.020,rr),(.056,rr*.85),(h,rr*.52),(h+.005,rr*.63),(h+.005,rr*.48),(.055,rr*.62),(.012,rr*.55)],iv,GRÈS)
        for j in (-1,1):cord([(j*rr*.62,h*.81,0),(j*rr*1.15,h*.68,0),(j*rr*1.22,h*.29,0),(j*rr*.86,h*.18,0)],.006,w,GRÈS)
        trim(0,.055,0,rr*.86,.005,.002,a,ÉMAIL)
    elif kind=='smallcofferlids':
        for j in (-1,1):
            x=j*W*.24;ww=W*.43
            with m.repere(x*s,0,0):C.crate(m,ww*s,D*s,.057*s,w)
            box(x,.063,-D*.26,ww*.95,.014,D*.43,d)
            for zz in (-D*.41,-D*.12):box(x,.072,zz,ww*.83,.003,.008,a,BOIS,.001)
            for i in range(2+f):ball(x,.063,.023*(i-(1+f)/2),.010,.007,.010,iv,ÉTOFFE)
    elif kind=='decorativewoodflowers':
        box(0,.01,0,W,.020,D,w)
        for j in range(n):
            x=(j-(n-1)/2)*W*.73/n;h=.040+.005*f
            beam((x,.022,0),(x,.022+h,0),.0025,d,BOIS)
            for i in range(4+f):q=tau*i/(4+f);ball(x+.009*cos(q),.024+h,.009*sin(q),.009,.003,.009,a,BOIS)
            ball(x,.029+h,0,.006,.003,.006,w,BOIS)
    else:return Old.stock(m,k,s)

def apparatus(original,m,w,d,h,typ):
    if typ not in ('atelier_banc_porteplateaux','atelier_table_rallonge','atelier_table_relevee'):return Old.apparatus(original,m,w,d,h,typ)
    y=.82
    C.legs(m,w,d,y-.11,C.V%3)
    C.plank(m,0,y-.055,0,w,.11,d,C.WOOD,BOIS,.025)
    if typ=='atelier_banc_porteplateaux':
        for x in (-w*.38,w*.38):C.plank(m,x,y+.135,-d*.23,.085,.27,.12,C.DARK,BOIS,.011)
        for yy in (.075,.25):C.plank(m,0,y+yy,-d*.24,w*.82,.030,.24,C.WARM,BOIS,.008)
        C.stock_row(m,w*.65,y+.266,-d*.24,3,C.V,.65)
        C.stock_row(m,w*.58,y+.001,d*.20,2,C.V+3,.72)
    elif typ=='atelier_table_rallonge':
        for x in (-w*.26,w*.26):
            C.plank(m,x,y+.022,0,w*.45,.044,d*.82,C.WARM,BOIS,.009)
            with m.repere(x,y+.045,0):C.stock_row(m,w*.39,.001,0,2,C.V+int(x*10),.69)
        C.plank(m,0,y+.016,d*.43,w*.80,.032,.05,C.DARK,BOIS,.006)
    else:
        C.plank(m,0,y+.10,-d*.24,w*.84,.20,.10,C.DARK,BOIS,.011)
        C.plank(m,0,y+.23,-d*.24,w*.84,.06,.25,C.WARM,BOIS,.010)
        C.stock_row(m,w*.65,y+.261,-d*.24,3,C.V+4,.72)
        C.stock_row(m,w*.62,y+.001,d*.22,2,C.V,.73)
    C.plank(m,w*.30,y-.038,d*.50+.004,.23,.034,.012,C.DARK,BOIS,.003)
    C.plank(m,w*.30,y-.038,d*.50+.012,.18,.022,.004,C.IVORY,ÉTOFFE,.001)

def construire(row,profile,cle=None):
    old=V6.stock_v6;disp=Finish.display;app=Finish.apparatus;V6.stock_v6=stock
    Finish.display=lambda m,w,d,h,kind:Display.new_display(disp,m,w,d,h,kind)
    Finish.apparatus=lambda m,w,d,h,kind:apparatus(app,m,w,d,h,kind)
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old;Finish.display=disp;Finish.apparatus=app
