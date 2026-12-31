# Native per-address body. Constants CLE, ID, W, D, LEVELS, VOLS, etc. inserted
# by lot builder only after registry reservation; P is one immutable profile.
from math import pi,tau,sin,cos
import math
import interieurs_001_batch_tronc as T
from interieurs_001_batch_tronc import Interieur, poser_auto, chemin, suspension, BOIS, CHAUX, BLOC, GRÈS, FER, LAITON, ÉTOFFE, ÉMAIL, PLEIN, LAMPE, VITRE, melange
from profils import tour
from mobilier_variantes import Meuble,Palette,placer

def configurer(row,profile):
    global P,WARM,WOOD,DARK,ACC,SEC,WALL,V,IVORY,PAL
    P=dict(profile);WARM=P['warm'];WOOD=P['wood'];DARK=P['dark'];ACC=P['accent'];SEC=P['secondary'];WALL=P['wall'];V=P['variant'];IVORY='e8d9ba'
    PAL=Palette(WOOD,WARM,ACC,SEC,DARK,IVORY)
    shell=T.MaisonSpec.from_row(row);T.configurer_coque(shell,V,(WALL,IVORY),ACC,'commerce')
    for key in ('CLE','ID','W','D','H','U','SX','SY','SZ','DW','DH','X','FRONT','BACK','XL','XR','ZL','ZR','LEVELS','VOLS','BOIS_FENETRE','SEUIL','DEHORS','CX','MODEL'):
        globals()[key]=getattr(T,key)
    return CLE

def plank(m,x,y,z,w,h,d,c,mat=BOIS,bevel=.02):m.taille_douce((x,y,z),(w,h,d),c,mat,coupe=min(bevel,w*.21,h*.21,d*.21))
def jar(m,c,k,s=1.,kind='jar'):
    # True closed contents, body and cap; silhouettes differ by product family.
    if kind=='flask': r,h=.115*s,(.41+.04*(k%3))*s;shape=[(0,r*.62),(.055*s,r*.90),(h*.40,r),(h*.69,r*.55),(h*.82,r*.28),(h,r*.30)];neck=r*.31
    elif kind=='jug': r,h=.13*s,.34*s;shape=[(0,r*.72),(.055*s,r),(.22*s,r*.91),(.29*s,r*.53),(h,r*.65)];neck=r*.65
    else:r,h=(.12+.016*(k%3))*s,(.27+.045*(k%3))*s;shape=[(0,r*.87),(.035*s,r),(h*.7,r),(h*.88,r*.84),(h,r*.81)];neck=r*.84
    tour(m,(0,0,0),shape,c,ÉMAIL,16,boucher=True,nuance=.025)
    m.fut((0,h-.006*s,0),(0,h+.035*s,0),neck,neck*.87,WARM,BOIS,14)
    if kind=='jug':
        m.courbe([(r*.56,.30*s,0),(r*1.41,.27*s,0),(r*1.54,.15*s,0),(r*.82,.09*s,0)],.020*s,c,ÉMAIL,7)
    else:
        plank(m,0,h*.44,r*.88,.11*s,.07*s,.02*s,IVORY,ÉTOFFE,.008*s)
        for q in (-.023,.023):plank(m,q*s,h*.44,r*.98,.012*s,.035*s,.009*s,DARK,BOIS,.003*s)

def sack(m,c,k,s=1.):
    r=(.15+.018*(k%3))*s;h=(.30+.055*(k%2))*s
    tour(m,(0,0,0),[(0,r*.70),(.055*s,r),(h*.66,r*.95),(h*.85,r*.51),(h,r*.32)],c,ÉTOFFE,14,boucher=True,nuance=.035)
    m.couronne(0,h*.87,0,r*.48,.011*s,DARK,ÉTOFFE,14)
    for j in range(3):plank(m,(j-1)*.025*s,h*.50,r*.94,.012*s,.105*s,.011*s,SEC,ÉTOFFE,.002*s)

def plate(m,c,k,s=1.,bowl=False):
    r=.18*s; h=.11*s if bowl else .045*s
    # Closed bottom + actual interior wall; no coplanar top disk across opening.
    tour(m,(0,0,0),[(0,.075*s),(.016*s,r*.62),(h,r),(h+.012*s,r*.95),(h-.005*s,r*.82),(.025*s,r*.52),(.022*s,.004*s)],c,ÉMAIL,20,boucher=True)

def bundle(m,c,k,s=1.):
    for j in range(5+k%3):
        a=j*tau/(5+k%3);x=.055*s*cos(a);z=.055*s*sin(a)
        m.poutre((x,0,z),(x*1.5,.30*s,z*1.5),.012*s,DARK,BOIS)
        m.boule((x*1.5,.26*s,z*1.5),(.05*s,.105*s,.042*s),c,ÉTOFFE,8,5)
    m.couronne(0,.086*s,0,.065*s,.010*s,SEC,ÉTOFFE,12)

