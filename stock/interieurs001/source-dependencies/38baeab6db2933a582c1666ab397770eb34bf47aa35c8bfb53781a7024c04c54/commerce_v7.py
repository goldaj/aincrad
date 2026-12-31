"""Seventh neighborhood service stock family, with retained V6/V5.1 safeguards."""
from math import tau,pi,sin,cos
import commerce_v1 as C
import commerce_v6 as V6
from profils import tour
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,VITRE,CHAUX

def stock_v7(m,k,s=1.):
    p=C.P;kind=p['stock'];colors=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK);c=colors[(k+C.V)%len(colors)];iv=C.IVORY;dw=C.DARK;wm=C.WARM
    def box(x,y,z,w,h,d,col,mat=BOIS,b=.014):C.plank(m,x*s,y*s,z*s,w*s,h*s,d*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(a,b,r,col,mat=BOIS):m.poutre(tuple(q*s for q in a),tuple(q*s for q in b),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,7)
    def ring(x,y,z,r,th,col,mat=BOIS):m.couronne(x*s,y*s,z*s,r*s,th*s,col,mat,16)
    if kind=='mission_tags':
        box(0,.015,0,.26,.030,.17,wm)
        for j in range(4):x=(j-1.5)*.056;box(x,.038,0,.050,.016,.122,iv,ÉTOFFE,.005);box(x,.049,-.025,.032,.006,.014,c,ÉTOFFE,.002);ring(x,.049,.043,.009,.002,dw,LAITON)
        cord([(-.10,.055,.05),(0,.065,.09),(.10,.055,.05)],.003,wm)
    elif kind=='badge_stands':
        box(0,.023,0,.24,.046,.15,wm)
        for x in (-.077,.077):
            beam((x,.046,-.04),(x,.23,.02),.013,dw);box(x,.196,.035,.092,.084,.013,c,BOIS,.006);ball(x,.197,.045,.023,.023,.005,iv,LAITON)
            beam((x-.023,.197,.052),(x+.023,.197,.052),.003,wm,LAITON)
    elif kind=='letterboxes':
        C.crate(m,.24*s,.19*s,.14*s,wm);box(0,.167,0,.25,.045,.20,dw)
        box(0,.191,0,.14,.006,.025,c,FER,.002);box(0,.103,.101,.084,.035,.008,iv,ÉTOFFE,.003);ball(0,.083,.105,.012,.008,.008,wm,LAITON)
    elif kind=='supply_crates':
        C.crate(m,.28*s,.20*s,.10*s,dw)
        with m.repere(-.065*s,.055*s,0):C.sack(m,iv,k,.50*s)
        with m.repere(.065*s,.060*s,.015*s):C.jar(m,c,k,.45*s,'jar')
        box(0,.085,-.073,.22,.022,.030,wm);cord([(-.10,.108,-.07),(0,.12,-.07),(.10,.108,-.07)],.004,c)
    elif kind=='lantern_stands':
        box(0,.025,0,.22,.05,.17,wm);beam((0,.05,0),(0,.35,0),.018,dw);cord([(0,.34,0),(.07,.38,0),(.13,.35,0),(.13,.30,0)],.008,wm,FER)
        ring(.13,.287,0,.018,.004,dw,FER);ball(.13,.235,0,.044,.052,.044,c,VITRE);box(.13,.17,0,.084,.029,.084,dw,FER,.005)
    elif kind=='shelter_folds':
        box(0,.019,0,.26,.038,.19,wm)
        for j in range(4):box(0,.056+j*.044,.006*j,.24-.008*j,.042,.17,c if j%2 else iv,ÉTOFFE,.008)
        for x in (-.08,.08):cord([(x,.030,-.08),(x,.213,-.08),(x,.219,.087),(x,.035,.087)],.006,dw,ÉTOFFE)
    elif kind=='rope_coils':
        for j in (-1,1):
            x=j*.073
            for i in range(3):r=.054-i*.009;cord([(x+r*cos(tau*q/24),.012+i*.017,r*sin(tau*q/24))for q in range(25)],.008,wm if j%2 else c)
            cord([(x+.04,.047,0),(x+.065,.024,.05),(x+.035,.012,.13)],.008,dw)
    elif kind=='mat_buckles':
        box(0,.016,0,.25,.032,.18,wm)
        for j in (-1,1):x=j*.072;box(x,.04,0,.083,.016,.14,c,ÉTOFFE,.004);ring(x,.058,.035,.034,.007,dw,LAITON);beam((x-.03,.058,.035),(x+.03,.058,.035),.004,wm,LAITON)
    elif kind=='broom_handles':
        box(0,.02,0,.24,.04,.16,wm)
        for j in range(4):x=(j-1.5)*.045;beam((x,.04,-.073),(x,.31,.06),.010,dw);ring(x,.075,-.056,.016,.004,c,ÉTOFFE)
    elif kind=='laundry_hampers':
        tour(m,(0,0,0),[(0,.079*s),(.035*s,.105*s),(.19*s,.121*s),(.195*s,.12*s),(.195*s,.104*s),(.025*s,.073*s)],wm,BOIS,24,boucher=True)
        for y in (.045,.10,.155):ring(0,y,0,.104+y*.09,.005,c,ÉTOFFE)
        for x in (-.12,.12):cord([(x,.135,-.045),(x*1.14,.20,0),(x,.135,.045)],.008,dw)
        box(0,.145,0,.16,.09,.13,iv,ÉTOFFE,.019)
    elif kind=='slippers':
        box(0,.014,0,.24,.028,.20,wm)
        for j in (-1,1):x=j*.064;ball(x,.039,0,.047,.020,.095,dw,ÉTOFFE);ball(x,.072,.036,.046,.040,.060,c,ÉTOFFE);ball(x,.076,-.023,.033,.014,.028,iv,ÉTOFFE)
    elif kind=='embroidered_pouches':
        box(0,.014,0,.24,.028,.17,wm)
        for j in (-1,1):
            x=j*.064;box(x,.066,0,.108,.076,.143,c,ÉTOFFE,.021);box(x,.112,-.025,.098,.019,.068,iv,ÉTOFFE,.006)
            for i in range(3):ball(x+(i-1)*.025,.121,-.023,.006,.004,.006,dw,ÉTOFFE)
            cord([(x-.04,.103,.035),(x,.116,.052),(x+.04,.103,.035)],.004,wm)
    elif kind=='straw_hats':
        tour(m,(0,0,0),[(0,.125*s),(.012*s,.145*s),(.035*s,.091*s),(.115*s,.08*s),(.13*s,.071*s)],wm,ÉTOFFE,24,boucher=True)
        for y,r in ((.018,.13),(.057,.088),(.092,.082)):ring(0,y,0,r,.005,c,ÉTOFFE)
        box(.064,.07,0,.025,.02,.018,dw,ÉTOFFE,.006)
    elif kind=='woven_belts':
        box(0,.015,0,.25,.030,.17,wm)
        for j in (-1,1):x=j*.065;cord([(x+.043*cos(tau*q/28),.046,.075*sin(tau*q/28))for q in range(29)],.011,c,ÉTOFFE);ring(x,.052,.078,.020,.005,dw,LAITON)
        for x in (-.065,.065):box(x,.051,.041,.046,.006,.026,iv,ÉTOFFE,.001)
    elif kind=='cuff_buttons':
        box(0,.018,0,.24,.036,.17,wm)
        for j in range(6):x=(j%3-1)*.071;z=(j//3-.5)*.073;ball(x,.05,z,.022,.014,.022,dw,LAITON);ball(x,.067,z,.015,.006,.015,c,ÉMAIL);ball(x,.075,z,.006,.003,.006,iv,ÉMAIL)
    elif kind=='needle_rolls':
        box(0,.015,0,.24,.030,.17,wm)
        for j in (-1,1):x=j*.062;m.fut((x*s,.055*s,-.071*s),(x*s,.055*s,.071*s),.039*s,.039*s,c,ÉTOFFE,18);box(x,.096,0,.073,.014,.026,iv,ÉTOFFE,.004);cord([(x-.039,.055,0),(x,.104,0),(x+.039,.055,0)],.003,dw)
    elif kind=='binding_clamps':
        box(0,.022,0,.25,.044,.17,wm)
        for x in (-.096,.096):beam((x,.045,0),(x,.21,0),.013,dw,FER)
        box(0,.07,0,.22,.046,.13,c);box(0,.159,0,.22,.043,.13,wm)
        for x in (-.096,.096):ball(x,.208,0,.023,.012,.023,dw,FER)
    elif kind=='measuring_boards':
        box(0,.016,0,.26,.032,.18,wm)
        for j in (-1,1):x=j*.058;box(x,.039,0,.074,.016,.218,c,BOIS,.004)
        for j in (-1,1):
            x=j*.058
            for i in range(7):box(x-.02,.049,(i-3)*.028,.025 if i%2 else .038,.004,.004,iv,BOIS,.001)
    elif kind=='game_tokens':
        C.crate(m,.26*s,.18*s,.061*s,wm)
        for j in range(8):x=(j%4-1.5)*.049;z=(j//4-.5)*.073;ball(x,.076,z,.019,.011,.019,c if j%2 else dw,BOIS);ball(x,.089,z,.007,.003,.007,iv,BOIS)
    elif kind=='cup_stands':
        box(0,.021,0,.24,.042,.17,wm);beam((0,.041,0),(0,.24,0),.014,dw)
        for x in (-.082,.082):beam((0,.20,0),(x,.20,0),.009,dw);ring(x,.188,0,.017,.004,wm,LAITON);ball(x,.14,0,.034,.044,.034,c,ÉMAIL)
    elif kind=='cake_plates':
        tour(m,(0,0,0),[(0,.075*s),(.016*s,.082*s),(.048*s,.038*s),(.10*s,.030*s),(.11*s,.108*s),(.125*s,.11*s)],wm,BOIS,24,boucher=True);ball(0,.145,0,.075,.026,.067,c,ÉMAIL)
        for j in range(5):a=tau*j/5;ball(.052*cos(a),.171,.052*sin(a),.007,.005,.007,iv,ÉMAIL)
    elif kind=='sugar_twists':
        box(0,.015,0,.25,.03,.17,wm)
        for j in range(3):
            x=(j-1)*.075
            for phase in (0,pi):cord([(x+.012*cos(i*.9+phase),.045+.012*sin(i*.9+phase),-.082+i*.017)for i in range(11)],.008,c if phase==0 else iv,ÉMAIL)
    elif kind=='cheese_bites':
        C.plate(m,iv,k,s,True)
        for j in range(5):a=tau*j/5;box(.065*cos(a),.084,.065*sin(a),.046,.040,.040,'c7a568',ÉMAIL,.006);ball(.065*cos(a),.106,.065*sin(a),.007,.004,.007,c,ÉMAIL)
    elif kind=='topped_breads':
        C.plate(m,iv,k,s,False);ball(0,.065,0,.107,.026,.086,'bd8c53',ÉMAIL)
        for j in range(7):a=tau*j/7;ball(.058*cos(a),.094,.04*sin(a),.016,.005,.020,c if j%2 else iv,ÉMAIL)
    elif kind=='snack_cones':
        box(0,.017,0,.24,.034,.17,wm)
        for j in range(3):
            x=(j-1)*.073;tour(m,(x*s,.034*s,0),[(0,.014*s),(.10*s,.037*s),(.13*s,.045*s),(.13*s,.039*s)],iv,ÉTOFFE,14,boucher=True)
            for i in range(3):ball(x+(i-1)*.019,.15,0,.011,.017,.012,c,ÉMAIL)
    elif kind=='nut_trays':
        C.crate(m,.26*s,.19*s,.055*s,wm)
        for j in range(9):x=(j%3-1)*.061;z=(j//3-1)*.047;ball(x,.073,z,.022,.016,.019,c if j%2 else 'b78b53',ÉMAIL);beam((x-.013,.086,z),(x+.013,.086,z),.0025,dw,ÉMAIL)
    elif kind=='spice_cakes':
        box(0,.016,0,.24,.032,.17,wm)
        for j in (-1,1):x=j*.063;box(x,.068,0,.105,.103,.127,'b88754',ÉMAIL,.015);box(x,.122,0,.089,.009,.105,iv,ÉMAIL,.004);ball(x,.134,0,.010,.008,.010,c,ÉMAIL)
    elif kind=='tea_flasks':
        for j in (-1,1):
            x=j*.070;tour(m,(x*s,0,0),[(0,.052*s),(.035*s,.061*s),(.15*s,.062*s),(.18*s,.030*s),(.20*s,.03*s)],c,ÉMAIL,16,boucher=True);box(x,.209,0,.061,.027,.059,wm,BOIS,.006);box(x,.11,.061,.055,.040,.005,iv,ÉTOFFE,.002)
    elif kind=='bedside_lamps':
        tour(m,(0,0,0),[(0,.066*s),(.022*s,.068*s),(.045*s,.032*s),(.12*s,.022*s)],wm,BOIS,18,boucher=True)
        tour(m,(0,.12*s,0),[(0,.074*s),(.105*s,.042*s),(.12*s,.043*s)],c,ÉTOFFE,18,boucher=False)
        ring(0,.124,0,.071,.005,dw,BOIS);ball(0,.246,0,.014,.014,.014,wm,BOIS)
    elif kind=='hearth_ornaments':
        box(0,.025,0,.24,.05,.17,wm)
        for x in (-.073,.073):tour(m,(x*s,.05*s,0),[(0,.042*s),(.035*s,.048*s),(.105*s,.024*s),(.14*s,.034*s)],c,ÉMAIL,16,boucher=True);ball(x,.205,0,.025,.027,.025,iv,ÉMAIL)
        box(0,.069,0,.057,.032,.06,dw,BOIS,.006)
    else:raise ValueError('unknown V7 stock '+kind)


def construire(row,profile,cle=None):
    old=V6.stock_v6;V6.stock_v6=stock_v7
    try:return V6.construire(row,profile,cle)
    finally:V6.stock_v6=old
