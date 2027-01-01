"""Fifth neighborhood stock family; uses exact V4/V3.1/V2 fixes."""
from math import tau,pi,sin,cos
import commerce_v1 as C
import commerce_v4 as V4
from profils import tour
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,VITRE,CHAUX

def stock_v5(m,k,s=1.):
    p=C.P;kind=p['stock'];colors=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK);c=colors[(k+C.V)%len(colors)];iv=C.IVORY;dw=C.DARK;wm=C.WARM
    def box(x,y,z,w,h,d,col,mat=BOIS,b=.014):C.plank(m,x*s,y*s,z*s,w*s,h*s,d*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(a,b,r,col,mat=BOIS):m.poutre(tuple(q*s for q in a),tuple(q*s for q in b),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,7)
    def ring(x,y,z,r,th,col,mat=BOIS):m.couronne(x*s,y*s,z*s,r*s,th*s,col,mat,16)
    if kind=='travel_notebooks':
        box(0,.026,0,.24,.052,.17,dw,ÉTOFFE,.007);box(0,.064,0,.219,.026,.153,iv,ÉTOFFE,.004);box(0,.083,0,.24,.012,.17,c,ÉTOFFE,.004)
        for z in (-.052,.052):cord([(-.115,.025,z),(-.12,.09,z),(0,.095,z),(.11,.091,z)],.004,wm)
        box(0,.092,.012,.084,.005,.046,wm,ÉTOFFE,.002)
    elif kind=='wood_rosettes':
        box(0,.018,0,.24,.036,.24,wm)
        for j in range(7):a=tau*j/7;ball(.065*cos(a),.045,.065*sin(a),.039,.012,.029,c,BOIS);beam((.045*cos(a),.062,.045*sin(a)),(.09*cos(a),.056,.09*sin(a)),.004,dw)
        ball(0,.052,0,.035,.02,.035,iv,BOIS)
    elif kind=='pressed_leaves':
        box(0,.025,0,.24,.05,.19,wm);box(0,.053,0,.198,.006,.15,iv,ÉTOFFE,.002)
        for j in range(3):
            x=(j-1)*.059;beam((x,.058,-.040),(x,.058,.044),.0025,dw,ÉTOFFE);ball(x-.018,.061,-.012,.024,.004,.013,c,ÉTOFFE);ball(x+.013,.062,.015,.022,.004,.016,c,ÉTOFFE)
        for x in (-.107,.107):box(x,.068,0,.026,.03,.19,dw)
    elif kind=='compass_tokens':
        tour(m,(0,0,0),[(0,.086*s),(.035*s,.100*s),(.05*s,.095*s)],wm,BOIS,24,boucher=True);ball(0,.054,0,.082,.006,.082,iv,ÉMAIL)
        for j in range(8):a=tau*j/8;beam((.057*cos(a),.063,.057*sin(a)),(.077*cos(a),.063,.077*sin(a)),.003,dw,LAITON)
        beam((-.055,.069,0),(.055,.069,0),.005,c,LAITON);ball(0,.071,0,.012,.006,.012,dw)
    elif kind=='jewel_boxes':
        C.crate(m,.24*s,.18*s,.12*s,dw);box(0,.140,-.068,.24,.035,.05,wm)
        for j in (-1,1):ring(j*.07,.137,0,.032,.006,c,LAITON);ball(j*.07,.146,0,.014,.014,.014,iv,ÉMAIL)
        box(0,.13,.092,.038,.024,.010,wm,LAITON,.004)
    elif kind=='engraved_cups':
        tour(m,(0,0,0),[(0,.054*s),(.045*s,.067*s),(.135*s,.078*s),(.14*s,.078*s),(.14*s,.06*s),(.032*s,.042*s),(0,.037*s)],wm,BOIS,20,boucher=True)
        ring(0,.049,0,.067,.004,dw,BOIS);ring(0,.11,0,.076,.004,c,BOIS)
    elif kind=='serving_trays':
        box(0,.023,0,.28,.046,.20,wm)
        for x in (-.133,.133):box(x,.056,0,.022,.055,.20,dw)
        for z in (-.094,.094):box(0,.055,z,.24,.054,.021,dw)
        for x in (-.14,.14):cord([(x,.061,-.056),(x*1.15,.095,0),(x,.061,.056)],.007,wm,BOIS)
        for j in range(3):box((j-1)*.06,.049,0,.012,.005,.16,c,BOIS,.001)
    elif kind=='ladles':
        box(0,.015,0,.28,.03,.16,wm)
        for j in (-1,1):x=j*.063;beam((x,.035,-.115),(x,.06,.035),.009,dw);ball(x,.071,.074,.047,.021,.054,wm,BOIS);ball(x,.092,.074,.035,.006,.039,c,BOIS)
    elif kind=='spice_mills':
        tour(m,(0,0,0),[(0,.07*s),(.025*s,.078*s),(.08*s,.054*s),(.16*s,.06*s),(.21*s,.078*s),(.25*s,.07*s)],wm,BOIS,20,boucher=True)
        ring(0,.045,0,.070,.005,dw,FER);ball(0,.267,0,.074,.027,.074,c,BOIS);ball(0,.302,0,.012,.013,.012,dw,LAITON)
    elif kind=='flour_sacks':
        C.sack(m,iv,k,s);box(0,.13*s,.105*s,.11*s,.07*s,.012*s,c,ÉTOFFE,.003*s)
        for j in range(3):ball((j-1)*.024,.13,.115,.008,.004,.004,dw,ÉTOFFE)
    elif kind=='festival_breads':
        box(0,.014,0,.27,.028,.19,wm)
        for j in range(6):a=tau*j/6;ball(.072*cos(a),.064,.066*sin(a),.04,.049,.038,'c6985f',ÉMAIL)
        ball(0,.063,0,.052,.045,.052,'b47c47',ÉMAIL)
        for j in range(5):a=tau*j/5;ball(.027*cos(a),.109,.027*sin(a),.006,.004,.006,iv,ÉMAIL)
    elif kind=='seed_flatbread':
        C.plate(m,iv,k,s,False);ball(0,.063,0,.108,.024,.087,'be8d52',ÉMAIL)
        for j in range(12):a=tau*j/12;r=.032+.034*(j%2);ball(r*cos(a),.087,r*sin(a),.007,.003,.009,c,ÉMAIL)
    elif kind=='custards':
        for j in (-1,1):x=j*.071;tour(m,(x*s,0,0),[(0,.049*s),(.046*s,.061*s),(.052*s,.061*s)],wm,ÉMAIL,16,boucher=True);ball(x,.059,0,.052,.014,.052,'d5b66e',ÉMAIL);ball(x,.073,0,.016,.005,.016,c,ÉMAIL)
    elif kind=='cream_cups':
        for j in (-1,1):
            x=j*.067;tour(m,(x*s,0,0),[(0,.045*s),(.035*s,.052*s),(.105*s,.058*s),(.109*s,.057*s)],c,ÉMAIL,16,boucher=True);ball(x,.105,0,.049,.023,.049,iv,ÉMAIL);ball(x,.129,0,.012,.009,.012,dw,ÉMAIL)
    elif kind=='mini_cakes':
        box(0,.016,0,.26,.032,.18,wm)
        for j in range(4):
            x=(j-1.5)*.056;ball(x,.056,0,.026,.028,.032,'b68b63',ÉMAIL);ball(x,.083,0,.025,.01,.031,iv,ÉMAIL)
            for i in range(3):a=tau*i/3;ball(x+.013*cos(a),.096,.013*sin(a),.007,.005,.007,c,ÉMAIL)
    elif kind=='salad_bowls':
        C.plate(m,iv,k,s,True)
        for j in range(9):a=tau*j/9;r=.055+.015*(j%2);ball(r*cos(a),.077+(j%3)*.008,r*sin(a),.023,.013,.021,'78924e' if j%2 else c,ÉMAIL)
        for j in (-1,1):ball(j*.038,.103,0,.018,.012,.016,iv,ÉMAIL)
    elif kind=='dried_bouquets':
        box(0,.018,0,.20,.036,.16,wm)
        for j in range(6):
            x=(j-2.5)*.025;h=.19+.02*(j%3);beam((0,.03,0),(x,h,.04*(j%2)),.003,dw,ÉTOFFE);ball(x,h,.04*(j%2),.016,.031,.013,c if j%2 else iv,ÉTOFFE)
        ring(0,.076,0,.035,.006,wm,ÉTOFFE)
    elif kind=='door_wreaths':
        box(0,.015,0,.25,.03,.24,wm);ring(0,.048,0,.10,.018,dw,ÉTOFFE)
        for j in range(10):a=tau*j/10;ball(.10*cos(a),.066,.10*sin(a),.023,.011,.021,c,ÉTOFFE)
        for a in (0,pi/2,pi):ball(.11*cos(a),.074,.11*sin(a),.012,.009,.012,iv,ÉTOFFE)
    elif kind=='colanders':
        tour(m,(0,0,0),[(0,.060*s),(.055*s,.10*s),(.115*s,.131*s),(.12*s,.13*s),(.12*s,.116*s),(.03*s,.055*s)],wm,LAITON,20,boucher=True)
        for j in range(8):a=tau*j/8;ball(.098*cos(a),.071,.098*sin(a),.009,.008,.009,dw,ÉMAIL)
        for x in (-.13,.13):cord([(x*.92,.11,-.041),(x*1.12,.13,0),(x*.92,.11,.041)],.008,dw,LAITON)
    elif kind=='paper_cones':
        box(0,.013,0,.24,.026,.17,wm)
        for j in range(3):x=(j-1)*.070;tour(m,(x*s,.026*s,0),[(0,.013*s),(.09*s,.038*s),(.14*s,.053*s),(.14*s,.046*s),(.05*s,.019*s)],iv,ÉTOFFE,14,boucher=True);ring(x,.11,0,.044,.004,c,ÉTOFFE)
    elif kind=='ribbon_reels':
        for j in (-1,1):x=j*.074;m.fut((x*s,0,0),(x*s,.11*s,0),.033*s,.033*s,wm,BOIS,16);m.fut((x*s,.018*s,0),(x*s,.09*s,0),.059*s,.059*s,c,ÉTOFFE,20)
        for j in (-1,1):
            x=j*.074
            for y in (.011,.101):ring(x,y,0,.064,.006,dw,BOIS)
            box(x,.02,.105,.041,.013,.095,iv,ÉTOFFE,.003)
    elif kind=='braided_trim':
        box(0,.015,0,.27,.03,.18,wm)
        for j in range(3):cord([(-.12+i*.02,.042+.006*cos(i*pi/2+j*tau/3),.015*sin(i*pi/2+j*tau/3))for i in range(13)],.0055,c if j==0 else iv)
        for z in (-.045,.045):cord([(-.12,.04,z),(0,.04,z+.009),(.12,.04,z)],.007,dw)
    elif kind=='brooches':
        box(0,.019,0,.22,.038,.16,wm)
        for j in (-1,1):x=j*.067;ball(x,.056,0,.048,.02,.034,dw,LAITON);ball(x,.078,0,.033,.011,.021,c,ÉMAIL);ball(x,.088,0,.012,.007,.012,iv,ÉMAIL)
    elif kind=='cloak_clasps':
        box(0,.02,0,.25,.04,.16,wm)
        for j in (-1,1):x=j*.064;ring(x,.054,0,.046,.007,wm,LAITON);beam((x-.04,.055,0),(x+.04,.055,0),.005,dw,FER)
        cord([(-.025,.064,0),(0,.075,.015),(.025,.064,0)],.005,c,LAITON)
    elif kind=='oven_mitts':
        box(0,.015,0,.25,.03,.19,wm)
        for j in (-1,1):
            x=j*.065;ball(x,.061,0,.052,.038,.074,c,ÉTOFFE);ball(x-j*.033,.057,.032,.027,.031,.035,iv,ÉTOFFE);box(x,.036,-.072,.081,.037,.039,dw,ÉTOFFE,.007)
            for z in (-.023,.027):box(x,.092,z,.071,.006,.006,iv,ÉTOFFE,.001)
    elif kind=='beaded_curtains':
        box(0,.018,0,.25,.036,.15,wm)
        for x in (-.108,.108):beam((x,.035,0),(x,.34,0),.011,dw)
        beam((-.12,.33,0),(.12,.33,0),.012,wm)
        for j in range(5):x=(j-2)*.043;beam((x,.32,0),(x,.095,0),.002,dw,ÉTOFFE)
        for j in range(5):
            for i in range(5):ball((j-2)*.043,.11+i*.043,0,.012,.012,.012,colors[(i+j)%5],ÉMAIL)
    elif kind=='seat_cushions':
        for j in range(2):box(0,.035+j*.068,0,.24-j*.018,.065,.185,c if j==0 else iv,ÉTOFFE,.027)
        for x in (-.095,.095):beam((x,.106,-.083),(x,.106,.083),.004,wm,ÉTOFFE)
        ball(0,.137,0,.009,.007,.009,dw,ÉTOFFE)
    elif kind=='mini_shelves':
        for x in (-.108,.108):box(x,.103,0,.034,.206,.15,wm)
        for y in (.021,.18):box(0,y,0,.25,.04,.15,dw)
        box(0,.092,-.063,.20,.14,.023,c)
        for x in (-.061,.061):beam((x,.045,.058),(x,.16,-.052),.007,wm)
    elif kind=='plant_baskets':
        tour(m,(0,0,0),[(0,.07*s),(.035*s,.095*s),(.14*s,.11*s),(.145*s,.11*s),(.145*s,.095*s),(.020*s,.060*s)],wm,BOIS,20,boucher=True)
        for j in range(5):ring(0,.027+j*.027,0,.089+j*.005,.005,c,ÉTOFFE)
        for a in (0,pi):cord([(.10*cos(a),.13,-.04),(.13*cos(a),.175,0),(.10*cos(a),.13,.04)],.007,dw)
    elif kind=='embroidery_frames':
        box(0,.016,0,.25,.032,.20,wm);ball(0,.040,0,.092,.005,.082,iv,ÉTOFFE);ring(0,.049,0,.098,.008,dw,BOIS)
        for j in range(6):a=tau*j/6;ball(.050*cos(a),.048,.05*sin(a),.012,.005,.016,c,ÉTOFFE)
        ball(0,.049,0,.017,.007,.017,wm,ÉTOFFE);box(0,.055,-.099,.028,.022,.020,dw,FER,.003)
    else:raise ValueError('unknown V5 stock '+kind)


def apparatus_v5(m,w,d,h,typ):return V4._v5_base_app(m,w,d,h,typ)

def construire(row,profile,cle=None):
    stock,app=V4.stock_v4,V4.apparatus_v4;V4._v5_base_app=app;V4.stock_v4=stock_v5;V4.apparatus_v4=apparatus_v5
    try:return V4.construire(row,profile,cle)
    finally:V4.stock_v4=stock;V4.apparatus_v4=app;del V4._v5_base_app
