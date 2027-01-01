"""Third family of original neighborhood goods; no real addresses; V2 corrected bed retained."""
from math import pi,tau,sin,cos
import commerce_v1 as C
import commerce_v2 as V2
from profils import tour
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,VITRE,CHAUX

def stock_v3(m,k,s=1.):
    kind=C.P['stock'];colors=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK);c=colors[(k+C.V)%len(colors)];iv=C.IVORY;dw=C.DARK;wm=C.WARM
    def box(x,y,z,w,h,d,col,mat=BOIS,b=.014):C.plank(m,x*s,y*s,z*s,w*s,h*s,d*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(a,b,r,col,mat=BOIS):m.poutre(tuple(q*s for q in a),tuple(q*s for q in b),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,7)
    def ring(x,y,z,r,th,col,mat=BOIS):m.couronne(x*s,y*s,z*s,r*s,th*s,col,mat,16)
    if kind=='spoons':
        for j in range(3):
            x=(j-1)*.083;box(x,.025,-.09,.025,.025,.19,wm);ball(x,.04,.055,.036,.023,.052,dw,BOIS);ball(x,.052,.061,.025,.007,.036,wm,BOIS)
    elif kind=='wood_bowls':
        r=.125;h=.12;tour(m,(0,0,0),[(0,.066*s),(h*.42*s,.112*s),(h*s,r*s),(h*s,(r-.018)*s),(.03*s,.071*s),(0,.045*s)],wm,BOIS,24,boucher=True);ring(0,.075,0,.117,.006,c,BOIS)
    elif kind=='sieves':
        tour(m,(0,0,0),[(0,.13*s),(.07*s,.14*s),(.07*s,.122*s),(0,.122*s)],wm,BOIS,20,boucher=False)
        for j in range(-4,5):
            x=j*.023;z=(max(0,.12**2-x*x))**.5;beam((x,.023,-z),(x,.023,z),.003,iv,ÉTOFFE);beam((-z,.029,x),(z,.029,x),.003,dw,ÉTOFFE)
    elif kind=='brooms':
        box(0,.032,0,.23,.064,.13,wm)
        for j in range(8):beam(((j-3.5)*.026,.061,-.03),((j-3.5)*.031,.15,.02),.010,c,ÉTOFFE)
        beam((0,.13,0),(0,.52,-.065),.020,dw);ring(0,.12,0,.055,.009,dw,ÉTOFFE)
    elif kind=='garden_tools':
        box(0,.03,0,.15,.06,.24,wm);beam((0,.055,-.01),(0,.27,-.05),.022,wm);box(0,.064,.11,.11,.02,.15,dw,FER,.01)
        for x in (-.04,0,.04):beam((x,.054,.14),(x,.054,.21),.007,c,FER)
    elif kind=='tiles':
        box(0,.026,0,.25,.052,.25,wm,GRÈS);box(0,.054,0,.222,.006,.222,iv,GRÈS)
        for j in range(6+k%3):
            a=tau*j/(6+k%3);ball(.077*cos(a),.063,.077*sin(a),.027,.007,.027,c,ÉMAIL)
        ball(0,.068,0,.035,.01,.035,dw,ÉMAIL)
    elif kind=='birdhouses':
        box(0,.12,0,.19,.24,.20,wm);box(0,.025,0,.24,.05,.23,dw)
        for sg in (-1,1):
            for i in range(4):box(sg*(.024+i*.026),.267-i*.023,0,.057,.05,.25,c,BOIS,.005)
        ball(0,.16,.103,.045,.045,.005,dw,BOIS);beam((0,.075,.092),(0,.075,.16),.011,wm)
    elif kind=='cloth_flowers':
        box(0,.023,0,.18,.046,.16,wm)
        for j in range(3):
            x=(j-1)*.055;height=.23+.035*(j%2);beam((x,.045,0),(x,height,0),.005,dw,ÉTOFFE)
            for i in range(6):a=tau*i/6;ball(x+.028*cos(a),height+.006,.026*sin(a),.022,.008,.019,c if j%2 else iv,ÉTOFFE)
            ball(x,height+.017,0,.016,.009,.016,wm,ÉTOFFE)
    elif kind=='seals':
        for j in (-1,1):
            x=j*.077;ball(x,.019,0,.060,.019,.060,c,ÉMAIL);ring(x,.039,0,.045,.006,wm,LAITON);ball(x,.055,0,.014,.014,.014,dw,ÉMAIL)
        beam((0,.014,-.12),(0,.014,.12),.016,wm,BOIS)
    elif kind=='inkpots':
        for j in (-1,1):
            x=j*.075;box(x,.062,0,.127,.124,.127,c,ÉMAIL);box(x,.143,0,.071,.044,.071,dw,BOIS)
            box(x,.075,.067,.067,.03,.004,iv,ÉTOFFE,.002)
        beam((-.12,.015,.11),(.14,.015,.11),.006,wm)
    elif kind=='stands':
        box(0,.035,0,.24,.07,.17,wm);beam((-.09,.06,-.06),(-.09,.25,.05),.017,dw);beam((.09,.06,-.06),(.09,.25,.05),.017,dw)
        for j in range(4):box(0,.10+j*.049,.013+j*.018,.245,.052,.028,c,BOIS,.006)
        beam((-.13,.075,.04),(.13,.075,.04),.019,dw)
    elif kind=='keys':
        for j in (-1,1):
            x=j*.068;ring(x,.013,-.064,.041,.008,wm,LAITON);beam((x,.011,-.025),(x,.011,.13),.008,dw,LAITON);box(x+.028,.012,.104,.051,.023,.028,wm,LAITON,.003)
    elif kind=='buttons':
        C.crate(m,.28*s,.20*s,.075*s,wm)
        for j in range(6):
            x=(j%3-1)*.077;z=(j//3-.5)*.075;ring(x,.086,z,.026,.008,c,BOIS);ball(x,.083,z,.020,.008,.020,iv,BOIS)
            for dx in (-.008,.008):ball(x+dx,.091,z,.003,.003,.003,dw,BOIS)
    elif kind=='skeins':
        for j in (-1,1):
            x=j*.062
            for i in range(8):
                a=tau*i/8;cord([(x+.046*cos(a),.017,-.12),(x+.046*cos(a),.10,.01),(x+.046*cos(a),.02,.12)],.009,c if j<0 else iv)
            box(x,.061,0,.103,.032,.048,wm,ÉTOFFE,.006)
    elif kind=='pincushions':
        box(0,.017,0,.17,.034,.15,wm);ball(0,.071,0,.089,.059,.075,c,ÉTOFFE)
        for j in range(5):
            x=(j-2)*.027;beam((x,.09,0),(x+.014,.16+(j%2)*.018,.015),.0025,dw,FER);ball(x+.014,.16+(j%2)*.018,.015,.007,.007,.007,iv,ÉMAIL)
    elif kind=='laces':
        for j in (-1,1):
            x=j*.066
            for i in range(3):cord([(x+.05*cos(tau*q/18),.016+i*.013,.10*sin(tau*q/18))for q in range(19)],.008,c if j<0 else dw)
            cord([(x,.055,.065),(x+.04,.03,.115),(x+.057,.013,.16)],.008,iv)
    elif kind=='shoe_care':
        box(-.07,.028,0,.108,.056,.17,wm)
        for j in range(5):
            for q in range(3):beam((-.105+q*.029,.056,(j-2)*.029),(-.105+q*.029,.085,(j-2)*.029),.006,dw,ÉTOFFE)
        tour(m,(.073,0,0),[(0,.063*s),(.09*s,.067*s),(.10*s,.065*s)],c,ÉMAIL,16,boucher=True);box(.073,.112,0,.108,.023,.108,wm)
    elif kind=='hatboxes':
        tour(m,(0,0,0),[(0,.12*s),(.18*s,.13*s),(.19*s,.132*s)],c,ÉTOFFE,20,boucher=True);tour(m,(0,.184*s,0),[(0,.133*s),(.036*s,.134*s),(.045*s,.121*s)],wm,BOIS,20,boucher=True);cord([(-.09,.222,0),(0,.27,0),(.09,.222,0)],.011,iv)
    elif kind=='toilet_trays':
        C.crate(m,.27*s,.21*s,.065*s,wm);ball(-.067,.091,0,.044,.04,.061,c,ÉMAIL);box(.063,.08,.008,.082,.038,.12,iv,ÉTOFFE,.014);box(.060,.105,.05,.075,.013,.012,dw)
    elif kind=='towel_racks':
        box(0,.026,0,.23,.052,.17,wm)
        for x in (-.09,.09):beam((x,.05,0),(x,.28,0),.018,dw)
        beam((-.10,.27,0),(.10,.27,0),.018,wm)
        for j in range(4):box(0,.22-j*.042,.012+j*.005,.155,.05,.024,c if j%2 else iv,ÉTOFFE,.006)
    elif kind=='buckets':
        tour(m,(0,0,0),[(0,.092*s),(.22*s,.125*s),(.23*s,.128*s),(.23*s,.108*s),(.035*s,.08*s),(0,.064*s)],wm,BOIS,24,boucher=True)
        for y in (.045,.17):ring(0,y,0,.112 if y<.1 else .126,.009,dw,FER)
        cord([(-.12,.19,0),(-.105,.28,0),(0,.34,0),(.105,.28,0),(.12,.19,0)],.009,wm,FER)
    elif kind=='reed_mats':
        box(0,.012,0,.27,.024,.20,c,ÉTOFFE,.005)
        for j in range(9):beam((-.125,.031,(j-4)*.021),(.125,.031,(j-4)*.021),.007,wm if j%2 else iv,ÉTOFFE)
        for j in range(6):beam(((j-2.5)*.047,.042,-.095),((j-2.5)*.047,.042,.095),.005,dw,ÉTOFFE)
    elif kind=='boardgames':
        box(0,.025,0,.28,.05,.25,dw)
        for j in range(4):
            for q in range(4):box((j-1.5)*.060,.053,(q-1.5)*.055,.058,.006,.053,c if (q+j)%2 else iv,BOIS,.002)
        for j in range(4):ball((j-1.5)*.06,.076,-.073 if j%2 else .074,.016,.021,.016,wm if j%2 else dw,BOIS)
    elif kind=='beads':
        box(0,.023,0,.25,.046,.19,wm)
        for i in range(12):
            a=tau*i/12;ball(.089*cos(a),.063,.067*sin(a),.017,.017,.017,colors[i%5],VITRE)
        cord([(.089*cos(tau*q/24),.060,.067*sin(tau*q/24))for q in range(25)],.003,dw)
    elif kind=='mirrors':
        box(0,.021,-.08,.07,.042,.19,wm);ball(0,.037,.06,.115,.026,.082,c,BOIS);ball(0,.065,.06,.093,.007,.062,'a7bfc4',VITRE)
    elif kind=='frames':
        box(0,.025,0,.255,.05,.20,wm);box(0,.053,0,.202,.006,.149,iv,ÉTOFFE,.002)
        for x in (-.113,.113):box(x,.062,0,.026,.025,.20,c)
        for z in (-.088,.088):box(0,.062,z,.226,.025,.027,c)
        for j in range(3):box((j-1)*.052,.060,.015-j*.022,.039,.005,.038,c,ÉTOFFE,.001)
    elif kind=='mini_stools':
        box(0,.20,0,.23,.035,.19,wm)
        for x in (-.078,.078):
            beam((x*.72,.012,-.066),(x,.185,.055),.018,dw);beam((x*.72,.012,.066),(x,.185,-.055),.018,wm)
        beam((-.09,.10,0),(.09,.10,0),.012,c)
    elif kind=='plaster':
        box(0,.019,0,.23,.038,.23,iv,CHAUX,.005);ball(0,.044,0,.037,.017,.037,wm,CHAUX)
        for j in range(8):a=tau*j/8;ball(.069*cos(a),.047,.069*sin(a),.033,.015,.033,iv,CHAUX)
        ring(0,.039,0,.100,.009,c,CHAUX)
    elif kind=='scent_sacks':
        for j in (-1,1):
            x=j*.068;ball(x,.067,0,.062,.066,.046,c if j<0 else iv,ÉTOFFE);box(x,.126,0,.052,.041,.042,c,ÉTOFFE,.005);cord([(x-.05,.132,0),(x,.142,.03),(x+.05,.132,0)],.005,dw)
    elif kind=='mobiles':
        box(0,.02,0,.20,.04,.16,wm);beam((0,.04,0),(0,.29,0),.013,dw);beam((-.105,.28,0),(.105,.28,0),.010,wm)
        for j in range(3):
            x=(j-1)*.087;beam((x,.279,0),(x,.19-j*.018,0),.003,dw,ÉTOFFE);ball(x,.15-j*.018,0,.026,.045,.026,c if j%2 else iv,ÉMAIL)
    else:raise ValueError('unknown V3 stock '+kind)


def apparatus_v3(m,w,d,h,typ):
    # Distinct tools/exposed preparation, not a reskin of all displays.
    C.legs(m,w,d,.73,C.V+1);C.plank(m,0,.79,0,w,.12,d,C.WARM,BOIS,.026);y=.85
    for j in (-1,1):
        with m.repere(j*w*.23,y,0):stock_v3(m,C.V+j,.91)
    if typ=='workbench':
        C.plank(m,0,y+.045,-d*.20,.52,.09,.16,C.DARK,BOIS,.013);m.poutre((-.25,y+.105,-d*.20),(.25,y+.105,-d*.20),.018,C.SEC,BOIS);C.plank(m,0,y+.13,-d*.20,.13,.06,.10,C.DARK,FER,.012)
    elif typ=='turning':
        for x in (-.24,.24):C.plank(m,x,y+.095,-d*.16,.10,.19,.13,C.DARK,BOIS,.016)
        m.fut((-.19,y+.175,-d*.16),(.19,y+.175,-d*.16),.077,.095,C.WARM,BOIS,16);m.poutre((.19,y+.175,-d*.16),(.32,y+.175,-d*.16),.012,C.DARK,FER)
    elif typ=='weaving':
        for x in (-.27,.27):C.plank(m,x,y+.18,-d*.19,.052,.36,.065,C.DARK,BOIS,.012)
        C.plank(m,0,y+.33,-d*.19,.56,.05,.065,C.WARM,BOIS,.009)
        for j in range(9):x=(j-4)*.051;m.poutre((x,y+.055,-d*.19),(x,y+.31,-d*.19),.004,C.SEC,ÉTOFFE)
    elif typ in ('binding','sewing'):
        C.plank(m,0,y+.014,-d*.18,.41,.028,.22,C.SEC,ÉTOFFE,.005);m.fut((-.12,y+.062,-d*.18),(.12,y+.062,-d*.18),.041,.041,C.IVORY,ÉTOFFE,16)
        m.courbe([(-.24,y+.006,-.04),(0,y+.015,-.11),(.23,y+.007,-.01)],.006,C.DARK,ÉTOFFE,6)
    elif typ=='pattern':
        C.plank(m,0,y+.015,-d*.18,.48,.03,.23,C.IVORY,ÉTOFFE,.006);m.courbe([(.12*cos(tau*i/12),y+.034,-d*.18+.075*sin(tau*i/12))for i in range(13)],.004,C.ACC,ÉTOFFE,5);m.poutre((-.18,y+.044,-.04),(.21,y+.044,-.08),.009,C.DARK,BOIS)
    elif typ=='pouring':
        with m.repere(0,y,-d*.17):C.jar(m,C.DARK,C.V,.82,'jug')
    elif typ in ('sorting','wrapping'):
        with m.repere(0,y,-d*.16):C.crate(m,.40,.19,.07,C.DARK)
        for j in range(3):C.plank(m,(j-1)*.105,y+.075,-d*.16,.012,.08,.16,C.WARM,BOIS,.003)
    else:raise ValueError('unknown V3 apparatus '+typ)


def construire(row,profile,cle=None):
    stock,app=V2.stock_v2,V2.apparatus_v2
    V2.stock_v2=stock_v3;V2.apparatus_v2=apparatus_v3
    try:return V2.construire(row,profile,cle)
    finally:V2.stock_v2=stock;V2.apparatus_v2=app