def edible(m,kind,c,k,s=1.):
    if kind=='pains':
        m.boule((0,.091*s,0),(.18*s,.092*s,.102*s),c,ÉMAIL,16,8)
        for z in (-.045,.0,.045):m.courbe([(-.10*s,.17*s,z*s),(0,.184*s,z*s+.02*s),(.10*s,.17*s,z*s)],.008*s,IVORY,ÉMAIL,5)
    elif kind=='gateaux':
        m.fut((0,0,0),(0,.12*s,0),.14*s,.156*s,c,ÉMAIL,18)
        m.fut((0,.119*s,0),(0,.14*s,0),.156*s,.145*s,IVORY,ÉMAIL,18)
        for j in range(5):a=tau*j/5;m.boule((.075*s*cos(a),.154*s,.075*s*sin(a)),(.025*s,.025*s,.025*s),ACC,ÉMAIL,10,5)
    elif kind=='fromages':
        # Half wheel / wedge alternates with flat whole wheel, color rind and cut face.
        m.fut((0,0,0),(0,.11*s,0),.17*s,.17*s,c,ÉMAIL,14+k%3*3)
        m.couronne(0,.022*s,0,.166*s,.016*s,WARM,ÉMAIL,16)
        for i in range(4):m.boule((.06*s*cos(i*tau/4),.112*s,.06*s*sin(i*tau/4)),(.019*s,.004*s,.016*s),SEC,ÉMAIL,8,4)
    elif kind=='fumaisons':
        m.boule((0,.075*s,0),(.095*s,.075*s,.19*s),c,ÉMAIL,12,7)
        for z in (-.105,0,.105):m.courbe([(-.09*s,.08*s,z*s),(0,.155*s,z*s),(.09*s,.08*s,z*s)],.008*s,IVORY,ÉTOFFE,6)
    elif kind=='fruits':
        m.boule((0,.125*s,0),(.126*s,.126*s,.125*s),c,ÉMAIL,13+k%3,6)
        m.poutre((0,.24*s,0),(.013*s,.283*s,0),.012*s,DARK,BOIS)
        m.face([(0,.265*s,0),(.105*s,.283*s,.02*s),(.05*s,.28*s,.065*s)],ACC,ÉTOFFE)
    elif kind=='champignons':
        m.fut((0,0,0),(0,.17*s,0),.042*s,.032*s,IVORY,ÉMAIL,10)
        m.boule((0,.18*s,0),(.14*s,.067*s,.135*s),c,ÉMAIL,14,7)
        for j in range(3):m.boule((.06*s*cos(j*tau/3),.238*s,.06*s*sin(j*tau/3)),(.015*s,.006*s,.018*s),IVORY,ÉMAIL,8,4)
    else:
        plate(m,IVORY,k,s,bowl=(kind=='soupes'))
        if kind=='soupes':m.fut((0,.025*s,0),(0,.078*s,0),.10*s,.115*s,c,ÉMAIL,16)
        else:
            for i in range(5):a=i*tau/5;m.boule((.08*s*cos(a),.052*s,.08*s*sin(a)),(.035*s,.025*s,.03*s),[c,ACC,SEC][i%3],ÉMAIL,9,5)

def folded(m,c,k,s=1.,kind='linge'):
    w=(.23+.03*(k%3))*s;d=.18*s
    if kind=='courrier':
        plank(m,0,.025*s,0,w,.05*s,d,c,ÉTOFFE,.008*s);m.face([(-w*.5,.051*s,-d*.5),(w*.5,.051*s,-d*.5),(0,.051*s,.035*s)],IVORY,ÉTOFFE);m.boule((0,.057*s,.035*s),(.036*s,.007*s,.027*s),ACC,ÉMAIL,10,5)
    elif kind in ('rubans','tissus'):
        m.fut((-.18*s,.086*s,0),(.18*s,.086*s,0),.085*s,.085*s,c,ÉTOFFE,18)
        for x in (-.15,.15):m.courbe([(x*s,.086*s+.088*s*cos(j*tau/16),.087*s*sin(j*tau/16)) for j in range(17)],.007*s,SEC,ÉTOFFE,6)
    else:
        for j in range(3+k%2):plank(m,0,(j+.5)*.043*s,0,w-.017*j*s,.043*s,d,c if j%2==0 else IVORY,ÉTOFFE,.012*s)
        plank(m,0,.065*s,0,.032*s,.13*s,d+.007*s,ACC,ÉTOFFE,.003*s)

def basket(m,c,k,s=1.):
    r=.16*s;h=.19*s;tour(m,(0,0,0),[(0,r*.70),(.025*s,r*.90),(h,r),(h+.013*s,r*.96),(h-.004*s,r*.84),(.026*s,r*.58)],c,BOIS,18,boucher=True)
    for j in range(4):m.couronne(0,.04*s+j*.04*s,0,r*(.82+j*.05),.009*s,DARK,BOIS,18)
    m.courbe([(r*cos(i*pi/12),h+.12*s*sin(i*pi/12),0)for i in range(13)],.018*s,WARM,BOIS,8)

