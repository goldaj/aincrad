"""Sixth neighborhood stock family; V5.1 HTML plan colours and older fixes retained."""
from math import tau,pi,sin,cos
import commerce_v1 as C
import commerce_v5 as V5
import commerce_v5_1 as V51
from profils import tour
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,VITRE,CHAUX

def stock_v6(m,k,s=1.):
    p=C.P;kind=p['stock'];colors=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK);c=colors[(k+C.V)%len(colors)];iv=C.IVORY;dw=C.DARK;wm=C.WARM
    def box(x,y,z,w,h,d,col,mat=BOIS,b=.014):C.plank(m,x*s,y*s,z*s,w*s,h*s,d*s,col,mat,b*s)
    def ball(x,y,z,rx,ry,rz,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),(rx*s,ry*s,rz*s),col,mat,12,6)
    def beam(a,b,r,col,mat=BOIS):m.poutre(tuple(q*s for q in a),tuple(q*s for q in b),r*s,col,mat)
    def cord(pts,r,col,mat=ÉTOFFE):m.courbe([tuple(q*s for q in pt)for pt in pts],r*s,col,mat,7)
    def ring(x,y,z,r,th,col,mat=BOIS):m.couronne(x*s,y*s,z*s,r*s,th*s,col,mat,16)
    if kind=='trivets':
        for a in range(3):q=tau*a/3;box(.085*cos(q),.028,.085*sin(q),.035,.056,.035,dw,FER,.006)
        ring(0,.062,0,.112,.011,wm,FER)
        for a in range(3):q=tau*a/3;beam((0,.062,0),(.106*cos(q),.062,.106*sin(q)),.008,dw,FER)
    elif kind=='pot_handles':
        box(0,.015,0,.25,.030,.17,wm)
        for j in (-1,1):x=j*.068;cord([(x-.045,.035,0),(x-.035,.095,.025),(x+.035,.095,.025),(x+.045,.035,0)],.010,dw,FER);ball(x-.045,.035,0,.016,.009,.012,c,LAITON);ball(x+.045,.035,0,.016,.009,.012,c,LAITON)
    elif kind=='hinges':
        box(0,.017,0,.25,.034,.18,wm)
        for j in (-1,1):
            x=j*.064;box(x,.04,0,.113,.012,.09,dw,FER,.002);beam((x,.056,-.052),(x,.056,.052),.010,wm,LAITON)
            for dx in (-.035,.035):
                for z in (-.025,.025):ball(x+dx,.051,z,.007,.003,.007,c,LAITON)
    elif kind=='drawer_pulls':
        box(0,.015,0,.24,.03,.17,wm)
        for z in (-.051,.051):
            for x in (-.078,.078):ball(x,.04,z,.028,.012,.022,c,LAITON)
            cord([(-.078,.045,z),(-.052,.078,z),(0,.084,z),(.052,.078,z),(.078,.045,z)],.008,dw,FER)
    elif kind=='brackets':
        box(0,.017,0,.26,.034,.19,wm)
        for x in (-.075,.075):beam((x,.034,-.065),(x,.20,-.065),.012,dw,FER);beam((x,.20,-.065),(x,.20,.068),.012,dw,FER);beam((x,.055,-.065),(x,.20,.058),.009,wm,FER);ball(x,.20,.068,.015,.012,.014,c,LAITON)
    elif kind=='mini_shutters':
        box(0,.025,0,.26,.05,.17,wm)
        for x in (-.068,.068):
            box(x,.15,0,.125,.25,.028,dw)
            for y in (.075,.115,.155,.195,.235):box(x,y,.019,.102,.018,.018,c)
        beam((0,.05,.02),(0,.25,.02),.006,wm,FER)
    elif kind=='snuffers':
        box(0,.016,0,.23,.032,.17,wm)
        for j in (-1,1):x=j*.064;tour(m,(x*s,.032*s,0),[(0,.044*s),(.061*s,.018*s),(.068*s,.013*s)],c,LAITON,16,boucher=True);cord([(x,.10,0),(x+.015,.13,-.025),(x+.03,.09,-.08)],.005,dw,FER)
    elif kind=='fire_tongs':
        box(0,.014,0,.27,.028,.16,wm)
        for sg in (-1,1):cord([(sg*.022,.035,-.11),(sg*.06,.047,-.045),(sg*.038,.050,.07),(sg*.011,.040,.13)],.007,dw,FER)
        ball(0,.045,-.104,.022,.010,.018,c,LAITON)
    elif kind=='bellows':
        box(0,.022,0,.21,.044,.18,wm)
        ball(0,.072,0,.101,.049,.081,c,ÉTOFFE);box(0,.119,0,.19,.027,.154,dw)
        beam((0,.068,.074),(0,.068,.146),.014,wm,FER);beam((0,.128,-.074),(0,.128,-.143),.016,wm)
        for x in (-.073,.073):cord([(x,.045,-.055),(x,.072,0),(x,.046,.054)],.003,iv)
    elif kind=='cloth_stamps':
        for j in (-1,1):x=j*.072;box(x,.027,0,.12,.054,.12,wm);ball(x,.093,0,.033,.039,.037,dw,BOIS);box(x,.005,0,.065,.01,.065,c,ÉMAIL,.003)
    elif kind=='tea_tins':
        for j in (-1,1):x=j*.073;box(x,.081,0,.13,.162,.126,c,ÉMAIL,.012);box(x,.17,0,.137,.025,.13,wm,BOIS,.006);box(x,.085,.066,.074,.050,.005,iv,ÉTOFFE,.002)
        for x in (-.073,.073):ball(x,.184,0,.014,.006,.014,dw,LAITON)
    elif kind=='tea_strainers':
        box(0,.016,0,.25,.032,.17,wm)
        for j in (-1,1):
            x=j*.064;ring(x,.044,0,.053,.005,dw,FER)
            for i in range(-2,3):dx=i*.017;rz=(.048**2-dx**2)**.5;beam((x+dx,.04,-rz),(x+dx,.04,rz),.0025,wm,FER)
            beam((x,.046,.048),(x,.046,.13),.006,wm,BOIS)
    elif kind=='salt_cellars':
        tour(m,(0,0,0),[(0,.067*s),(.035*s,.084*s),(.07*s,.09*s),(.073*s,.082*s),(.073*s,.07*s),(.022*s,.06*s)],c,ÉMAIL,16,boucher=True);ball(0,.058,0,.066,.013,.066,iv,GRÈS);beam((-.093,.012,.09),(.092,.012,.09),.006,wm)
    elif kind=='flour_scoops':
        box(0,.016,0,.26,.032,.17,wm)
        for j in (-1,1):x=j*.067;ball(x,.052,.045,.054,.027,.052,wm,BOIS);ball(x,.077,.045,.039,.006,.039,iv,ÉMAIL);beam((x,.047,-.003),(x,.047,-.125),.012,dw)
    elif kind=='sauce_mortars':
        tour(m,(0,0,0),[(0,.08*s),(.03*s,.095*s),(.115*s,.105*s),(.12*s,.10*s),(.12*s,.079*s),(.03*s,.06*s)],dw,GRÈS,20,boucher=True)
        m.fut((-.03*s,.053*s,0),(.045*s,.202*s,0),.026*s,.017*s,wm,BOIS,14)
        ring(0,.040,0,.095,.006,c,GRÈS)
    elif kind=='travel_pouches':
        for j in (-1,1):
            x=j*.072;ball(x,.070,0,.064,.071,.047,c,ÉTOFFE);box(x,.135,0,.060,.036,.046,dw,ÉTOFFE,.005);cord([(x-.04,.135,0),(x,.143,.025),(x+.04,.135,0)],.005,iv)
            box(x,.083,.045,.062,.032,.009,wm,ÉTOFFE,.004)
    elif kind=='trunk_straps':
        box(0,.016,0,.26,.032,.18,wm)
        for j in (-1,1):
            x=j*.065;cord([(x,.039,-.085),(x-.041,.051,-.015),(x,.039,.065),(x+.041,.051,-.015),(x,.039,-.085)],.013,dw,ÉTOFFE);box(x,.052,.073,.043,.012,.030,c,LAITON,.003)
    elif kind=='needle_cases':
        box(0,.015,0,.245,.030,.16,wm)
        for j in range(3):x=(j-1)*.067;m.fut((x*s,.045*s,-.067*s),(x*s,.045*s,.067*s),.024*s,.024*s,c,BOIS,14);ring(x,.057,0,.018,.004,dw,ÉTOFFE);box(x,.065,.073,.044,.024,.021,iv,ÉTOFFE,.004)
    elif kind=='shuttles':
        box(0,.015,0,.26,.030,.17,wm)
        for j in (-1,1):x=j*.064;ball(x,.043,0,.047,.015,.11,dw,BOIS);box(x,.057,0,.041,.013,.091,iv,ÉTOFFE,.006);beam((x,.066,-.042),(x,.066,.042),.005,c,ÉTOFFE)
    elif kind=='spool_stands':
        box(0,.023,0,.24,.046,.15,wm)
        for x in (-.072,.072):beam((x,.046,0),(x,.23,0),.009,dw)
        for j in (-1,1):x=j*.072;m.fut((x*s,.075*s,0),(x*s,.165*s,0),.035*s,.035*s,c,ÉTOFFE,16)
        beam((-.115,.23,0),(.115,.23,0),.01,wm)
    elif kind=='cloth_clips':
        box(0,.013,0,.25,.026,.17,wm)
        for j in range(4):
            x=(j-1.5)*.056;box(x,.049,0,.035,.034,.145,dw,BOIS,.004);box(x,.081,-.025,.035,.025,.095,c,BOIS,.004);ring(x,.079,.0,.013,.003,wm,FER)
    elif kind=='swatches':
        box(0,.017,0,.24,.034,.18,wm)
        for j in range(4):x=(j-1.5)*.049;box(x,.055+.006*j,0,.054,.034,.143,colors[j],ÉTOFFE,.006);box(x,.074+.006*j,.055,.038,.004,.021,iv,ÉTOFFE,.001)
    elif kind=='fruit_crates':
        C.crate(m,.27*s,.21*s,.10*s,wm)
        for j in range(5):x=(j%3-1)*.075;z=(j//3-.5)*.073;ball(x,.105,z,.031,.033,.031,c if j%2 else iv,ÉMAIL);beam((x,.135,z),(x,.15,z),.003,dw)
    elif kind=='food_skewers':
        C.plate(m,iv,k,s,False)
        for j in (-1,1):
            x=j*.055;beam((x,.05,-.10),(x,.05,.108),.004,wm)
            for i in range(4):box(x,.064,(i-1.5)*.047,.037,.036,.033,c if i%2 else iv,ÉMAIL,.008)
    elif kind=='dumplings':
        C.plate(m,iv,k,s,True)
        for j in range(5):a=tau*j/5;ball(.065*cos(a),.086,.065*sin(a),.032,.026,.032,'dcbf88',ÉMAIL);ball(.065*cos(a),.111,.065*sin(a),.013,.008,.013,wm,ÉMAIL)
    elif kind=='herb_rolls':
        box(0,.015,0,.25,.03,.17,wm)
        for j in (-1,0,1):
            x=j*.072;ball(x,.064,0,.031,.040,.062,'b58a54',ÉMAIL)
            for dz in (-.018,.018):box(x,.103,dz,.041,.006,.012,c,ÉMAIL,.002)
    elif kind=='flower_cookies':
        box(0,.016,0,.26,.032,.20,wm)
        for j in (-1,1):
            x=j*.064;ball(x,.052,0,.035,.016,.035,'be945b',ÉMAIL)
            for i in range(5):a=tau*i/5;ball(x+.028*cos(a),.050,.028*sin(a),.015,.014,.015,iv,ÉMAIL)
            ball(x,.066,0,.012,.004,.012,c,ÉMAIL)
    elif kind=='ale_mugs':
        tour(m,(0,0,0),[(0,.069*s),(.025*s,.078*s),(.15*s,.078*s),(.15*s,.065*s),(.025*s,.058*s)],wm,BOIS,20,boucher=True)
        for y in (.035,.125):ring(0,y,0,.078,.006,dw,FER)
        cord([(.074,.035,0),(.121,.055,0),(.125,.105,0),(.074,.13,0)],.009,wm,BOIS)
    elif kind=='decor_chains':
        box(0,.016,0,.25,.032,.17,wm)
        for j in range(7):
            x=(j-3)*.033;z=.017*sin(j*.7);ring(x,.042+(j%2)*.007,z,.022,.004,dw,FER)
        ball(-.105,.04,0,.023,.012,.018,c,LAITON)
    elif kind=='scrubbing_stones':
        box(0,.015,0,.25,.030,.17,wm)
        for j in (-1,1):
            x=j*.066;ball(x,.056,0,.058,.031,.067,dw,GRÈS)
            for i in range(4):beam((x-.042,.078,(i-1.5)*.027),(x+.042,.078,(i-1.5)*.027),.0025,c,GRÈS)
    else:raise ValueError('unknown V6 stock '+kind)


def construire(row,profile,cle=None):
    stock=V5.stock_v5;old_bed=C.bed_local;V5.stock_v5=stock_v6
    # For very small three-level shells, use a real single bed rather than
    # weaken any stair/foot/capsule margin. Scoped dimensions keep V2 join patch.
    compact=(int(row['storeys'])==3 and float(row['shell_width'])<12.3 and float(row['shell_depth'])<9.1)
    if compact:
        def single(m,w,d,h):return old_bed(m,.94,2.02,h)
        C.bed_local=single
    try:return V51.construire(row,profile,cle)
    finally:V5.stock_v5=stock;C.bed_local=old_bed
