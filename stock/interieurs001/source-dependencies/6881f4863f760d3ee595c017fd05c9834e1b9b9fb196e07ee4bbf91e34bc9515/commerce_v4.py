"""Fourth neighborhood stock family; V3.1 and corrected V2 bed retained."""
from math import tau,pi,sin,cos
import commerce_v1 as C
import commerce_v3 as V3
import commerce_v3_1 as V31
from profils import tour
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,VITRE,CHAUX

def stock_v4(m,k,s=1.):
    p=C.P;kind=p['stock'];colors=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK);c=colors[(k+C.V)%len(colors)];iv=C.IVORY;dw=C.DARK;wm=C.WARM
    def box(x,y,z,w,h,d,col,mat=BOIS,b=.014):C.plank(m,x*s,y*s,z*s,w*s,h*s,d*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(a,b,r,col,mat=BOIS):m.poutre(tuple(q*s for q in a),tuple(q*s for q in b),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,7)
    def ring(x,y,z,r,th,col,mat=BOIS):m.couronne(x*s,y*s,z*s,r*s,th*s,col,mat,16)
    if kind=='sandpots':
        for j in (-1,1):
            x=j*.075;tour(m,(x*s,0,0),[(0,.060*s),(.08*s,.064*s),(.11*s,.055*s),(.11*s,.045*s),(.045*s,.043*s),(0,.035*s)],wm,GRÈS,16,boucher=True);ball(x,.093,0,.043,.009,.043,c if j<0 else iv,GRÈS)
        beam((-.12,.012,.09),(.12,.012,.09),.008,dw)
    elif kind=='slates':
        box(0,.026,0,.27,.052,.20,dw,BOIS);box(0,.055,0,.226,.007,.155,'424d50',GRÈS,.002)
        for i in range(3):box(-.046+i*.039,.060,-.02+i*.019,.035,.004,.005,iv,CHAUX,.001)
        beam((-.09,.015,.11),(.10,.015,.11),.009,iv,CHAUX)
    elif kind=='paintbrushes':
        box(0,.017,0,.24,.034,.15,wm)
        for j in range(4):
            x=(j-1.5)*.045;beam((x,.035,-.09),(x,.035,.075),.006,dw,BOIS);beam((x,.035,.075),(x,.035,.096),.010,wm,LAITON);ball(x,.037,.119,.012,.011,.029,c if j%2 else iv,ÉTOFFE)
    elif kind=='waxtablets':
        for j in (-1,1):
            x=j*.071;box(x,.017,0,.137,.034,.20,wm);box(x,.036,0,.114,.004,.174,c,ÉMAIL,.003)
            for i in range(3):box(x,.039,-.05+i*.039,.073,.003,.006,dw,ÉMAIL,.001)
        beam((0,.012,-.08),(0,.012,.115),.005,wm,BOIS)
    elif kind=='quills':
        box(0,.015,0,.22,.03,.16,wm)
        for j in range(4):
            x=(j-1.5)*.044;beam((x,.031,-.10),(x,.094,.12),.003,iv,BOIS)
            for i in range(5):
                z=-.025+i*.028;y=.052+i*.009;beam((x,y,z),(x+.018,y+.008,z-.028),.0025,c,ÉTOFFE);beam((x,y,z),(x-.018,y+.01,z-.022),.0025,iv,ÉTOFFE)
    elif kind=='curtains':
        box(0,.02,0,.25,.04,.18,wm)
        for x in (-.11,.11):beam((x,.04,-.05),(x,.35,-.05),.012,dw)
        beam((-.13,.34,-.05),(.13,.34,-.05),.013,wm)
        for j in range(8):
            x=(j-3.5)*.029;box(x,.183,-.038+(j%2)*.010,.032,.30,.023,c if j%2 else iv,ÉTOFFE,.005)
        cord([(-.10,.09,-.02),(0,.075,.015),(.10,.09,-.02)],.005,dw)
    elif kind=='rings':
        box(0,.023,0,.25,.046,.18,wm)
        for j in range(6):
            x=(j%3-1)*.075;z=(j//3-.5)*.079;ring(x,.056,z,.027,.006,c if j%2 else wm,LAITON)
    elif kind=='workboxes':
        C.crate(m,.27*s,.20*s,.11*s,wm)
        box(0,.137,-.075,.27,.045,.06,c);box(0,.168,-.075,.055,.022,.025,dw,FER,.003)
        for j in (-1,1):box(j*.071,.123,.02,.105,.023,.10,iv,ÉTOFFE,.008)
    elif kind=='fruitbowls':
        tour(m,(0,0,0),[(0,.05*s),(.04*s,.075*s),(.075*s,.13*s),(.08*s,.13*s),(.08*s,.113*s),(.025*s,.06*s),(0,.037*s)],wm,BOIS,24,boucher=True)
        for j in range(4):a=tau*j/4;ball(.052*cos(a),.106,.052*sin(a),.033,.036,.035,c,ÉMAIL);beam((.052*cos(a),.138,.052*sin(a)),(.052*cos(a),.15,.052*sin(a)),.004,dw)
    elif kind=='rootpreserve':
        tour(m,(0,0,0),[(0,.08*s),(.04*s,.103*s),(.18*s,.105*s),(.20*s,.08*s),(.22*s,.08*s)],'b3ccc2',VITRE,20,boucher=True)
        for j in range(5):a=tau*j/5;ball(.048*cos(a),.07+(j%2)*.028,.048*sin(a),.025,.046,.025,c,ÉMAIL)
        box(0,.238,0,.15,.036,.15,wm,BOIS,.01)
    elif kind=='crackers':
        box(0,.016,0,.24,.032,.17,wm);n=4
        for j in range(n):
            x=(j-1.5)*.056;box(x,.047,-.018,.048,.03,.091,c,ÉMAIL,.006)
            for dx in (-.013,.013):ball(x+dx,.063,-.018,.004,.003,.004,dw,ÉMAIL)
    elif kind=='grainbars':
        box(0,.013,0,.26,.026,.18,wm)
        for j in (-1,0,1):
            x=j*.076;box(x,.053,0,.063,.078,.16,c,ÉMAIL,.009)
            for i in range(5):ball(x+(i%2-.5)*.025,.095,(i//2-1)*.041,.009,.005,.012,iv,ÉMAIL)
    elif kind=='leafrolls':
        C.plate(m,iv,k,s,True)
        for j in (-1,0,1):
            x=j*.067;ball(x,.09,0,.028,.034,.061,'768953',ÉMAIL)
            for z in (-.026,.026):box(x,.122,z,.045,.008,.009,c,ÉMAIL,.002)
    elif kind=='syrupfruit':
        tour(m,(0,0,0),[(0,.077*s),(.03*s,.105*s),(.15*s,.112*s),(.20*s,.078*s),(.22*s,.075*s)],'aabfb4',VITRE,20,boucher=True)
        for j in range(3):ball((j-1)*.042,.105,0,.034,.053,.035,c,ÉMAIL)
        tour(m,(0,.216*s,0),[(0,.075*s),(.035*s,.08*s)],wm,BOIS,16,boucher=True)
    elif kind=='braids':
        box(0,.018,0,.26,.036,.18,wm)
        for j in range(3):
            a=tau*j/3;cord([(-.10+i*.025,.060+.016*sin(i*pi/2+a),.034*cos(i*pi/2+a))for i in range(9)],.021,'b98752',ÉMAIL)
        for j in range(5):ball((j-2)*.043,.086,.009*(j%2),.006,.004,.006,iv,ÉMAIL)
    elif kind=='doormats':
        box(0,.012,0,.28,.024,.20,wm,ÉTOFFE,.004)
        for i in range(10):beam((-.135,.025,(i-4.5)*.018),(.135,.025,(i-4.5)*.018),.005,c,ÉTOFFE)
        for sg in (-1,1):beam((-.14,.035,sg*.1),(.14,.035,sg*.1),.01,dw,ÉTOFFE)
        for j in range(8):beam(((j-3.5)*.035,.030,-.10),((j-3.5)*.035,.030,-.12),.0035,iv,ÉTOFFE)
    elif kind=='combs':
        box(0,.022,-.055,.24,.044,.06,wm)
        for j in range(12):box((j-5.5)*.019,.016,.027,.009,.026,.115,iv if j%3 else c,BOIS,.003)
        for x in (-.08,.08):ball(x,.045,-.05,.014,.006,.014,c,BOIS)
    elif kind=='hairpins':
        box(0,.015,0,.21,.03,.16,wm)
        for j in range(3):
            x=(j-1)*.061;beam((x,.033,-.074),(x,.033,.076),.005,dw,LAITON);ball(x,.043,.08,.019,.012,.024,c,ÉMAIL)
            for sg in (-1,1):ball(x+sg*.019,.043,.08,.012,.008,.014,iv,ÉMAIL)
    elif kind=='shawls':
        for j in range(3):box(0,.018+j*.031,.004*j,.24-.016*j,.031,.18,c if j%2 else iv,ÉTOFFE,.008)
        for i in range(8):beam(((i-3.5)*.026,.065,.08),((i-3.5)*.026,.025,.13),.0035,wm,ÉTOFFE)
    elif kind=='lacecollars':
        box(0,.017,0,.25,.034,.20,wm)
        for i in range(15):
            a=pi*.05+pi*.90*i/14;x=.105*cos(a);z=.1*sin(a)-.048;ring(x,.043,z,.012,.003,iv,ÉTOFFE)
        cord([(.105*cos(pi*.05+pi*.90*i/16),.042,.1*sin(pi*.05+pi*.90*i/16)-.048)for i in range(17)],.005,c)
    elif kind=='eyecases':
        box(0,.037,0,.24,.074,.11,dw,ÉTOFFE,.019);box(0,.081,0,.24,.022,.11,c,ÉTOFFE,.009)
        for x in (-.086,.086):box(x,.094,0,.025,.006,.072,iv,ÉTOFFE,.002)
        ball(0,.044,.061,.019,.013,.008,wm,LAITON)
    elif kind=='bobbins':
        for j in (-1,0,1):
            x=j*.084;m.fut((x*s,0,0),(x*s,.13*s,0),.021*s,.021*s,wm,BOIS,12)
            for y in (.013,.118):ring(x,y,0,.034,.006,dw,BOIS)
            for y in (.038,.054,.070,.086):ring(x,y,0,.026,.008,c if j%2 else iv,ÉTOFFE)
    elif kind=='pebbles':
        C.crate(m,.27*s,.18*s,.05*s,wm)
        for j in range(5):x=(j%3-1)*.061;z=(j//3-.5)*.065;ball(x,.071,z,.032,.028,.028,c,GRÈS);ball(x,.099,z,.012,.004,.013,iv,ÉMAIL)
    elif kind=='canteens':
        box(0,.022,0,.19,.044,.13,wm);ball(0,.12,0,.091,.11,.056,c,ÉMAIL);box(0,.245,0,.046,.043,.037,wm,BOIS,.006)
        cord([(-.082,.14,0),(-.12,.10,0),(-.11,.03,0),(.11,.03,0),(.12,.10,0),(.082,.14,0)],.008,dw)
    elif kind=='plant_hangers':
        box(0,.02,0,.21,.04,.18,wm);tour(m,(0,.04*s,0),[(0,.055*s),(.09*s,.10*s),(.12*s,.10*s),(.12*s,.087*s),(.025*s,.052*s)],c,ÉMAIL,16,boucher=True)
        for j in range(3):a=tau*j/3;cord([(.08*cos(a),.16,.08*sin(a)),(.055*cos(a),.23,.055*sin(a)),(0,.34,0)],.005,dw)
        ring(0,.34,0,.025,.005,wm,LAITON)
    elif kind=='stoppers':
        box(0,.02,0,.24,.04,.19,wm)
        for j in range(4):x=(j%2-.5)*.09;z=(j//2-.5)*.08;tour(m,(x*s,.04*s,z*s),[(0,.022*s),(.07*s,.032*s),(.08*s,.037*s)],c,BOIS,14,boucher=True);ring(x,.11,z,.030,.005,dw,FER)
    elif kind=='cooling_racks':
        for x in (-.11,.11):
            for z in (-.07,.07):box(x,.02,z,.026,.04,.025,wm)
        for z in (-.087,.087):beam((-.13,.045,z),(.13,.045,z),.009,dw,FER)
        for j in range(10):beam(((j-4.5)*.025,.048,-.086),((j-4.5)*.025,.048,.086),.0035,wm,FER)
    elif kind=='breadbaskets':
        tour(m,(0,0,0),[(0,.08*s),(.06*s,.12*s),(.10*s,.14*s),(.10*s,.122*s),(.022*s,.073*s)],wm,BOIS,24,boucher=True)
        for y,r in ((.035,.105),(.065,.124),(.096,.14)):ring(0,y,0,r,.005,c,ÉTOFFE)
        for j in range(3):ball((j-1)*.06,.115,0,.04,.046,.058,'b98752',ÉMAIL)
    elif kind=='placecards':
        box(0,.02,0,.25,.04,.18,wm)
        for j in range(3):x=(j-1)*.075;box(x,.081,0,.066,.083,.012,iv,ÉTOFFE,.003);ball(x,.086,.008,.015,.015,.004,c,ÉMAIL);beam((x,.04,0),(x,.04,-.05),.007,dw)
    elif kind=='coat_pegs':
        box(0,.022,0,.25,.044,.12,wm)
        for j in range(3):x=(j-1)*.082;beam((x,.044,0),(x,.105,-.024),.014,dw);ball(x,.109,-.026,.025,.020,.025,c,BOIS)
    else:raise ValueError('unknown V4 stock '+kind)


def apparatus_v4(m,w,d,h,typ):
    return V3._v4_base_app(m,w,d,h,'weaving' if typ=='sifting' else typ)


def construire(row,profile,cle=None):
    stock,app=V3.stock_v3,V3.apparatus_v3;V3._v4_base_app=app;V3.stock_v3=stock_v4;V3.apparatus_v3=apparatus_v4
    try:return V31.construire(row,profile,cle)
    finally:V3.stock_v3=stock;V3.apparatus_v3=app;del V3._v4_base_app
