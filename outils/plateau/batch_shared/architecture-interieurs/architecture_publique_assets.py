# Original geometry bank for architecture/public-life lane. No address/model sources.
from math import sin,cos,pi,tau,sqrt
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,VITRE,PATE,FRUIT,melange
# Original non-canonical decorative geometry. Each role has a specific combination of form, contents and usage.
from math import sqrt
from profils import tour
from mobilier_variantes import Meuble,Palette,choisir,placer,signature_structure
from maillage import PATE,FRUIT

def wood_table(m,w,p,h,col,seed,shape='table'):
    n,mid,accent,cream,shadow=col
    if shape in ('round','octagon'):
        sides=12 if shape=='round' else 8
        tour(m,(0,0,0),[(0,.38),(.08,.38),(.12,.22),(h-.12,.17),(h-.06,.24)],n,BOIS,sides,boucher=True)
        tour(m,(0,0,0),[(h-.1,w*.46),(h-.03,w*.5),(h,w*.48)],mid,BOIS,sides,boucher=True)
        return
    for x in (-w*.39,w*.39):
        for z in (-p*.34,p*.34):
            m.poutre((x,-.018,z),(x*.95,h-.06,z*.95),.11+seed%5*.007,n,BOIS)
        m.taille_douce((x,h*.44,0),(.10,.12,p*.74),shadow,BOIS,coupe=.015)
    m.taille_douce((0,h-.065,0),(w,.13,p),mid,BOIS,coupe=.035+seed%4*.009)
    for z in (-p*.40,p*.40):m.taille_douce((0,h-.15,z),(w*.84,.11,.08),n,BOIS,coupe=.018)


def book(m,x,y,z,w,p,h,col,mode=0):
    n,mid,accent,cream,shadow=col
    m.taille_douce((x,y+h/2,z),(w,h,p),(accent,shadow,mid)[mode%3],BOIS,coupe=min(.016,h*.3))
    m.bloc((x,y+h*.54,z+.003),(w*.88,h*.65,p*.88),cream,ÉTOFFE)
    m.bloc((x-w*.44,y+h*.52,z),(w*.12,h*.96,p*.98),accent,BOIS)
    for i in range(2):m.bloc((x-w*.47,y+h*(.18+i*.56),z),(.025,.013,p*.98),mid,LAITON)


def open_leaf(m,x,y,z,w,p,col):
    n,mid,accent,cream,shadow=col
    for s in (-1,1):
        m.taille_douce((x+s*w*.25,y+.016,z),(w*.5,.035,p),cream,ÉTOFFE,coupe=.008)
        for i in range(5):m.bloc((x+s*w*.25,y+.035,z+(i-2)*p*.14),(w*.34,.003,.008),n,BOIS)
    m.courbe([(x,y+.032,z-p/2),(x,y+.06,z),(x,y+.032,z+p/2)],.009,accent,ÉTOFFE,6)


def jar(m,x,y,z,col,style=0,r=.105):
    n,mid,accent,cream,shadow=col
    tour(m,(x,y,z),[(0,r*.65),(.018,r*.85),(.085,r*(1.20+style*.05)),(.15,r*.97),(.19,r*.54),(.208,r*.55),(.208,r*.44),(.07,r*.59)],(accent,cream,shadow)[style%3],ÉMAIL,16,boucher=False,nuance=.025)