def object_stock(m,k,s=1.):
    kind=P['stock'];colors=(ACC,SEC,WARM,IVORY,DARK);c=colors[(k+V)%len(colors)]
    if kind in ('fioles','miel','confitures','jus','tasses','jarres'):
        if kind=='tasses':plate(m,c,k,s,True)
        else:jar(m,c,k,s,'flask' if kind=='fioles' else 'jug' if kind in ('jus','jarres') else 'jar')
    elif kind in ('sel','grains','epices','sacs','provisions'):sack(m,c,k,s)
    elif kind in ('herbes','the'):bundle(m,c,k,s)
    elif kind in ('pains','gateaux','fromages','fumaisons','fruits','champignons','plats','soupes','repas'):edible(m,kind,c,k,s)
    elif kind in ('linge','courrier','papier','rubans','tissus'):folded(m,c,k,s,kind)
    elif kind=='paniers':basket(m,c,k,s)
    elif kind=='vaisselle':plate(m,c,k,s,k%2==0)
    elif kind=='cadrans':
        m.fut((0,0,0),(0,.045*s,0),.145*s,.145*s,DARK,BOIS,24);m.fut((0,.044*s,0),(0,.055*s,0),.127*s,.127*s,IVORY,ÉMAIL,24)
        m.couronne(0,.057*s,0,.136*s,.009*s,WARM,LAITON,24)
        for j in range(8):
            a=j*tau/8;m.poutre((.10*s*cos(a),.058*s,.10*s*sin(a)),(.119*s*cos(a),.058*s,.119*s*sin(a)),.008*s,ACC,BOIS)
        for a,l in ((pi*.18+k*.31,.106),(pi*.81+k*.31,.072)):m.poutre((0,.063*s,0),(l*s*cos(a),.063*s,l*s*sin(a)),.009*s,DARK,LAITON)
    elif kind=='bougies':
        h=(.19+.075*(k%3))*s;m.fut((0,0,0),(0,h,0),.052*s,.045*s,c,ÉMAIL,14);m.poutre((0,h,0),(0,h+.018*s,0),.01*s,DARK,BOIS)
    elif kind=='savons':
        plank(m,0,.044*s,0,.19*s,.088*s,.12*s,c,ÉMAIL,.024*s)
        m.courbe([(-.065*s,.09*s,0),(0,.09*s,.035*s),(.065*s,.09*s,0)],.007*s,IVORY,ÉMAIL,5)
    else:sack(m,c,k,s)

def stock_row(m,w,y,z,count,seed=0,s=1.):
    for j in range(count):
        x=(j-(count-1)/2)*(w/(count+.25));
        with m.repere(x,y,z,((j+seed)%3-1)*.10):object_stock(m,j+seed,s)

def legs(m,w,d,h,kind):
    # Six construction variants, not merely recolored. All feet penetrate floor at most 1mm.
    if kind%3==0:
        for x in (-w*.40,w*.40):
            for z in (-d*.38,d*.38):plank(m,x,(h-.001)/2,z,.12,h+.001,.13,DARK,BOIS,.024)
    elif kind%3==1:
        for x in (-w*.40,w*.40):plank(m,x,(h-.001)/2,0,.16,h+.001,d*.91,WOOD,BOIS,.025)
        plank(m,0,h*.32,0,w*.84,.11,.15,DARK,BOIS,.025)
    else:
        for x in (-w*.37,w*.37):
            for z in (-d*.36,d*.36):m.poutre((x,-.001,z),(x*.89,h,z*.68),.105,DARK,BOIS)
            plank(m,x,h*.36,0,.12,.08,d*.76,WOOD,BOIS,.014)
        plank(m,0,h*.36,0,w*.75,.11,.12,WOOD,BOIS,.018)

def crate(m,w,d,h,c):
    plank(m,0,.029,0,w,.058,d,WARM,BOIS,.014)
    for x in (-w*.47,w*.47):plank(m,x,h*.50,0,.075,h,d,c,BOIS,.012)
    for z in (-d*.47,d*.47):plank(m,0,h*.50,z,w-.08,h,.075,c,BOIS,.012)

