"""Recovered commerce production family, new recipe after executor loss.
Shape+form+variant are explicit original catalog properties, not asset copies.
"""
from math import tau,pi,sin,cos
import commerce_v1 as C,commerce_v6 as V6,commerce_finish_r1 as Finish
from profils import tour
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,VITRE,CHAUX

def stock(m,k,s=1.):
    p=C.P;kind=p['shape'];f=p['form'];c=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK)[(k+C.V)%5];iv=C.IVORY;dw=C.DARK;wm=C.WARM
    def box(x,y,z,w,h,d,col,mat=BOIS,b=.014):C.plank(m,x*s,y*s,z*s,w*s,h*s,d*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(a,b,r,col,mat=BOIS):m.poutre(tuple(q*s for q in a),tuple(q*s for q in b),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,7)
    def ring(x,y,z,r,th,col,mat=BOIS):m.couronne(x*s,y*s,z*s,r*s,th*s,col,mat,16)
    def turned(x,z,y,pts,col,mat=ÉMAIL):tour(m,(x*s,y*s,z*s),[(a*s,b*s)for a,b in pts],col,mat,16+2*(f%4),boucher=True)
    n=2+f%4; width=.20+.014*(f%5);dep=.13+.016*(f%4);height=.12+.025*(f%5)
    if kind=='folios':
        box(0,.018,0,width,.036,dep,dw,ÉTOFFE,.007)
        for i in range(n):box(0,.042+i*.013,.002*i,width-.015-i*.006,.011,dep-.012,iv,ÉTOFFE,.002)
        box(0,.049+n*.013,0,width,.012,dep,c,ÉTOFFE,.004)
        for j in range(2+f%3):x=(j-(1+f%3)/2)*.037;box(x,.058+n*.013,dep*.18,.022,.005,.028,wm,ÉTOFFE,.001)
        if f%2:cord([(-width*.45,.058+n*.013,-dep*.30),(0,.065+n*.013,-dep*.30),(width*.45,.058+n*.013,-dep*.30)],.003,dw)
    elif kind=='boxes':
        C.crate(m,width*s,dep*s,height*.45*s,wm)
        for i in range(n):x=(i-(n-1)/2)*width*.72/n;box(x,height*.45+.020,0,width*.57/n,.036,dep*.72,iv if i%2 else c,ÉTOFFE,.005);ball(x,height*.45+.042,dep*.22,.009,.006,.009,dw,LAITON)
        if f%2:box(0,height*.45+.062,-dep*.32,width,.02,.026,dw);cord([(-width*.3,height*.45+.077,-dep*.32),(0,height*.45+.11,-dep*.32),(width*.3,height*.45+.077,-dep*.32)],.005,wm)
    elif kind=='boards':
        box(0,.019,0,width,.038,dep,wm)
        for x in (-width*.36,width*.36):beam((x,.037,-dep*.33),(x,height+.09,dep*.09),.009,dw)
        box(0,height*.68+.055,dep*.10,width*.9,height*.92,.018,c,BOIS,.005);box(0,height*.68+.055,dep*.10+.012,width*.76,height*.79,.004,iv,ÉTOFFE,.001)
        for j in range(n):box(0,.055+height*.31+j*height*.35/max(1,n-1),dep*.10+.016,width*.54,.004,.003,dw,ÉTOFFE,.001)
        for x in (-width*.38,width*.38):ball(x,height*1.10+.055,dep*.10+.016,.008,.007,.004,wm,LAITON)
    elif kind=='holders':
        box(0,.020,0,width,.04,dep,wm)
        for x in (-width*.42,width*.42):beam((x,.04,-dep*.26),(x,height+.06,-dep*.26),.011,dw)
        beam((-width*.43,height+.05,-dep*.26),(width*.43,height+.05,-dep*.26),.010,wm)
        for j in range(n):
            x=(j-(n-1)/2)*width*.80/n;ring(x,height+.014,-dep*.26,.013,.003,c,LAITON);beam((x,height+.004,-dep*.26),(x,.085,0),.003,dw,ÉTOFFE);ball(x,.066,0,width*.27/n,.035+.005*f,dep*.14,c if j%2 else iv,ÉMAIL)
    elif kind=='cloth':
        box(0,.013,0,width,.026,dep,wm)
        for j in range(n):box(0,.032+j*.026,.003*j,width-.009*j,.024,dep-.006*j,c if j%2 else iv,ÉTOFFE,.006)
        for x in (-width*.31,width*.31):cord([(x,.030,-dep*.43),(x,.040+n*.026,-dep*.42),(x,.046+n*.026,dep*.43),(x,.027,dep*.43)],.004,dw)
        if f%2:box(0,.040+n*.026,0,.038,.006,dep*.82,wm,ÉTOFFE,.002)
    elif kind=='loops':
        box(0,.014,0,width,.028,dep,wm)
        for j in range(n):
            x=(j-(n-1)/2)*width*.75/n;r=width*.32/n;cord([(x+r*cos(tau*q/24),.040+.004*sin(tau*q/24),dep*.38*sin(tau*q/24))for q in range(25)],.007+.001*(f%3),c if j%2 else dw)
            ring(x,.048,dep*.37,.012,.003,wm,LAITON)
    elif kind=='pots':
        r=.055+.005*(f%4);turned(0,0,0,[(0,r*.78),(.025,r),(.085+f*.006,r*1.10),(height,r*.83),(height+.006,r*.76),(height+.006,r*.62),(.023,r*.57)],c)
        ring(0,height*.55,0,r*1.04,.005,wm,ÉMAIL)
        if f%2:cord([(r*.80,.045,0),(r*1.65,.085,0),(r*1.47,height*.77,0),(r*.85,height*.9,0)],.008,dw,BOIS)
    elif kind=='trays':
        C.crate(m,width*s,dep*s,.06*s,wm)
        for j in range(n+2):
            x=(j%3-1)*width*.27;z=(j//3-.5)*dep*.39;ball(x,.078+(j%2)*.006,z,.020+.001*f,.014+.001*(f%3),.019,c if j%2 else iv,ÉMAIL);ball(x,.095+(j%2)*.006,z,.006,.004,.006,dw,ÉMAIL)
        if f%2:beam((-width*.42,.067,dep*.44),(width*.42,.067,dep*.44),.007,c)
    elif kind=='food':
        C.plate(m,iv,k,s,True)
        for j in range(n+1):
            a=tau*j/(n+1);r=.055+.006*(f%3);x=r*cos(a);z=r*sin(a)
            if f%3==0:box(x,.084,z,.033,.025,.033,c if j%2 else wm,ÉMAIL,.007)
            elif f%3==1:ball(x,.086,z,.026,.023,.023,'c29b69' if j%2 else c,ÉMAIL)
            else:ball(x,.080,z,.021,.015,.025,'788952' if j%2 else c,ÉMAIL)
            ball(x,.107,z,.006,.004,.006,iv,ÉMAIL)
    elif kind=='vases':
        r=.061+.005*(f%3);turned(0,0,0,[(0,r*.62),(.035,r),(.10,r*.95),(height,r*.50),(height+.013,r*.56),(height+.013,r*.43),(.025,r*.49)],c)
        for j in range(n):a=tau*j/n;hh=height+.075+j*.012;beam((0,height-.02,0),(r*.7*cos(a),hh,r*.7*sin(a)),.003,dw,ÉTOFFE);ball(r*.7*cos(a),hh,r*.7*sin(a),.014,.021,.013,iv if j%2 else c,ÉTOFFE)
    elif kind=='miniatures':
        box(0,.017,0,width,.034,dep,wm)
        for x in (-width*.35,width*.35):beam((x,.035,-dep*.35),(x,height+.05,dep*.1),.012,dw)
        for j in range(n):box(0,.055+j*height/n,dep*.13,width*.83,.021,.036,colorsafe(c,wm,j),BOIS,.004)
        beam((-width*.39,height+.045,dep*.1),(width*.39,height+.045,dep*.1),.009,wm)
    elif kind=='tokens':
        box(0,.017,0,width,.034,dep,wm)
        for j in range(n+3):x=(j%3-1)*width*.27;z=(j//3-1)*dep*.29;ball(x,.056,z,.017+.002*(f%3),.013,.018,c if j%2 else dw,GRÈS);ball(x,.069,z,.006,.004,.006,iv,ÉMAIL)
    elif kind=='bottles':
        for j in (-1,1):
            x=j*width*.26;r=.040+.003*(f%3);turned(x,0,0,[(0,r*.8),(.025,r),(.09,r),(height,r*.43),(height+.018,r*.44)],c if j<0 else iv,VITRE if f%2 else ÉMAIL)
            box(x,height+.027,0,r*.90,.022,r*.85,wm,BOIS,.005);box(x,.077,r+.002,r*.95,.025,.004,iv,ÉTOFFE,.001)
    elif kind=='tools':
        box(0,.015,0,width,.030,dep,wm)
        for j in range(n):x=(j-(n-1)/2)*width*.78/n;beam((x,.038,-dep*.43),(x,.043,dep*.16),.005+.001*(f%3),dw,BOIS);ball(x,.048,dep*.32,.014,.010,.025,c,FER if f%2 else BOIS)
        if f%3==0:box(0,.058,-dep*.29,width*.88,.013,.023,iv,ÉTOFFE,.003)
    elif kind=='baskets':
        r=.082+.005*(f%4);turned(0,0,0,[(0,r*.72),(.025,r),(.10,r*1.12),(.105,r*1.12),(.105,r*.98),(.018,r*.65)],wm,BOIS)
        for i in range(2+f%3):ring(0,.030+i*.023,0,r*(1+.03*i),.004,c,ÉTOFFE)
        for j in range(n):a=tau*j/n;ball(.055*cos(a),.12,.055*sin(a),.023,.024,.021,iv if j%2 else c,ÉTOFFE)
    elif kind=='lids':
        for j in (-1,1):x=j*width*.25;r=width*.22;m.fut((x*s,0,0),(x*s,.034*s,0),r*s,r*s,wm,BOIS,18);beam((x-r*.72,.042,0),(x+r*.72,.042,0),.007,dw);ring(x,.039,0,r*.8,.003,c,BOIS)
    else:raise ValueError('unknown recovered stock '+kind)

def colorsafe(c,wm,j):return c if j%2 else wm

def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock
    try:return Finish.with_finish(V6.construire,row,profile,cle)
    finally:V6.stock_v6=old
