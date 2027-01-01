"""Additional original commerce families for the second batch. No real address.
Uses pinned V1 common assets/layout and shared tronc; only new stocks, apparatus
and a narrowly corrected headboard style differ. Scoped wrapper, separate process.
"""
from math import pi,tau,sin,cos
import commerce_v1 as C
from profils import tour
from interieurs_001_batch_tronc import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,VITRE,melange


def stock_v2(m,k,s=1.):
    p=C.P;kind=p['stock'];colors=(C.ACC,C.SEC,C.WARM,C.IVORY,C.DARK);c=colors[(k+C.V)%len(colors)];iv=C.IVORY;dark=C.DARK;warm=C.WARM
    def box(x,y,z,w,h,d,col,mat=BOIS,bevel=.014):C.plank(m,x*s,y*s,z*s,w*s,h*s,d*s,col,mat,bevel*s)
    def sphere(x,y,z,r,col,mat=ÉMAIL):m.boule((x*s,y*s,z*s),tuple(v*s for v in r),col,mat,12,6)
    def tube(x0,y0,z0,x1,y1,z1,r,col,mat=BOIS):m.poutre((x0*s,y0*s,z0*s),(x1*s,y1*s,z1*s),r*s,col,mat)
    if kind=='amphores':
        r=.135;h=.41+.03*(k%2);tour(m,(0,0,0),[(0,.080*s),(.055*s,r*.8*s),(.17*s,r*s),(.29*s,r*.8*s),(.35*s,.052*s),(h*s,.055*s)],c,ÉMAIL,20,boucher=True);m.fut((0,h*s-.005*s,0),(0,h*s+.025*s,0),.058*s,.051*s,warm,BOIS,16)
        for sg in (-1,1):m.courbe([(sg*.052*s,.35*s,0),(sg*.16*s,.32*s,0),(sg*.17*s,.19*s,0),(sg*.115*s,.15*s,0)],.017*s,c,ÉMAIL,8)
    elif kind=='pickles':
        C.jar(m,c,k,s,'jar');
        for j in range(3):box((j-1)*.025,.15,.13,.012,.09,.014,C.ACC,ÉMAIL,.004)
        m.couronne(0,.27*s,0,.117*s,.010*s,C.SEC,ÉTOFFE,16)
    elif kind=='dried_berries':
        box(0,.035,0,.28,.07,.22,warm);box(0,.082,-.095,.27,.12,.028,C.ACC);box(0,.082,.095,.27,.12,.028,C.ACC)
        for i in range(9):sphere((i%3-1)*.077,.095,(i//3-1)*.065,(.035,.035,.03),C.ACC if i%2 else C.DARK)
    elif kind=='nuts':
        C.plate(m,iv,k,s,True)
        for i in range(7):a=tau*i/7;sphere(.086*cos(a),.092,.086*sin(a),(.044,.035,.032),warm);tube(.086*cos(a)-.026,.111,.086*sin(a),.086*cos(a)+.026,.109,.086*sin(a),.004,dark)
    elif kind=='pulses':
        tour(m,(0,0,0),[(0,.10*s),(.035*s,.15*s),(.20*s,.16*s),(.21*s,.14*s),(.20*s,.12*s),(.07*s,.09*s)],c,ÉTOFFE,18,boucher=True)
        for i in range(12):a=i*tau/12;sphere(.088*cos(a),.16,.088*sin(a),(.027,.025,.023),iv if i%2 else warm)
    elif kind=='eggs':
        C.basket(m,warm,k,s*.88)
        for i in range(5):a=tau*i/5;sphere(.065*cos(a),.17,.065*sin(a),(.038,.055,.038),iv if i%2 else 'b99f77')
    elif kind=='dairy':
        C.jar(m,iv,k,s,'jug');m.couronne(0,.155*s,0,.133*s,.012*s,C.ACC,ÉMAIL,18);box(0,.18,.13,.12,.08,.016,C.SEC,ÉTOFFE,.005)
    elif kind in ('fish','fish_dried'):
        scale=.7 if kind=='fish_dried'else 1.;sphere(0,.055*scale,0,(.175,.055*scale,.075*scale),c)
        # Two triangular tail lobes and fins are actual low-profile geometry, not an image.
        for sg in (-1,1):m.face([(.145*s,.055*s*scale,0),(.235*s,.055*s*scale,sg*.075*s*scale),(.215*s,.079*s*scale,0)],dark,ÉMAIL)
        sphere(-.11,.064*scale,.052*scale,(.014,.014,.009),dark);sphere(-.11,.064*scale,-.052*scale,(.014,.014,.009),dark)
        for j in range(3):tube((j-1)*.03,.095*scale,-.027*scale,(j-1)*.03+.018,.093*scale,.027*scale,.004,iv,ÉMAIL)
    elif kind=='roots':
        for j in (-1,1):
            x=j*.045;m.fut((x*s,.034*s,-.14*s),(x*s,.048*s,.11*s),.025*s,.045*s,'b66b3c',ÉMAIL,12)
            for k0 in (-1,0,1):tube(x,.048,.10,x+k0*.035,.125,.18,.006,C.ACC)
    elif kind=='candy':
        for j in (-1,0,1):
            x=j*.072;m.courbe([(x*s,.04*s,-.11*s),(x*s,.04*s,.101*s),(x*s,.07*s,.15*s),((x+.05)*s,.10*s,.11*s)],.022*s,[C.ACC,iv,C.SEC][j+1],ÉMAIL,8)
            for z in (-.08,-.03,.02,.07):m.courbe([((x-.017)*s,.045*s,z*s),(x*s,.061*s,(z+.009)*s),((x+.017)*s,.045*s,(z+.018)*s)],.007*s,iv,ÉMAIL,5)
    elif kind=='candied':
        C.plate(m,iv,k,s)
        for i in range(5):a=tau*i/5;m.fut((.065*s*cos(a),.035*s,.065*s*sin(a)),(.065*s*cos(a),.062*s,.065*s*sin(a)),.044*s,.038*s,c,ÉMAIL,10);sphere(.065*cos(a),.063,.065*sin(a),(.018,.006,.018),iv)
    elif kind=='pies':
        m.fut((0,0,0),(0,.105*s,0),.165*s,.17*s,warm,ÉMAIL,20);m.fut((0,.104*s,0),(0,.127*s,0),.17*s,.16*s,c,ÉMAIL,20)
        for j in range(5):box(0,.129,(j-2)*.052,.24,.018,.019,iv,ÉMAIL,.004)
        for j in range(5):box((j-2)*.052,.141,0,.019,.018,.24,warm,ÉMAIL,.004)
    elif kind=='noodles':
        for i in range(5):m.courbe([((i-2)*.024*s,.022*s,-.15*s),((i-2)*.024*s,.026*s,.15*s)],.009*s,iv,ÉMAIL,6)
        for z in (-.07,.07):box(0,.025,z,.13,.032,.035,C.ACC,ÉTOFFE,.006)
    elif kind=='porridge':
        C.plate(m,c,k,s,True);m.fut((0,.025*s,0),(0,.083*s,0),.10*s,.128*s,'c6ae7d',ÉMAIL,16)
        for i in range(4):sphere(.07*cos(i*tau/4),.088,.07*sin(i*tau/4),(.021,.008,.019),C.SEC)
    elif kind=='flatcakes':
        for i in range(3):m.fut((0,(.016+i*.027)*s,0),(0,(.039+i*.027)*s,0),(.145-i*.007)*s,(.145-i*.007)*s,warm if i%2 else c,ÉMAIL,22)
        box(0,.107,0,.06,.02,.055,iv,ÉMAIL,.007)
    elif kind=='picnic':
        C.basket(m,warm,k,s)
        for i in (-1,1):sphere(i*.05,.19,0,(.042,.05,.043),c)
        box(0,.17,.045,.095,.05,.055,iv,ÉTOFFE,.01)
    elif kind=='parcels':
        box(0,.07,0,.27,.14,.21,c,ÉTOFFE,.015);box(0,.072,0,.027,.145,.215,iv,ÉTOFFE,.004);box(0,.145,0,.275,.012,.026,iv,ÉTOFFE,.003);sphere(0,.154,0,(.018,.009,.018),C.ACC)
    elif kind=='cloaks':
        box(0,.025,0,.23,.05,.28,c,ÉTOFFE,.018);box(-.045,.066,0,.13,.05,.27,C.SEC,ÉTOFFE,.018);box(.055,.105,0,.10,.045,.26,c,ÉTOFFE,.015);box(0,.137,0,.25,.018,.04,iv,ÉTOFFE,.004)
    elif kind=='bedrolls':
        m.fut((-.18*s,.105*s,0),(.18*s,.105*s,0),.10*s,.10*s,c,ÉTOFFE,22)
        for x in (-.115,.115):m.courbe([(x*s,.105*s+.103*s*cos(i*tau/20),.103*s*sin(i*tau/20))for i in range(21)],.014*s,dark,ÉTOFFE,7)
        m.courbe([(.20*s,.10*s+.068*s*cos(i*tau/20),.068*s*sin(i*tau/20))for i in range(21)],.012*s,iv,ÉTOFFE,6)
    elif kind=='buckles':
        for j in (-1,1):
            x=j*.075;box(x,.015,0,.10,.03,.13,c,ÉTOFFE,.006)
            for dx in (-.047,.047):box(x+dx,.033,0,.014,.024,.10,warm,LAITON,.003)
            for z in (-.046,.046):box(x,.033,z,.10,.024,.014,warm,LAITON,.003)
            tube(x,.045,-.035,x,.045,.038,.007,dark,LAITON)
    elif kind=='gloves':
        for j in (-1,1):
            x=j*.075;sphere(x,.035,0,(.052,.035,.08),c,ÉTOFFE)
            for k0 in range(4):m.fut(((x+(k0-1.5)*.021)*s,.029*s,-.05*s),((x+(k0-1.5)*.021)*s,.025*s,-(.11-abs(k0-1.4)*.009)*s),.012*s,.010*s,c,ÉTOFFE,10)
            sphere(x+j*.052,.03,-.015,(.024,.025,.04),c,ÉTOFFE);box(x,.034,.078,.10,.06,.055,C.SEC,ÉTOFFE,.012)
    elif kind=='hoods':
        tour(m,(0,0,0),[(0,.14*s),(.03*s,.15*s),(.11*s,.14*s),(.19*s,.085*s),(.24*s,.015*s)],c,ÉTOFFE,16,boucher=True);m.couronne(0,.035*s,0,.15*s,.011*s,iv,ÉTOFFE,18);box(0,.07,.134,.05,.08,.028,C.SEC,ÉTOFFE,.008)
    elif kind=='ceramic_parts':
        C.plate(m,c,k,s*.85,True)
        with m.repere(.15*s,0,0):m.face([(0,.005*s,0),(.12*s,.005*s,.03*s),(.055*s,.045*s,-.085*s)],iv,ÉMAIL)
        m.courbe([(-.07*s,.018*s,0),(-.012*s,.035*s,-.015*s),(.015*s,.081*s,-.075*s)],.005*s,warm,LAITON,5)
    elif kind=='lamp_parts':
        C.jar(m,c,k,s*.72,'flask');
        for j in (-1,1):box(j*.13,.025,.04,.05,.05,.15,iv,ÉTOFFE,.008);m.courbe([(j*.13*s,.03*s,.1*s),(j*.13*s,.07*s,.14*s)],.010*s,dark,ÉTOFFE,5)
    elif kind=='map_cases':
        m.fut((-.18*s,.067*s,0),(.18*s,.067*s,0),.067*s,.067*s,c,BOIS,20)
        for x in (-.19,.19):m.fut(((x-.021)*s,.067*s,0),((x+.021)*s,.067*s,0),.076*s,.076*s,warm,BOIS,20)
        for x in (-.11,.11):m.courbe([(x*s,.067*s+.074*s*cos(i*tau/16),.074*s*sin(i*tau/16))for i in range(17)],.010*s,dark,ÉTOFFE,6)
    elif kind=='glasses':
        # Actual glass vessel with closed lower profile and cavity.
        tour(m,(0,0,0),[(0,.055*s),(.02*s,.061*s),(.20*s,.083*s),(.21*s,.081*s),(.209*s,.071*s),(.03*s,.049*s),(.025*s,.004*s)],c,VITRE,24,boucher=True);m.couronne(0,.028*s,0,.059*s,.006*s,warm,LAITON,20)
    elif kind=='table_linen':
        box(0,.026,0,.29,.052,.23,c,ÉTOFFE,.015);box(.012,.065,.01,.27,.03,.21,iv,ÉTOFFE,.010)
        for j in (-1,0,1):box(j*.06,.082,0,.012,.009,.19,C.ACC,ÉTOFFE,.002)
        for i in range(4):box((i-1.5)*.05,.072,.118,.027,.012,.028,iv,ÉTOFFE,.003)
    elif kind=='toys':
        box(0,.021,0,.28,.042,.25,warm,BOIS,.010)
        for i in range(6):
            x=(i%3-1)*.075;z=(i//3-.5)*.09;m.fut((x*s,.041*s,z*s),(x*s,.087*s,z*s),.024*s,.015*s,[c,iv,dark][i%3],BOIS,8);sphere(x,.10,z,(.017,.018,.017),[c,iv,dark][i%3],BOIS)
    elif kind=='seedlings':
        tour(m,(0,0,0),[(0,.075*s),(.02*s,.08*s),(.15*s,.115*s),(.16*s,.111*s),(.145*s,.099*s),(.055*s,.064*s)],'a97558',ÉMAIL,16,boucher=True)
        m.fut((0,.12*s,0),(0,.15*s,0),.085*s,.096*s,dark,GRÈS,16)
        for j in (-1,0,1):tube(0,.149,0,j*.06,.32,.025*j,.009,C.ACC)
        for j in (-1,0,1):sphere(j*.062,.29,.023*j,(.041,.062,.025),C.ACC,ÉTOFFE)
    else:raise ValueError('Unknown V2 commerce stock: '+kind)


def apparatus_v2(m,w,d,h,typ):
    # The service counter adapts actual motif/assemblage, not a reskin of all V1 props.
    equiv={'oil_press':'pressoir','seal_counter':'moulage','roasting':'foyer','measure_bins':'mesure','wash_tub':'mortier','large_pot':'cuivre','pie_worktop':'moulage','griddle':'foyer','repair_counter':'casier','glass_display':'balance','egg_stand':'casier','toy_display':'casier'}
    if typ in equiv:return C._v2_base_apparatus(m,w,d,h,equiv[typ])
    C.legs(m,w,d,.73,C.V+1);C.plank(m,0,.79,0,w,.12,d,C.WARM,BOIS,.026);y=.85
    if typ in ('packing','wrapping','cloth_table'):
        C.plank(m,0,y+.016,0,w*.71,.032,d*.70,C.SEC,ÉTOFFE,.008)
        m.fut((-.30,y+.06,.22),(.30,y+.06,.22),.056,.056,C.IVORY,ÉTOFFE,16)
        for j in (-1,1):
            with m.repere(j*w*.22,y+.031,0):stock_v2(m,C.V+j,.77)
        m.courbe([(-.36,y+.041,-.23),(0,y+.041,-.31),(.31,y+.041,-.21)],.009,C.DARK,ÉTOFFE,6)
    elif typ=='churn':
        tour(m,(0,y,0),[(0,.17),(.05,.23),(.42,.21),(.45,.17)],C.WOOD,BOIS,22,boucher=True)
        for q in (.06,.26,.41):m.couronne(0,y+q,0,.218,.019,C.DARK,FER,20)
        m.fut((0,y+.41,0),(0,y+.48,0),.20,.20,C.WARM,BOIS,18);m.poutre((0,y+.46,0),(0,y+.78,0),.038,C.DARK,BOIS);m.poutre((-.18,y+.77,0),(.18,y+.77,0),.035,C.WARM,BOIS)
    elif typ=='fish_counter':
        C.plank(m,0,y+.06,0,w*.83,.12,d*.83,'9fafa9',GRÈS,.027)
        for x in (-w*.37,w*.37):C.plank(m,x,y+.14,0,.10,.14,d*.77,C.DARK,BOIS,.017)
        for j in (-1,0,1):
            with m.repere(j*w*.23,y+.12,.02):stock_v2(m,C.V+j,.85)
    elif typ in ('drying_rack','cloak_rack'):
        for x in (-w*.42,w*.42):C.plank(m,x,y+.37,0,.10,.74,.12,C.DARK,BOIS,.02)
        C.plank(m,0,y+.73,0,w*.90,.11,.14,C.WARM,BOIS,.019)
        for j in range(4):
            x=(j-1.5)*w*.19;m.courbe([(x,y+.69,0),(x,y+.53,0),(x+.025,y+.50,0)],.012,C.DARK,FER,6)
            with m.repere(x,y+.43,0,pi/2):stock_v2(m,j,.50)
    elif typ in ('glove_forms','case_mandrels','wick_table'):
        for j in (-1,1):
            x=j*w*.24;C.plank(m,x,y+.07,0,.32,.14,.34,C.DARK,BOIS,.019)
            with m.repere(x,y+.14,0):stock_v2(m,C.V+j,.91)
        m.courbe([(-.25,y+.052,.24),(.08,y+.052,.24),(.31,y+.052,.16)],.014,C.SEC,ÉTOFFE,6)
    elif typ=='candy_trays':
        for j in (-1,1):
            with m.repere(j*w*.23,y,0):C.crate(m,w*.41,d*.78,.13,C.ACC);stock_v2(m,C.V+j,.88)
    elif typ=='potting_table':
        C.plank(m,0,y+.07,0,w*.82,.14,d*.78,'776449',BOIS,.017)
        for j in (-1,0,1):
            with m.repere(j*w*.24,y+.14,0):stock_v2(m,C.V+j,.9)
    else:raise ValueError('Unknown V2 apparatus: '+typ)


def bed_v2(m,w,d,h):
    # V1 pinned and unchanged. Style 1 had a prospective 35 mm rail/slat gap:
    # preserve the rest of the model, extend ONLY the slats by 37 mm to engage 2 mm.
    if C.V%3!=1:return C._v2_base_bed(m,w,d,h)
    base=C.plank
    def corrected(obj,x,y,z,ww,hh,dd,col,mat=BOIS,bevel=.02):
        if abs(ww-.075)<1e-8 and abs(hh-.61)<1e-8 and abs(dd-.09)<1e-8:
            y+=.0185;hh+=.037
        return base(obj,x,y,z,ww,hh,dd,col,mat,bevel)
    C.plank=corrected
    try:return C._v2_base_bed(m,w,d,h)
    finally:C.plank=base


def construire(row,profile,cle=None):
    # Explicit, temporary process-local extension; pinned V1 itself stays byte-identical.
    old_stock,old_app,old_bed=C.object_stock,C.apparatus,C.bed_local
    C._v2_base_apparatus=old_app;C._v2_base_bed=old_bed;C.object_stock=stock_v2;C.apparatus=apparatus_v2;C.bed_local=bed_v2
    try:return C.construire(row,profile,cle)
    finally:
        C.object_stock=old_stock;C.apparatus=old_app;C.bed_local=old_bed
        del C._v2_base_apparatus,C._v2_base_bed