def display(m,w,d,h,kind):
    # Display silhouettes distinguish shelves, drawers, cabinet, market bins and glass case.
    leg_kind=V%3;high=kind in ('rayonnage','tiroirs','cabinet','casiers');
    if high:
        for x in (-w*.46,w*.46):plank(m,x,h*.5,0,.12,h,d,WOOD,BOIS,.022)
        plank(m,0,h*.5,-d*.44,w-.12,h,.07,DARK,BOIS,.014)
        levels=(.15,h*.37,h*.64,h-.08)
        for y in levels:plank(m,0,y,0,w,.085,d,WARM,BOIS,.018)
        for i,y in enumerate(levels[:-1]):
            if kind=='tiroirs' and i<2:
                for j in range(3):
                    x=(j-1)*w*.29;plank(m,x,y+.17,.03,w*.27,.24,d*.85,ACC,BOIS,.018);m.boule((x,y+.17,d*.49),(.032,.025,.025),WARM,LAITON,10,5)
            elif kind=='casiers':
                for j in (-1,1):plank(m,j*w*.17,y+.20,-d*.13,.06,.37,d*.72,ACC,BOIS,.012)
                stock_row(m,w*.75,y+.043,d*.05,3,i+V,.72)
            elif kind=='cabinet' and i==0:
                for j in (-1,1):plank(m,j*w*.23,y+.19,.03,w*.43,.29,d*.88,ACC,BOIS,.018);m.boule((j*w*.23,y+.21,d*.48),(.03,.025,.02),WARM,LAITON,10,5)
            else:stock_row(m,w*.78,y+.043,d*.04,min(4,max(2,int(w/.39))),i+V,.72+.035*(V%3))
        plank(m,0,h-.055,d*.41,w+.06,.11,.12,ACC,BOIS,.021)
        if kind=='cabinet':
            for x in (-w*.31,w*.31):plank(m,x,h*.83,d*.46,.055,.34,.065,ACC,BOIS,.012)
    else:
        top=h-.11;legs(m,w,d,top,leg_kind);plank(m,0,top+.055,0,w,.11,d,WARM,BOIS,.027)
        if kind=='bacs':
            for j in (-1,1):
                with m.repere(j*w*.24,h,0):crate(m,w*.45,d*.87,.18,ACC);stock_row(m,w*.33,.057,0,2,j+V,.77)
        elif kind=='vitrine':
            for x in (-w*.43,w*.43):
                for z in (-d*.40,d*.40):plank(m,x,h+.19,z,.055,.38,.055,WOOD,BOIS,.011)
            plank(m,0,h+.39,0,w,.065,d,WARM,BOIS,.014)
            # Three clear sides use existing game glass material, not opaque black.
            plank(m,0,h+.19,-d*.42,w-.10,.35,.024,'b9c9ad',VITRE,.006)
            stock_row(m,w*.79,h+.002,0,4,V,.78)
        else:
            stock_row(m,w*.80,h+.001,0,min(5,max(3,int(w/.37))),V,.9)
            if kind=='bar':plank(m,0,h*.44,-d*.40,w*.91,h*.66,.075,ACC,BOIS,.024)
            else:plank(m,0,h*.32,0,w*.84,.08,d*.84,ACC,BOIS,.016);stock_row(m,w*.75,h*.32+.041,0,3,V+5,.67)