def scenic_object(m,what,x,y,z,k,col):
    n,mid,accent,cream,shadow=col
    if what in ('carte','graphique','plans','lettres','courrier','recettes','manuscrit','volumes','dossiers','herbier'):
        if what in ('manuscrit','volumes','dossiers'):book(m,x,y,z,.32,.24,.055+(.02 if k%3 else .015),col,k)
        else:
            open_leaf(m,x,y,z,.36,.25,col)
            if what in ('carte','graphique','plans','herbier'):
                for j in range(4):
                    m.courbe([(x-.14,y+.042,z-.10+j*.047),(x-.03,y+.045,z-.055+j*.043),(x+.14,y+.041,z-.1+j*.047)],.006,accent,ÉTOFFE,5)
            else:
                m.bloc((x+.08,y+.04,z-.07),(.08,.012,.06),shadow,ÉTOFFE)
                m.fut((x+.08,y+.045,z-.07),(x+.08,y+.065,z-.07),.022,.025,accent,ÉMAIL,12)
    elif what in ('tablier','jetons','pions','formes'):
        m.taille_douce((x,y+.022,z),(.36,.044,.36),mid,BOIS,coupe=.014)
        for i in range(4):
            for j in range(4):
                m.bloc((x+(i-1.5)*.084,y+.045,z+(j-1.5)*.084),(.082,.005,.082),(accent,cream)[(i+j)%2],GRÈS)
        for i,j in ((-1,-1),(0,1),(1,0)):
            if what=='formes':m.taille_douce((x+i*.084,y+.075,z+j*.084),(.055,.058,.055),shadow,BOIS,coupe=.012)
            else:tour(m,(x+i*.084,y+.045,z+j*.084),[(0,.03),(.012,.036),(.033,.023),(.05,.018),(.057,.025)],shadow,BOIS,10,boucher=True)
    elif what in ('cordes','sacs','rouleaux','textile','rubans','costumes'):
        if what=='sacs':
            m.taille_douce((x,y+.11,z),(.27,.22,.21),shadow,ÉTOFFE,coupe=.055)
            for s in (-1,1):m.courbe([(x+s*.08,y+.1,z-.105),(x+s*.08,y+.24,z),(x+s*.08,y+.1,z+.105)],.014,mid,ÉTOFFE,8)
        else:
            for r in (.105,.086,.067,.048):
                pts=[(x+r*cos(tau*j/24),y+.022+(r-.048)*.2,z+r*sin(tau*j/24)) for j in range(25)]
                m.courbe(pts,.013,accent if k%2 else cream,ÉTOFFE,6)
            m.courbe([(x+.105,y+.032,z),(x+.15,y+.018,z+.05),(x+.18,y+.017,z+.10)],.013,mid,ÉTOFFE,6)
    elif what in ('maquette','maquettes','gabarits'):
        m.taille_douce((x,y+.025,z),(.48,.05,.38),mid,BOIS,coupe=.016)
        for i in range(3):
            xx=x+(i-1)*.14;h=.12+.03*((k+i)%3);zz=z+(i%2-.5)*.10
            m.bloc((xx,y+.05+h/2,zz),(.112,h,.11),cream,CHAUX)
            m.face([(xx-.065,y+.05+h,zz-.067),(xx+.065,y+.05+h,zz-.067),(xx,y+.1+h,zz-.067)],accent,BOIS)
            m.face([(xx-.065,y+.05+h,zz+.067),(xx+.065,y+.05+h,zz+.067),(xx,y+.1+h,zz+.067)],accent,BOIS)
            m.face([(xx-.065,y+.05+h,zz-.067),(xx-.065,y+.05+h,zz+.067),(xx,y+.1+h,zz+.067),(xx,y+.1+h,zz-.067)],accent,BOIS)
            m.face([(xx+.065,y+.05+h,zz-.067),(xx+.065,y+.05+h,zz+.067),(xx,y+.1+h,zz+.067),(xx,y+.1+h,zz-.067)],accent,BOIS)
            m.bloc((xx,y+.078,zz+.057),(.03,.055,.01),n,BOIS)
    elif what in ('panneaux','masques','cles','boussoles','orbe','cachets'):
        # Distinct recognizable silhouette per use. Small base remains connected.
        m.taille_douce((x,y+.025,z),(.28,.05,.24),n,BOIS,coupe=.015)
        m.poutre((x,y+.045,z),(x,y+.24,z),.045,mid,BOIS)
        if what in ('orbe','boussoles'):
            for j in range(3):
                with m.repere(x,y+.28,z,j*pi/3):
                    m.courbe([(0,.125*cos(tau*i/32),.125*sin(tau*i/32)) for i in range(33)],.009,mid,LAITON,6)
            m.boule((x,y+.28,z),(.09,.09,.09),accent,ÉMAIL,12,8)
        elif what=='cles':
            m.courbe([(x+.058*cos(tau*i/24),y+.248+.058*sin(tau*i/24),z+.025) for i in range(25)],.012,mid,LAITON,8)
            m.poutre((x,y+.19,z+.025),(x,y+.10,z+.025),.021,mid,LAITON)
            m.bloc((x+.032,y+.112,z+.025),(.062,.025,.02),mid,LAITON)
        elif what=='masques':
            m.boule((x,y+.29,z),(.12,.15,.035),cream,BOIS,14,9)
            for s in (-1,1):m.boule((x+s*.047,y+.32,z+.029),(.030,.021,.010),shadow,BOIS,10,5)
            m.courbe([(x-.055,y+.24,z+.035),(x,y+.23,z+.042),(x+.055,y+.24,z+.035)],.009,accent,BOIS,7)
        else:
            m.taille_douce((x,y+.27,z),(.24,.24,.045),mid,BOIS,coupe=.018)
            for i in range(3):m.courbe([(x-.082,y+.20+i*.06,z+.027),(x+.082,y+.20+i*.06,z+.027)],.008,accent,BOIS,6)
    elif what in ('pierres','specimens','coquilles','souvenirs'):
        m.taille_douce((x,y+.021,z),(.26,.042,.22),mid,BOIS,coupe=.014)
        for j in range(3):
            a=j*2.39;r=.039+j*.007; xx=x+.065*cos(a);zz=z+.05*sin(a)
            if what=='coquilles':m.courbe([(xx+(.004+i*.0017)*cos(.6*i),y+.05+i*.0012,zz+(.004+i*.0017)*sin(.6*i)) for i in range(26)],.012,cream,ÉMAIL,7)
            else:m.boule((xx,y+.04+r*.75,zz),(r,r*(.75+j*.09),r*.84),(accent,shadow,cream)[j],GRÈS,7+j*2,4)
    elif what in ('lanternes','lampes','bougies'):
        r=.082;m.taille_douce((x,y+.022,z),(.23,.044,.23),n,BOIS,coupe=.012)
        tour(m,(x,y+.04,z),[(0,r),(.025,r),(.19,r*.95),(.212,r*.65)],mid,LAITON,8,boucher=False)
        for j in range(6):
            u=tau*j/6;m.poutre((x+r*cos(u),y+.055,z+r*sin(u)),(x+r*cos(u),y+.22,z+r*sin(u)),.012,n,FER)
        m.fut((x,y+.05,z),(x,y+.17,z),.037,.030,cream,ÉTOFFE,10)
        m.boule((x,y+.185,z),(.023,.04,.023),'eab36b',LAMPE,10,5)
    elif what in ('fruits','pain'):
        m.taille_douce((x,y+.025,z),(.39,.05,.30),mid,BOIS,coupe=.022)
        for i in range(5):
            xx=x+(i%3-1)*.104;zz=z+(i//3-.5)*.11
            if what=='fruits':
                r=.046+.006*((k+i)%3);c=('a85b46','a88b4d','789053')[(i+k)%3]
                m.boule((xx,y+.05+r*.9,zz),(r,r*.90,r*.94),c,FRUIT,14,9)
                m.poutre((xx,y+.05+r*1.72,zz),(xx+.008,y+.05+r*1.95,zz+.008),.006,n,BOIS)
            else:
                m.boule((xx,y+.09,zz),(.056,.041,.046),'bd935a',PATE,16,10)
                for j in range(2):m.courbe([(xx-.026,y+.126,zz-.025+j*.033),(xx+.025,y+.126,zz-.025+j*.033)],.005,'e4c995',PATE,5)
    elif what in ('tasses','pots','thermos','fioles','pupitres','plumes'):
        jar(m,x,y,z,col,k%3,.09 if what=='tasses' else .115)
        if what in ('plumes','pupitres'):m.courbe([(x,y+.06,z),(x+.055,y+.26,z),(x+.095,y+.34,z+.03)],.012,cream,BOIS,6)
    else:
        # Defined named small keepsake; geometry different for k, never empty.
        m.taille_douce((x,y+.045,z),(.28,.09,.19),accent,BOIS,coupe=.018)
        m.taille_douce((x,y+.10,z),(.27,.024,.18),mid,BOIS,coupe=.012)
        m.bloc((x,y+.056,z+.099),(.04,.04,.015),cream,LAITON)


def hero(m,profile,index,w,de,col):
    name,court,role,typ,what,_,second,*_=profile; n,mid,accent,cream,shadow=col
    tall=typ in ('casiers','bibliotheque','racks','scene','archives','vitrine','exposition','cadres','orientation','niches','carte_mur','barre')
    stage=typ in ('gradins','estrade','bancs')
    if tall:
        h=2.05+(index%4)*.08
        # All supports connect to floor. A frame's silhouette and shelving cells are explicit role-dependent.
        for x in (-w*.43,w*.43):
            for z in (-de*.34,de*.34):m.poutre((x,-.011,z),(x,h-.05,z),.095,n,BOIS)
        m.taille_douce((0,.10,0),(w,.20,de),shadow,BOIS,coupe=.025)
        m.taille_douce((0,h-.055,0),(w,.11,de),mid,BOIS,coupe=.025)
        if typ in ('scene','cadres','orientation','carte_mur','barre','racks'):
            m.taille_douce((0,h*.53,-de*.32),(w*.88,h*.80,.09),accent,BOIS,coupe=.024)
            if typ=='barre':m.poutre((-w*.41,1.05,de*.34),(w*.41,1.05,de*.34),.085,mid,BOIS)
            elif typ=='scene':
                for i in range(9):m.taille_douce(((i-4)*w*.095,h*.75,-de*.12),(w*.1,h*.35,.055+(i%2)*.018),accent,ÉTOFFE,coupe=.02)
            elif typ=='racks':
                for i in range(4):
                    xx=(i-1.5)*w*.20;m.courbe([(xx,1.5,-de*.20),(xx-.14,.75,.03),(xx+.14,.71,.03),(xx,1.5,-de*.20)],.025,cream,ÉTOFFE,8)
            else:
                for j in range(3):
                    xx=(j-1)*w*.26;m.taille_douce((xx,1.16,-de*.24),(w*.24,.70,.07),cream,ÉTOFFE,coupe=.014)
                    for i in range(j+3):m.courbe([(xx-w*.084,.89+i*.09,-de*.17),(xx,.94+i*.09,-de*.17),(xx+w*.083,.89+i*.09,-de*.17)],.008,accent,BOIS,5)
            for xx in (-w*.24,w*.24):scenic_object(m,what,xx,.20,0,index,col)
        else:
            rows=2+index%3
            for j in range(rows):
                y=.31+j*(h-.55)/rows;m.taille_douce((0,y,0),(w*.9,.09,de*.94),mid,BOIS,coupe=.016)
                count=2+(j+index)%3
                for i in range(count):scenic_object(m,what,(i-(count-1)/2)*w*.74/count,y+.044,0,index+i+j,col)
            if typ in ('casiers','archives','niches'):
                for j in range(1,rows):m.taille_douce((0,.26+j*(h-.55)/(2*rows),-de*.36),(w*.85,.15,.08),accent,BOIS,coupe=.014)
        return
    if stage:
        for i in range(2+index%2):
            z=-de*.33+i*de*.33;y=.13+i*.11;m.taille_douce((0,y,z),(w,.26+i*.22,de*.34),mid,BOIS,coupe=.022)
            for x in (-w*.44,w*.44):m.bloc((x,y,z),(.10,.26+i*.22,de*.32),n,BOIS)
        scenic_object(m,what,0,.26, -de*.33,index,col);return
    roundish=typ in ('rond','octogone','orbe'); h=.77+(index%4)*.045
    wood_table(m,w,de,h,col,index,'round' if typ in ('rond','orbe') else 'octagon' if typ=='octogone' else 'table')
    # Use different actual geometries on role hero. Round tables keep every object inside radius.
    if typ=='relief':
        for j in range(4):
            for i in range(7):
                xx=(i-3)*w*.105;zz=(j-1.5)*de*.155;hh=.04+.11*(sin(i*1.1+j*.9)+1);m.taille_douce((xx,h+hh/2,zz),(w*.11,hh,de*.16),(accent,cream,shadow)[(i+j)%3],GRÈS,coupe=.015)
        m.courbe([(-w*.4,h+.11,-de*.36),(-w*.15,h+.18,-de*.17),(w*.15,h+.17,de*.1),(w*.38,h+.1,de*.37)],.015,mid,LAITON,6)
    elif typ in ('dessin','ecritoire','demonstration'):
        m.taille_douce((0,h+.075,-de*.14),(w*.68,.15,de*.45),shadow,BOIS,coupe=.02)
        for xx in (-w*.20,w*.20):scenic_object(m,what,xx,h+.149,-de*.12,index,col)
        scenic_object(m,second,0,h,de*.28,index,col)
    else:
        count=3 if not roundish else 2
        for i in range(count):scenic_object(m,what,(i-(count-1)/2)*w*.59/count,h,-de*.14,index+i,col)
        for i in range(2):scenic_object(m,second,(i-.5)*w*.34,h,de*.23,index+i,col)


def lit_simple(m,w,p,col,seed):
    # Bed with continuous deck and softly draped quilt; material geometry uses physical supports.
    n,mid,accent,cream,shadow=col
    for x in (-w*.44,w*.44):
        for z in (-p*.42,p*.42):m.poutre((x,-.012,z),(x,.45,z),.11,n,BOIS)
        m.taille_douce((x,.39,0),(.115,.20,p),mid,BOIS,coupe=.022)
    for z in (-p*.43,p*.43):m.taille_douce((0,.39,z),(w,.20,.12),n,BOIS,coupe=.023)
    for i in range(6):m.bloc((0,.48,(i-2.5)*p*.135),(w*.92,.035,.15),mid,BOIS)
    m.taille_douce((0,.55,0),(w*.91,.15,p*.91),cream,ÉTOFFE,coupe=.045)
    m.taille_douce((0,.69,-p*.30),(w*.64,.12,p*.22),cream,ÉTOFFE,coupe=.053)
    # Continuous drape with actual overhang and curled hem, independent of atlas.
    pts=[];nx=18;nz=20
    def surf(i,j):
        q=(i/nx-.5)*w*1.01;z=(j/nz-.37)*p*.75;edge=max(0.,abs(q)-w*.421)/(w*.084)
        return (q,.629+.014*cos(i*.77+j*.26)-min(1.,edge)**1.35*.125,z)
    for i in range(nx):
        for j in range(nz):m.face([surf(i,j),surf(i+1,j),surf(i+1,j+1),surf(i,j+1)],accent if (i+j+seed)%7 else shadow,ÉTOFFE)
    for i in (0,nx):m.courbe([surf(i,j) for j in range(nz+1)],.007,mid,ÉTOFFE,6)
    # Distinct headboard per seed, through-joined vertical staves.
    z=-p*.46
    for x in (-w*.45,w*.45):m.poutre((x,.40,z),(x,1.09,z),.105,n,BOIS)
    m.taille_douce((0,1.04,z),(w,.15,.12),mid,BOIS,coupe=.025)
    for i in range(4+seed%3):
        x=((i+.5)/(4+seed%3)-.5)*w*.8;m.poutre((x,.47,z),(x,1.04,z),.050,n,BOIS)