def apparatus(m,w,d,h,typ):
    # Each workshop has an original, visibly assembled service apparatus.
    legs(m,w,d,.74,V+1);plank(m,0,.80,0,w,.12,d,WARM,BOIS,.027);y=.86
    if typ=='mortier':
        with m.repere(-w*.19,y,0):plate(m,SEC,0,1.35,True);m.poutre((-.07,.035,0),(.18,.37,.06),.06,DARK,BOIS)
        with m.repere(w*.25,y,-.04):jar(m,ACC,2,.95,'flask')
    elif typ in ('bouilloire','cuivre'):
        with m.repere(-w*.14,y,0):
            tour(m,(0,0,0),[(0,.13),(.05,.20),(.20,.24),(.37,.18),(.39,.17)],'a56a45',LAITON,20,boucher=True);m.fut((0,.38,0),(0,.42,0),.18,.16,DARK,FER,16)
            m.courbe([(-.15,.30,0),(-.29,.34,0),(-.31,.51,0),(-.17,.43,0)],.022,DARK,FER,8)
            m.courbe([(.20,.18,0),(.29,.27,0),(.32,.43,0)],.037,'a56a45',LAITON,9)
        with m.repere(w*.26,y,.05):plate(m,IVORY,2,.95,True)
    elif typ in ('presse','pressoir'):
        for x in (-.30,.30):plank(m,x,y+.33,0,.09,.66,.15,DARK,BOIS,.02)
        plank(m,0,y+.66,0,.75,.12,.34,WOOD,BOIS,.025);m.fut((0,y+.24,0),(0,y+.78,0),.045,.045,DARK,FER,12)
        m.poutre((-.28,y+.76,0),(.28,y+.76,0),.038,WARM,BOIS)
        m.fut((0,y+.18,0),(0,y+.25,0),.24,.24,ACC,BOIS,18)
        m.fut((0,y,0),(0,y+.18,0),.26,.26,SEC,BOIS,18)
    elif typ=='balance':
        plank(m,0,y+.035,0,.63,.07,.37,WOOD,BOIS,.015);m.fut((0,y+.07,0),(0,y+.71,0),.045,.04,WARM,LAITON,12)
        m.poutre((-.37,y+.66,0),(.37,y+.66,0),.036,DARK,FER)
        for x in (-.35,.35):
            for z in (-.10,.10):m.courbe([(x,y+.66,0),(x,y+.27,z)],.009,WARM,LAITON,6)
            with m.repere(x,y+.24,0):plate(m,WARM,0,.67,False)
        with m.repere(w*.34,y,0):object_stock(m,V+2,.85)
    elif typ in ('four','foyer','fumoir'):
        # Fictional nonfunctional hearth model, arch silhouette and irregular dark fuel.
        plank(m,0,y+.10,0,w*.82,.20,d*.82,'755e4c',GRÈS,.027)
        for x in (-w*.36,w*.36):plank(m,x,y+.35,0,.15,.50,d*.76,'8b7460',GRÈS,.026)
        for i in range(11):
            a=i*pi/10;rx=w*.34;xx=rx*cos(a);yy=y+.35+.36*sin(a);m.taille_douce((xx,yy,-d*.10),(.16,.15,d*.61),'8f7057',GRÈS,coupe=.019)
        plank(m,0,y+.35,-d*.34,w*.83,.52,.11,DARK,GRÈS,.012)
        for i in range(4):m.boule(((i-1.5)*.12,y+.23,0),(.10,.055,.085),'493d36',GRÈS,9,5)
    elif typ=='sechoir':
        for x in (-w*.42,w*.42):plank(m,x,y+.36,0,.10,.72,.10,DARK,BOIS,.014)
        plank(m,0,y+.71,0,w*.88,.10,.14,WARM,BOIS,.017)
        for j in range(4):
            x=(j-1.5)*w*.18;m.courbe([(x,y+.68,0),(x,y+.53,0)],.009,DARK,ÉTOFFE,5)
            with m.repere(x,y+.32,0):bundle(m,ACC,j,.70)
    elif typ=='moulage':
        plank(m,0,y+.016,0,w*.72,.032,d*.68,SEC,BOIS,.009)
        for j in (-1,1):
            with m.repere(j*.23,y+.031,0):object_stock(m,V+j,.80)
        m.fut((-.12,y+.07,.25),(.25,y+.07,.25),.05,.05,DARK,BOIS,12)
    elif typ=='mesure':
        with m.repere(-w*.21,y,0):plate(m,SEC,0,1.3,True)
        for x in (.12,.33):plank(m,x,y+.045,0,.08,.09,.08,DARK,FER,.012)
        with m.repere(w*.33,y,.05):object_stock(m,V,.78)
    else:
        for x in (-w*.30,0,w*.30):
            with m.repere(x,y,0):crate(m,w*.28,d*.62,.18,ACC);object_stock(m,V+int(x*10),.67)

def maker_storage(m,w,d,h):display(m,w,d,h,'casiers' if V%2 else 'rayonnage')
# Spatial layout: native geometry first, conservative placement and actual path fixture.
from mobilier_variantes import fabriquer as fabriquer_meuble
from math import atan2,ceil,isfinite

def bed_local(m,w,d,h):
    # Design-specific-frame grain and textile, continuous support, no known variant bed gap.
    style=V%3;leg=.13; deck=.42+(V%4)*.018
    for x in (-w*.43,w*.43):
        for z in (-d*.43,d*.43):plank(m,x,deck*.50,z,leg,deck+.002,leg,DARK,BOIS,.022)
    for x in (-w*.45,w*.45):plank(m,x,deck-.06,0,.12,.15,d,WOOD,BOIS,.024)
    for z in (-d*.45,d*.45):plank(m,0,deck-.06,z,w,.15,.13,WOOD,BOIS,.024)
    plank(m,0,deck+.035,0,w*.94,.08,d*.93,WARM,BOIS,.018)
    matbase=deck+.074;matheight=.18+.015*(V%3);top=matbase+matheight
    plank(m,0,matbase+matheight/2,0,w*.92,matheight,d*.90,IVORY,ÉTOFFE,.055)
    # Blanket deliberately contacts mat and is folded along upper part. More than one silhouette.
    bwidth=w*.94;length=d*.63;z0=d*.10;plank(m,0,top+.036,z0,bwidth,.074,length,ACC,ÉTOFFE,.031)
    for i in range(2+V%3):
        z=z0-length*.38+i*length*.72/max(1,1+V%3);plank(m,0,top+.074,z,bwidth*.86,.009,.038,SEC,ÉTOFFE,.003)
    for x in (-w*.24,w*.24) if w>1.3 else (0,):
        m.boule((x,top+.065,-d*.325),(.28 if w>1.3 else .34,.075,.19),IVORY,ÉTOFFE,16,8)
    if style==0:
        plank(m,0,deck+.41,-d*.45,w,.73,.11,WOOD,BOIS,.024)
        for j in (-1,0,1):plank(m,j*w*.25,deck+.42,-d*.37,w*.19,.45,.04,ACC,BOIS,.015)
    elif style==1:
        for x in (-w*.43,w*.43):plank(m,x,deck+.45,-d*.46,.11,.80,.13,DARK,BOIS,.022)
        plank(m,0,deck+.73,-d*.46,w,.10,.10,WARM,BOIS,.022)
        for j in range(5):plank(m,(j-2)*w*.16,deck+.34,-d*.46,.075,.61,.09,WOOD,BOIS,.016)
    else:
        plank(m,0,deck+.32,-d*.45,w,.56,.14,WOOD,BOIS,.025)
        m.courbe([(-w*.45,deck+.59,-d*.38),(-w*.22,deck+.76,-d*.38),(0,deck+.82,-d*.38),(w*.22,deck+.76,-d*.38),(w*.45,deck+.59,-d*.38)],.065,WARM,BOIS,10)

def meal_local(m,w,d,h):
    legs(m,w,d,h-.11,V+2);plank(m,0,h-.055,0,w,.11,d,WARM,BOIS,.027)
    for j in (-1,1):
        with m.repere(j*w*.26,h-.001,0):edible(m,'repas',SEC if j<0 else ACC,V+j,1.)
    with m.repere(0,h-.001,-d*.27):jar(m,DARK,V,.83,'jug')
    plank(m,0,h+.016,d*.26,.32,.034,.14,ACC,ÉTOFFE,.01)

def shelf_goods(m,w,d,h):
    # A second service group that does not repeat the primary display silhouette.
    display(m,w,d,h,'casiers' if P['display'] not in ('casiers','rayonnage') else 'tiroirs')

def free_station(d,x,z,y,extra=0.):
    # Same geometric exclusions as the pinned route planner, plus margins for camera.
    for px,py,pz,qx,qy,qz,w in d.plan['volees']:
        if abs(y-py)>.02 and abs(y-qy)>.02:continue
        if min(px,qx)-.53-extra<x<max(px,qx)+.53+extra and min(pz,qz)-w/2-.53-extra<z<max(pz,qz)+w/2+.53+extra:return False
    if not any(abs(yy-y)<.02 and abs(x-cx)<=w/2+.001 and abs(z-cz)<=dep/2+.001 for cx,cz,w,dep,yy in d.plan['pieces']):return False
    for cx,cz,w,dep,lo,h in d.plan['murs']:
        if lo+h>=y+.025 and lo<y+1.79 and max(abs(x-cx)-w/2,0)**2+max(abs(z-cz)-dep/2,0)**2<(.43+extra)**2:return False
    return True

def make_room_item(d,nom,fn,preferred,y,entries,caption,*,orient=0.,required=True):
    # Build the actual series mesh once and search poses before placing any collision surface.
    lot=d.lot('Serie'+nom,'Séries');fn(lot)
    pts=lot.sommets
    if not pts:raise ValueError('empty geometry '+nom)
    candidates=[];axes=[orient,orient+pi/2] if abs((orient%pi)-(pi/2))<.2 else [orient,orient+pi/2]
    # Preserve material/identity and explicit corridor; only translation and 90 degree yaw vary.
    for aa in axes:
        c,s=cos(aa),sin(aa);world=[(u*c+zb*s,y+yb,u*s-zb*c)for u,zb,yb in pts]
        lo=[min(q[k]for q in world)for k in range(3)];hi=[max(q[k]for q in world)for k in range(3)]
        if lo[1]<y-.015 or lo[1]>y+.025:raise ValueError('support '+nom+' '+str(lo[1]-y))
        # Dense deterministic .38m candidate grid, preferred point included.
        xmin=XL-lo[0]+.25;xmax=XR-hi[0]-.25;zmin=ZL-lo[2]+.25;zmax=ZR-hi[2]-.25
        if xmin>xmax or zmin>zmax:continue
        xs=[xmin+(xmax-xmin)*i/max(1,ceil((xmax-xmin)/.38))for i in range(max(1,ceil((xmax-xmin)/.38))+1)]
        zs=[zmin+(zmax-zmin)*i/max(1,ceil((zmax-zmin)/.38))for i in range(max(1,ceil((zmax-zmin)/.38))+1)]
        candidates.extend((math.dist((x,z),preferred)+(.65 if aa!=orient else 0),x,z,aa,lo,hi)for x,z in [(max(xmin,min(preferred[0],xmax)),max(zmin,min(preferred[1],zmax))),*((x,z)for x in xs for z in zs)])
    # Same-height rooms, stair openings and stairs, previous furniture, station corridors.
    for _,x,z,a,lo,hi in sorted(candidates,key=lambda v:v[0]):
        minx,maxx=x+lo[0]-.025,x+hi[0]+.025;minz,maxz=z+lo[2]-.025,z+hi[2]+.025
        if y==0 and maxz> -2.35 and minx<.95 and maxx>-.95:continue
        if not all(any(abs(yy-y)<.02 and abs(xx-cx)<=w/2+.001 and abs(zz-cz)<=dep/2+.001 for cx,cz,w,dep,yy in d.plan['pieces'])for xx,zz in ((minx,minz),(minx,maxz),(maxx,minz),(maxx,maxz),(x,z))):continue
        if any((abs(y-py)<.02 or abs(y-qy)<.02) and minx<max(px,qx)+1.25 and maxx>min(px,qx)-1.25 and minz<max(pz,qz)+w/2+.66 and maxz>min(pz,qz)-w/2-.66 for px,py,pz,qx,qy,qz,w in d.plan['volees']):continue
        if any(lo0+h>y+.015 and lo0<hi[1]+.015 and minx<cx+w/2+gap and maxx>cx-w/2-gap and minz<cz+dep/2+gap and maxz>cz-dep/2-gap for i,(cx,cz,w,dep,lo0,h) in enumerate(d.plan['murs']) for gap in (.24 if i<d._commerce_arch_murs else .58,)):continue
        if any(abs(ey-y)<.02 and minx-.72<ex<maxx+.72 and minz-.72<ez<maxz+.72 for _,_,ex,ez,ey,_ in entries):continue
        # Candidate point 0.72m from an actual side, central preference and view toward hero.
        sx=(minx+maxx)/2;sz=(minz+maxz)/2
        station=[(sx,minz-.76),(sx,maxz+.76),(minx-.76,sz),(maxx+.76,sz)]
        station=sorted(station,key=lambda q:(abs(q[0]),abs(q[1]+D*.35)))
        ok=[q for q in station if free_station(d,*q,y,.04)]
        if not ok:continue
        xx,zz=ok[0];box=poser_auto(d,nom,lambda unused:None,x,z,y,a)
        target=(sx,y+min(1.25,max(.48,(box[1][1]-box[0][1])*.61)),sz)
        entries.append((caption,nom.lower(),xx,zz,y,target))
        return (sx,sz,target)
    # Failed optional furniture has no scene/pose; remove only its empty-plan prototype.
    del d.lots['Serie'+nom]
    if required:raise ValueError('no supported accessible pose '+nom+' at '+str(y))
    return None

def architecture_commerce(d):
    # One shared pinned native shell producer. Role-specific palette, lambris and floor materials.
    T.coque_batch(d,[WALL,IVORY,melange(WALL,.90)],BOIS_FENETRE,
                 (melange(SEC,.89),SEC,melange(SEC,1.10)),(melange(WARM,.86),WARM,melange(WARM,1.07)),
                 lambris=.70+.055*(V%5),mat=GRÈS if V%4!=3 else BOIS)
    return LEVELS[-1]+U-.152

def fixtures(d):
    entries=[];sign=-1 if V%2 else 1
    frontz=-D*(.25+.018*(V%4));backz=-D*(.43+.012*(V%3));side=W*(.25+.015*(V%3));w=min(2.85,max(1.7,W*.155));dep=.80+.045*(V%3)
    display_kind=P['display'];hi=1.82+.08*(V%4) if display_kind in ('cabinet','rayonnage','tiroirs','casiers') else .91+.04*(V%3)
    hero=make_room_item(d,'HerosVente',lambda m:display(m,w,dep,hi,display_kind),(sign*side,frontz),0,entries,'Présentation des marchandises',orient=pi if V%3==1 else 0.)
    make_room_item(d,'AtelierMetier',lambda m:apparatus(m,min(2.10,w),.84,1.6,P['apparatus']),(-sign*side,frontz),0,entries,'Préparation et service',orient=0.)
    make_room_item(d,'StockBoutique',lambda m:shelf_goods(m,max(1.62,w*.82),.65,1.85+V%3*.075),(sign*side,backz),0,entries,'Réserve de marchandises',orient=0.)
    if W>=15.0:
        model=Meuble('banc',('coffre_siege','treteaux_banc','dossier')[V%3],1.28+.07*(V%4),.60,.55 if V%3!=2 else 1.05,ID*7+V,PAL)
        make_room_item(d,'BancClients',lambda m:fabriquer_meuble(m,model),(-sign*side,backz),0,entries,'Accueil et attente',required=False)
    if W>=19.0:
        make_room_item(d,'EtalComplement',lambda m:display(m,1.60,.75,.91,'bacs' if display_kind!='bacs' else 'bar'),(sign*W*.39,-D*.51),0,entries,'Conditionnement',required=False)
    # Use upper levels as believable private residence/stock, distinct with role props.
    for lev,y in enumerate(LEVELS[1:],1):
        suff=str(lev);z1=-D*.22;z2=-D*.43;xs=W*.29
        if lev==1:
            make_room_item(d,'Couchage'+suff,lambda m:bed_local(m,1.42 if V%3 else 1.18,2.13,1.5),(-sign*xs,z1),y,entries,'Couchage privé',orient=pi/2)
            make_room_item(d,'Repas'+suff,lambda m:meal_local(m,1.36+.10*(V%4),.85,.85),(sign*xs,z1),y,entries,'Table du foyer',orient=0.)
            v=('coffre','commode','etagere')[V%3];hh=.68 if v=='coffre' else 1.10 if v=='commode' else 1.68
            model=Meuble('rangement',v,1.12+.09*(V%4),.55,hh,ID*7+lev+V,PAL)
            make_room_item(d,'Rangement'+suff,lambda m:fabriquer_meuble(m,model),(-sign*xs,z2),y,entries,'Effets personnels',required=True)
            if W>=16:
                model=Meuble('banc','coffre_siege' if V%2 else 'treteaux_banc',1.22,.55,.55,ID*11+lev+V,PAL)
                make_room_item(d,'Assise'+suff,lambda m:fabriquer_meuble(m,model),(sign*xs,z2),y,entries,'Assise du repas',required=False)
        else:
            make_room_item(d,'StockHaut'+suff,lambda m:shelf_goods(m,min(2.22,w),.73,1.95),(-sign*xs,z1),y,entries,'Réserve sèche',orient=pi/2)
            make_room_item(d,'TravailHaut'+suff,lambda m:display(m,1.72,.79,.90,'bar' if V%2 else 'bacs'),(sign*xs,z1),y,entries,'Tri et inventaire')
            model=Meuble('rangement','coffre',1.08+.10*(V%4),.62,.65,ID*7+lev+V,PAL)
            make_room_item(d,'CaisseHaut'+suff,lambda m:fabriquer_meuble(m,model),(sign*xs,z2),y,entries,'Caisse fermée',required=True)
    # Arrival is the first actual native station; aim inward toward original profession.
    hx,hz,target=hero;entry=(0,-1.67,0.);yaw=atan2(-hx,-(hz-entry[1]));yaw=max(-1.50,min(1.50,yaw));d.plan['orientation_accueil']=yaw;d.plan['regard']=-.12
    if not free_station(d,entry[0],entry[1],entry[2]):raise ValueError('entry blocked')
    entries.insert(0,('Entrée et métier','entree',*entry,target));return entries

def lighting(d,roof):
    # Match the underside of solid slabs, avoiding beam strips over the top floor.
    for lev,y in enumerate(LEVELS):
        upper=LEVELS[lev+1] if lev+1<len(LEVELS) else None;ceiling=upper-.306 if upper is not None else roof
        n=max(1,round((FRONT-BACK)/(1.7+(ID%5)*.11)));beam_z=[BACK+(i+.5)*(FRONT-BACK)/n for i in range(n)]
        nx=ceil((2*X)/1.741);beam_x=[CX-X+i*(2*X)/nx for i in range(1,nx)]
        for sx in (-1,1):
            x=sx*W*.23;z=-D*.22
            # Select an unobstructed ceiling point; lights follow exact lamp centers.
            candidates=[(math.hypot(dx,dz),x+dx,z+dz)for dx in (0,-.18,.18,-.36,.36,-.54,.54)for dz in (0,-.18,.18,-.36,.36,-.54,.54)]
            for _,xx,zz in sorted(candidates):
                if upper is not None:
                    p,q,vz,w=VOLS[lev];
                    if min(p,q)-.19<xx<max(p,q)+.19 and vz-w/2-.27<zz<vz+w/2+.27:continue
                elif any(abs(zz-b)<.26 for b in beam_z) or any(abs(xx-b)<.22 for b in beam_x):continue
                suspension(d,xx,zz,ceiling-.46,ceiling,taille=.38+.012*(V%4),teinte='f7d99c',niveau=1.7+.13*(V%3),rayon=5.5,mouvement=.28);break

def construire(row,profile,cle=None):
    configurer(row,profile)
    if cle is not None and cle!=CLE:raise ValueError("address mismatch")
    d=Interieur(ID,P['titre'],'Porte de '+P['titre'],SEUIL,DEHORS,ambiance='auberge' if P['role'] in ('auberge','hebergement','cantine') else 'boutique',recul=2.2)
    d.plan.update(superpose=len(LEVELS)>1,court=P['titre'][:26],largeur_entree=min(1.2,DW*.47),largeur_sortie=min(1.2,DW*.47),portee=3.2,accueil=1.67,eclairage={'fond':melange(WALL,.82),'ambiant':IVORY,'energie':.26+.025*(V%4),'brume':WALL,'densite':.0018+.0002*(V%3),'lueur':.31})
    roof=architecture_commerce(d);d._commerce_arch_murs=len(d.plan["murs"]);entries=fixtures(d);lighting(d,roof)
    chemin(d,entries,VOLS)
    # Every declared view uses a real station foot point +1.67m, including upper levels.
    for view in d.plan["vues"].values():
        if len(view)==8:view[-1]=0
    return d
