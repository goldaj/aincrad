"""E00167: Maison des coffrets de mémoire. Placages originaux et usages privés."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos,sqrt,exp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from maillage import PATE,FRUIT,BOIS,GRÈS,LAITON,FER,ÉTOFFE,ÉMAIL,ROC,VITRE,melange
KEY='e00167';ID=100167;SCENE='E00167';NOM='Maison des coffrets de mémoire'
W,D=18.609066192,10.566620468;H,H2=4.094300565,3.158837698
ANCHOR=(2967.065803833,1274.383388977);NORMAL=(-.562949184,-.826491510)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
A,B,ZA,E=-4.85,4.85,-8.60,.89
IV='e4dbc6';BLEU='456c6b';PETROLE='344f50';PRUNE='755363';NOYER='634536';ERABLE='d4b68c';MERISIER='a56d4e';MIEL='b6925e';LIN='e5d7bb';OR='b39867';FERNOIR='49403c';SABLE='c5a489';ROSE='a86959';MTS=(NOYER,ERABLE,MERISIER,MIEL)
PLANCHES=('b6a17f','bba184','b4a283','c0ab8f','a79475');DALLES=('b0bbad','b8c2b5','b2bdae','aeb8ac','c2cbbd')
class Maison(Interieur):
    def verifier(self):
        assert self.plan['id']==ID
        self.plan['id']=1099
        try:super().verifier()
        finally:self.plan['id']=ID

def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,'vue',ton,ep);m.bloc((0,0,-.049),(w,h,.019),'ecd5a2',VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!='journu':return super().poser(d,origine,a,ep)
        d.serie('Croisee'+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)

def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/4.031;u=-span*((i+.5)/nb-.5)
    w=min(1.37*(sx if cote%2==0 else sz),span/nb*.426);typ='clos' if (i+6*4+cote*5+n*3)%11==3 else 'journu'
    if typ=='journu' and n==0 and cote==2:typ='jour'
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",PETROLE if n==0 else NOYER)

def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H)):
        ht=H if n==0 else H2
        for c in range(4):
            span=W if c%2==0 else D;nb=(5,2,4,2)[c]
            baies=[fenetre(n,c,i,span,nb) for i in range(nb) if not(c==0 and n==0 and i==2)]
            if c==0 and n==0:baies.append(huis(0,2.527433269,2.785058832,ferme=True,modele='Memoires',couleur=PETROLE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[c]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IV,bois=PETROLE if n==0 else NOYER,lambris=1.09 if n==0 else .79,ep=.19)
    sol(d,X0,-2.8,Z1,Z0,teintes=PLANCHES);sol(d,-2.8,2.8,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.52,.47));sol(d,2.8,X1,Z1,Z0,teintes=PLANCHES)
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):sol(d,x0,x1,z0,z1,y=H,teintes=PLANCHES)
    m=d.lot('BalustresMemoiresTenons','Charpente')
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.02,barre=NOYER,ornes=True)
        d.bloc(((A+B)/2,H+.49,z),(B-A,.96,.095),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.02,barre=NOYER,ornes=True)
    d.bloc((A,H+.49,ZA),(.10,.96,2*E),plan=False)
    escalier(d,A,B,ZA,1.56,H,n=22,ouvert=False,retour=None,couleur=PETROLE)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.86,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.78,aisseliers=False)
    for xw in (-2.80,2.80):mur(d,xw,-2.01,3.78,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=NOYER,lambris=.72,baies=[huis(-.09,1.65,2.24,modele=f'MemoiresAlcove{int(xw>0)}')])
    m=d.lot('PanneauxMemoiresVollee','Ornement')
    for k in range(5):
        x=A+1.50+k*1.52;y=.21+H*(x-A)/(B-A)*.31
        with m.repere(x,y,ZA+.888):
            m.taille_douce((0,0,.012),(.76,.38,.04),PETROLE,BOIS,coupe=.019)
            for i in range(3):
                u=(i-1)*.18
                m.face([(u-.064,.0,.036),(u,.091,.036),(u+.064,0,.036),(u,-.091,.036)],MTS[(i+k)%4],BOIS)

# --- Actual inlaid wood small geometry ---
def inlay_rect(m,w,l,y,v):
    """Dovetailed chevron array, entire veneer surface filled by non-overlapping polygons."""
    N=12;M=6;dx=w/N;dz=l/M
    for j in range(M):
        for i in range(N):
            a=-w/2+i*dx;b=a+dx;c=-l/2+j*dz;e=c+dz
            if (i+j+v)%2:
                region=([ (a,y,c),(a,y,e),(b,y,e)],[(a,y,c),(b,y,e),(b,y,c)])
            else:region=([(a,y,c),(a,y,e),(b,y,c)],[(a,y,e),(b,y,e),(b,y,c)])
            for k,ps in enumerate(region):
                ton=MTS[(i+(j%2)*2+k+v)%4];m.face(ps,melange(ton,.91+.07*sin(i*.9+j*2)),BOIS,uv=[(q[0]/2.8,q[2]/1.35) for q in ps])

def inlay_radial(m,r,y,v):
    """Octagonal veneer wedges and nested triangles; every face series is unique and fully tiled."""
    N=8;R=(0.0,r*.34,r*.70,r)
    p=lambda rr,i:(rr*cos(tau*i/N+pi/8),y,rr*sin(tau*i/N+pi/8))
    for i in range(N):
        j=(i+1)%N;m.face([(0,y,0),p(R[1],j),p(R[1],i)],MTS[(i+2+v)%4],BOIS,uv=[(0,0),(p(R[1],j)[0]/2.8,p(R[1],j)[2]/1.35),(p(R[1],i)[0]/2.8,p(R[1],i)[2]/1.35)])
        for k in (1,2):
            a,b,c,d=p(R[k],i),p(R[k],j),p(R[k+1],j),p(R[k+1],i)
            for ii,ps in enumerate(((a,b,c),(a,c,d))):m.face(ps,MTS[(i+k+ii+v)%4],BOIS,uv=[(q[0]/2.8,q[2]/1.35) for q in ps])

def boite_rect(m,v=0):
    w,l,h=.67,.45,.25;wood=NOYER if v==0 else MERISIER
    m.taille_douce((0,.027,0),(w,.054,l),wood,BOIS,coupe=.017)
    m.bloc((0,.135,0),(w-.06,.172,l-.055),wood,BOIS)
    for s in (-1,1):
        m.taille_douce((s*(w*.5-.028),.137,0),(.056,.178,l-.021),wood,BOIS,coupe=.014)
        for t in (-1,1):
            m.taille_douce((s*(w*.5-.031),.14,t*(l*.5-.024)),(.047,.156,.044),MIEL,BOIS,coupe=.010)
            for yy in (.09,.18):
                m.boule((s*(w*.5-.031),yy,t*(l*.5-.001)),(.008,.008,.003),NOYER,BOIS,10,5)
        m.taille_douce((0,.137,s*(l*.5-.028)),(w-.054,.178,.056),wood,BOIS,coupe=.014)
    m.taille_douce((0,.238,0),(w-.015,.035,l-.015),wood,BOIS,coupe=.013)
    # Finely segmented strips instead of overlapping decorative skins; exact top at .2555.
    inlay_rect(m,w-.10,l-.10,.257,v)
    for x in (-w*.45,w*.45):m.poutre((x,.26,-l*.43),(x,.26,l*.43),.012,ERABLE,BOIS)
    for z in (-l*.43,l*.43):m.poutre((-w*.45,.26,z),(w*.45,.26,z),.012,ERABLE,BOIS)
    for u in (-w*.27,w*.27):
        m.taille_douce((u,.222,-l*.5),(.10,.064,.023),OR,LAITON,coupe=.008)
        m.fut((u-.041,.23,-l*.5-.012),(u+.041,.23,-l*.5-.012),.012,.012,OR,LAITON,16)
        m.fut((u-.022,.23,-l*.5-.012),(u+.022,.23,-l*.5-.012),.014,.014,FERNOIR,FER,16)
        for k in (-1,1):m.boule((u+k*.022,.204,-l*.5-.014),(.006,.006,.003),FERNOIR,FER,10,5)
    m.taille_douce((0,.193,l*.5),(.067,.080,.027),OR,LAITON,coupe=.012)
    m.boule((0,.204,l*.5+.016),(.011,.013,.003),FERNOIR,FER,14,7)
    m.poutre((0,.169,l*.5+.016),(0,.195,l*.5+.016),.009,FERNOIR,FER)
    for u in (-.023,.023):
        for yy in (.169,.217):m.boule((u,yy,l*.5+.015),(.005,.005,.0028),NOYER,BOIS,10,5)

def boite_oct(m,v=0):
    n=8;r=.30;h=.19
    # Octagonal body side strips and turned shallow plinth; bevel and joint at each facet.
    m.fut((0,0,0),(0,.042,0),r*.93,r*.97,NOYER,BOIS,n,angle=pi/8)
    m.fut((0,.042,0),(0,.167,0),r*.96,r*.93,MERISIER,BOIS,n,angle=pi/8)
    m.fut((0,.167,0),(0,.202,0),r*.99,r*.995,NOYER,BOIS,n,angle=pi/8)
    inlay_radial(m,r*.87,.204,v)
    for i in range(n):
        a=(i+.5)*tau/n+pi/8;rr=r*.885
        p=(rr*cos(a),.105,rr*sin(a));q=(rr*cos(a),.160,rr*sin(a));m.poutre(p,q,.021,ERABLE,BOIS)
    m.taille_douce((0,.14,r*.91),(.071,.058,.020),OR,LAITON,coupe=.012)

def boite_ouverte(m,v=0):
    """Open memento box with actual bottom and wall thickness; fixed partially raised lid, interior letters."""
    w,l=.71,.50
    m.taille_douce((0,.027,0),(w,.054,l),NOYER,BOIS,coupe=.018)
    for s in (-1,1):
        m.taille_douce((s*.326,.12,0),(.052,.185,l-.018),MERISIER,BOIS,coupe=.012)
        m.taille_douce((0,.12,s*.224),(w-.040,.185,.052),MERISIER,BOIS,coupe=.012)
    for u in (-.22,.22):
        m.taille_douce((u,.177,-.249),(.095,.071,.017),OR,LAITON,coupe=.007)
        m.fut((u-.046,.203,-.249),(u+.046,.203,-.249),.016,.016,OR,LAITON,20)
        for d0 in (-.022,.022):m.boule((u+d0,.161,-.260),(.006,.006,.004),FERNOIR,FER,12,6)
    for u in (-.327,.327):
        for t in (-.224,.224):
            m.taille_douce((u,.12,t),(.044,.17,.044),NOYER,BOIS,coupe=.012)
    # Lid rectangle hinged at back and leaning upward 62 degrees. Geometry in local X/Y/Z.
    ang=62*pi/180;co,si=cos(ang),sin(ang)
    def p(u,v,w0):return u,.207+v*si+w0*co,-.23+v*co-w0*si
    face=[(-w*.5,0),(-w*.5,l),(w*.5,l),(w*.5,0)]
    p0=[p(u,v,-.015) for u,v in face];p1=[p(u,v,.015) for u,v in face]
    m.face(p0,NOYER,BOIS);m.face(p1[::-1],NOYER,BOIS)
    for i in range(4):j=(i+1)%4;m.face([p0[i],p0[j],p1[j],p1[i]],MIEL,BOIS)
    for i in range(8):
        u=-w*.42+i*w*.84/8;u1=u+w*.84/8
        for j in range(5):
            v0=.04+j*(l-.08)/5;v1=v0+(l-.08)/5
            m.face([p(u,v0,-.017),p(u,v1,-.017),p(u1,v1,-.017),p(u1,v0,-.017)],MTS[(i+j+v)%4],BOIS)
    # Letter pile and child's small carved keepsake, no copyrighted image.
    for i in range(4):m.taille_douce((-.13,.069+i*.021,0),(.28,.019,.24),melange(LIN,.85+.05*i),ÉTOFFE,coupe=.009)
    m.poutre((-.25,.148,0),(-.012,.148,0),.013,PRUNE,ÉTOFFE)
    m.taille_douce((.19,.084,.08),(.20,.059,.19),MIEL,BOIS,coupe=.025)
    for i in range(5):
        a=tau*i/5;m.face([(.19,.116,.08),(.19+.067*cos(a),.116,.08+.067*sin(a)),(.19+.041*cos(a+.4),.116,.08+.041*sin(a+.4))],NOYER,BOIS)

def instance_boite(d,x,z,y,a,typ,v=0):
    funcs=(boite_rect,boite_oct,boite_ouverte);name=('Rect','Octo','Ouverte')[typ]
    d.serie('CoffretMemoire'+name+str(v),(x,y,z),a,funcs[typ],v)

def bibliotheque(d,x,z,y,a,w=2.65,v=0):
    m=d.lot('BancCoffretsCollection','Mobilier')
    with place(d,m,x,z,y,w,.82,1.91,a):
        # Distinct shelf construction, exposed vertical dovetails and boards visibly supported.
        for u in (-w*.455,w*.455):
            for t in (-.32,.32):
                m.taille_douce((u,.94,t),(.14,1.88,.13),NOYER,BOIS,coupe=.024)
                for yy in (.24,.90,1.51):m.taille_douce((u,yy,t),(.17,.072,.16),ERABLE,BOIS,coupe=.012)
        for u in (-w*.455,w*.455):m.bloc((u,.94,-.01),(.09,1.73,.63),PETROLE,BOIS)
        for yy in (.24,.87,1.39):
            for t in (-.26,0,.26):m.taille_douce((0,yy,t),(w-.08,.08,.251),melange(MIEL,.87+.07*(t==0)),BOIS,k=0,coupe=.017)
            for u in (-w*.43,w*.43):m.taille_douce((u,yy-.053,0),(.12,.06,.70),NOYER,BOIS,coupe=.016)
        m.taille_douce((0,1.83,0),(w,.17,.80),NOYER,BOIS,coupe=.045)
        for i in (-1,0,1):m.taille_douce((i*w*.28,.69,-.36),(.055,.91,.04),ERABLE,BOIS,coupe=.014)
    for k,yy in enumerate((.282,.912,1.432)):
        for j in (-1,1):
            u=j*w*.26;z0=.022*sin(k+j);xx=x+u*cos(a)-z0*sin(a);zz=z+u*sin(a)+z0*cos(a)
            typ=(k+j+v)%2;instance_boite(d,xx,zz,y+yy,a+.035*(j-k),typ,(j+k+v)%2)

def etabli(d,x,z,y,a):
    m=d.lot('EtabliPlacagesPresse','Mobilier')
    with place(d,m,x,z,y,3.0,1.32,1.07,a):
        for u in (-1.30,1.30):
            for t in (-.49,.49):
                m.taille_douce((u,.43,t),(.18,.86,.19),NOYER,BOIS,coupe=.036)
                for yy in (.17,.69):m.taille_douce((u,yy,t),(.21,.045,.23),ERABLE,BOIS,coupe=.012)
            m.poutre((u,.22,-.48),(u,.66,.48),.075,MIEL,BOIS)
        for t in (-.54,.54):m.taille_douce((0,.74,t),(2.80,.22,.134),NOYER,BOIS,coupe=.027)
        for t in (-.51,-.255,0,.255,.51):m.taille_douce((0,.93,t),(3.0,.157,.246),melange(MIEL,.94+.06*sin(t*5)),BOIS,k=0,coupe=.018)
        # Separate veneer sheets with varying thickness, edge grain and true pile on the work surface.
        for k in range(6):
            u=-.98+.012*sin(k);zz=-.18+.012*cos(k);m.taille_douce((u,1.024+k*.014,zz),(.75-.018*k,.013,.37-.012*k),MTS[k%4],BOIS,coupe=.004)
        # Dry press represented as a compact decorative frame, jaws supported above tabletop.
        for u in (-.54,.12):
            m.taille_douce((u,1.095,-.23),(.10,.17,.54),NOYER,BOIS,coupe=.018)
            m.fut((u,1.18,-.23),(u,1.44,-.23),.021,.020,FERNOIR,FER,24)
            m.fut((u,1.159,-.23),(u,1.194,-.23),.045,.044,OR,LAITON,24)
            m.fut((u,1.401,-.23),(u,1.45,-.23),.033,.032,NOYER,BOIS,24)
            m.courbe([(u+.024*cos(tau*k/24),1.195+.202*k/144,-.23+.024*sin(tau*k/24)) for k in range(145)],.0045,OR,LAITON,8)
            m.fut((u-.09,1.43,-.23),(u+.09,1.43,-.23),.012,.012,NOYER,BOIS,20)
            for t in (-.091,.091):m.boule((u+t,1.43,-.23),(.022,.025,.023),MIEL,BOIS,16,8)
        m.taille_douce((-.21,1.18,-.23),(.77,.082,.48),ERABLE,BOIS,coupe=.019)
        m.taille_douce((-.21,1.095,-.23),(.52,.063,.35),MERISIER,BOIS,coupe=.014)
        for i in range(3):m.taille_douce((-.21,1.134+i*.007,-.23),(.45-i*.019,.006,.29-i*.012),MTS[i],BOIS,coupe=.002)
        for t in (-.228,.228):
            m.taille_douce((-.21,1.184,-.23+t),(.71,.035,.031),NOYER,BOIS,coupe=.008)
            for u in (-.51,.09):m.boule((u,1.207,-.23+t),(.013,.009,.012),OR,LAITON,12,6)
        # In-progress inlay panel, tessellated exact wood facets.
        m.taille_douce((-.48,1.034,.31),(.59,.045,.39),NOYER,BOIS,coupe=.012)
        with m.repere(-.48,1.058,.31):inlay_rect(m,.54,.34,0,1)
        # Small hand tools, glue pot, scraps laid irregularly not repeated rows. No weapon details.
        m.fut((.18,1.010,.22),(.40,1.010,.22),.037,.031,NOYER,BOIS,20)
        m.poutre((.38,1.01,.22),(.58,1.010,.22),.026,FERNOIR,FER)
        m.taille_douce((.15,1.026,-.49),(.23,.05,.15),MTS[1],BOIS,coupe=.01)
        for i in range(5):
            xx=.27+.12*sin(i*1.9);zz=.42+.045*cos(i*2.7);m.face([(xx-.025,1.011,zz-.025),(xx+.035,1.011,zz-.012),(xx+.016,1.012,zz+.027)],MTS[i%4],BOIS)
        profil(m,.36,1.009,-.43,[(0,.072),(.034,.12),(.18,.107),(.21,.12)],ROSE,ÉMAIL,n=32)
    # Finished/open memory chest near work front, physically supported on top.
    u=.99;t=.18;xx=x+u*cos(a)-t*sin(a);zz=z+u*sin(a)+t*cos(a);instance_boite(d,xx,zz,y+1.01,a+.04,2,0)
    d.lumiere((x-.22*sin(a),y+2.18,z+.22*cos(a)),'f2ce90',3.3,1.36,.18)

def placages(d,x,z,y,a,w=2.65):
    m=d.lot('RayonPlacagesRangements','Mobilier')
    with place(d,m,x,z,y,w,.77,1.61,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,.77,0),(.17,1.54,.70),NOYER,BOIS,coupe=.027)
        for yy in (.20,.65,1.14,1.53):m.taille_douce((0,yy,0),(w,.10,.75),MIEL,BOIS,coupe=.026)
        # Raw veneer planks stacked in shallow slots, varying lengths/thickness/wood tones.
        for k,yy in enumerate((.255,.705,1.195)):
            for i in range(5):
                u=-w*.32+i*.014;lb=(w*.58)-i*.035;m.taille_douce((u+.32,yy+i*.027,-.13+.024*sin(i)),(lb,.024,.48-.028*i),MTS[(i+k)%4],BOIS,coupe=.007)
            if k!=1:
                for i in range(3):m.taille_douce((w*.29,yy+.023*i,.10),(w*.24,.021,.38-.032*i),MTS[(i+k+1)%4],BOIS,coupe=.006)
        for u in (-w*.24,w*.24):m.taille_douce((u,1.56,0),(.075,.070,.69),NOYER,BOIS,coupe=.014)

def buffet(d,x,z,y,a,w=2.25,v=0):
    m=d.lot('BuffetsMemoiresJointifs','Mobilier')
    with place(d,m,x,z,y,w,.72,1.0,a):
        for u in (-w*.42,w*.42):
            for t in (-.26,.26):m.taille_douce((u,.09,t),(.15,.18,.15),NOYER,BOIS,coupe=.030)
        m.taille_douce((0,.395,0),(w-.09,.52,.67),MIEL,BOIS,coupe=.045)
        for u in (-w*.25,w*.25):
            m.taille_douce((u,.40,.335),(w*.44,.46,.05),PETROLE if v==0 else PRUNE,BOIS,coupe=.021)
            m.taille_douce((u,.40,.364),(w*.34,.32,.025),NOYER,BOIS,coupe=.015)
            for k in (-1,1):
                xx=u+k*.14
                m.face([(xx-.06,.34,.379),(xx,.44,.379),(xx+.06,.34,.379),(xx,.25,.379)],MIEL,BOIS)
            m.boule((u+w*.115,.40,.383),(.032,.032,.024),OR,LAITON,18,8)
        for u in (-w*.25,w*.25):
            m.taille_douce((u,.737,.32),(w*.44,.15,.073),NOYER,BOIS,coupe=.018)
            m.poutre((u-.069,.74,.375),(u+.069,.74,.375),.021,OR,LAITON)
        m.taille_douce((0,.92,0),(w,.16,.71),NOYER,BOIS,coupe=.039)
    if v!=2 and y==0:
        for i in (-1,1):
            u=i*w*.21;xx=x+u*cos(a);zz=z+u*sin(a);instance_boite(d,xx,zz,y+1.001,a+.08*i,0 if i<0 else 1,v%2)

def recipient(m,x,y,z,prof,ton,mat=ÉMAIL,n=44):
    rows=[[(x+r*cos(tau*k/n),y+yy,z+r*sin(tau*k/n))for k in range(n)]for yy,r in prof]
    normals=[]
    for i,(yy,r) in enumerate(prof):
        a,b=prof[max(0,i-1)],prof[min(len(prof)-1,i+1)];dy=b[0]-a[0];dr=b[1]-a[1];l=sqrt(dy*dy+dr*dr) or 1
        normals.append([(dy*cos(tau*k/n)/l,-dr/l,dy*sin(tau*k/n)/l)for k in range(n)])
    for i,(a,b)in enumerate(zip(rows,rows[1:])):
        for k in range(n):
            j=(k+1)%n;ps=[a[k],b[k],b[j],a[j]];ns=[normals[i][k],normals[i+1][k],normals[i+1][j],normals[i][j]]
            m.face(ps,melange(ton,.91+.048*sin(i*.36)),mat,normales=ns)
    m.face(rows[0],melange(ton,.8),mat);m.face(rows[-1][::-1],melange(ton,.84),mat)

def table_repas(d,x,z,y):
    m=d.lot('TableFamilleSouvenirs','Mobilier')
    with place(d,m,x,z,y,2.38,1.16,.94,0):
        for u in (-.99,.99):
            for t in (-.44,.44):
                profil(m,u,0,t,[(0,.095),(.09,.083),(.20,.086),(.32,.048),(.62,.061),(.72,.087)],NOYER,BOIS,n=20)
                m.boule((u,.15,t),(.080,.067,.080),MIEL,BOIS,24,12)
        m.taille_douce((0,.68,0),(2.18,.15,.12),NOYER,BOIS,coupe=.021)
        for t in (-.43,-.14,.14,.43):m.taille_douce((0,.805,t),(2.38,.13,.275),melange(MIEL,.92+.08*cos(t*4)),BOIS,k=0,coupe=.018)
        # Woven table runner, dishes and two mugs; uses and contact implied.
        m.taille_douce((0,.881,0),(.53,.022,1.08),PRUNE,ÉTOFFE,coupe=.006)
        for t in (-.42,.42):
            for i in range(-4,5):m.poutre((i*.053,.894,t),(i*.053+.008,.894,t+.028),.006,LIN,ÉTOFFE)
        # Truly hollow three settings, different food portions and usable spoon bowls.
        for j,(u,t) in enumerate(((-.80,.21),(.79,-.26),(.30,.33))):
            tone=(IV,"b3b0a1","c2a687")[j];rad=(.162,.172,.143)[j]
            recipient(m,u,.873,t,[(0,.092),(.020,.135),(.048,rad),(.061,rad+.004),(.070,rad-.007),(.057,rad-.028),(.030,.093),(.024,.012)],tone,ÉMAIL,44)
            for k in range(2+j%2):
                phi=tau*k/(2+j%2)
                m.boule((u+.05*cos(phi),.938,t+.056*sin(phi)),(.042+.006*(j%2),.034,.046),("bf8d47","a4774d","8e8d55")[(j+k)%3],FRUIT,24,12)
            cx=u+(.23 if j==0 else -.24);cz=t+(-.15 if j==1 else .13)
            recipient(m,cx,.873,cz,[(0,.042),(.019,.059),(.14,.075),(.158,.070),(.149,.055),(.034,.040),(.022,.007)],("a96e57","6b8a83","d7c6a9")[j],ÉMAIL,36)
            sg=1 if j!=1 else -1
            m.courbe([(cx+sg*.068,.92,cz),(cx+sg*.116,.924,cz),(cx+sg*.123,.987,cz),(cx+sg*.068,1.005,cz)],.013,("a96e57","6b8a83","d7c6a9")[j],ÉMAIL,12)
            # Concave spoon with thick rim and handle, distinct from a mere stick.
            su=u-.19 if j!=1 else u+.19;st=t-.10
            for k in range(18):
                p0=tau*k/18;p1=tau*(k+1)/18
                q=[(su+.041*cos(p0),.899,st+.026*sin(p0)),(su+.019*cos(p0),.890,st+.013*sin(p0)),(su+.019*cos(p1),.890,st+.013*sin(p1)),(su+.041*cos(p1),.899,st+.026*sin(p1))]
                m.face(q,ERABLE,BOIS)
            m.boule((su,.887,st),(.020,.006,.014),ERABLE,BOIS,22,10)
            m.poutre((su,.898,st+.025),(su+.014,.897,st+.161),.013,NOYER,BOIS)
        # Shared hollow jug, real interior profile and sculpted handle.
        recipient(m,-.18,.894,-.27,[(0,.078),(.028,.126),(.14,.153),(.31,.130),(.40,.083),(.418,.091),(.426,.078),(.414,.062),(.30,.105),(.12,.133),(.058,.024)],PETROLE,ÉMAIL,56)
        m.courbe([(-.046,1.05,-.27),(.06,1.10,-.27),(.067,1.244,-.27),(-.088,1.281,-.27)],.018,PETROLE,ÉMAIL,14)
        # Portion of bread on wooden platter and folded napkin with raised hem.
        m.taille_douce((-.30,.893,.09),(.36,.041,.26),NOYER,BOIS,coupe=.035)
        m.boule((-.30,.969,.09),(.120,.065,.09),"ad874b",PATE,34,14,nuance=.019)
        m.boule((-.22,.956,.15),(.067,.038,.057),"c3a06b",PATE,28,12)
        m.taille_douce((.10,.906,-.425),(.25,.023,.18),LIN,ÉTOFFE,coupe=.011)
        m.courbe([(-.025,.922,-.36),(.10,.932,-.36),(.225,.922,-.36)],.005,ROSE,ÉTOFFE,8)

def banc(d,x,z,y,a,w=1.86,v=0):
    m=d.lot('BancCoussinsSouvenirs','Mobilier')
    with place(d,m,x,z,y,w,.68,.99,a):
        for u in (-w*.41,w*.41):
            m.taille_douce((u,.23,0),(.18,.46,.56),NOYER,BOIS,coupe=.034)
            m.taille_douce((u,.22,.28),(.10,.066,.026),ERABLE,BOIS,coupe=.012)
        m.taille_douce((0,.49,0),(w,.16,.68),MIEL,BOIS,coupe=.040)
        for i in (-1,1):
            u=i*w*.23;m.taille_douce((u,.606,.03),(w*.43,.092,.52),PRUNE if (v+i)%2 else BLEU,ÉTOFFE,coupe=.039)
            for t in (-.19,.25):m.poutre((u-w*.17,.645,t),(u+w*.17,.645,t),.006,LIN,ÉTOFFE)
        for u in (-w*.40,w*.40):m.poutre((u,.56,-.27),(u,.97,-.32),.072,NOYER,BOIS)
        m.taille_douce((0,.92,-.31),(w-.12,.17,.10),PETROLE,BOIS,coupe=.026)
        for i in (-1,0,1):
            u=i*w*.22;m.face([(u-.045,.92,-.256),(u,.984,-.256),(u+.045,.92,-.256),(u,.857,-.256)],MIEL,BOIS)

def oreiller(m,u,y,z,w,l,h,tone):
    N,M=48,20
    def vert(t,a):
        c,si=cos(a),sin(a);r=max(0.,sin(t))
        x=w*.5*(1 if c>=0 else -1)*abs(c)**.63*r**.77
        zz=l*.5*(1 if si>=0 else -1)*abs(si)**.66*r**.77
        yy=y+h*.5*cos(t)*(1-.13*cos(3*a)*r**2)+.007*sin(5*a)*r
        return (u+x,yy,z+zz)
    def data(t,a):
        p=vert(t,a);eps=.0005
        a1,a2=vert(t,a-eps),vert(t,a+eps);b1,b2=vert(max(0,t-eps),a),vert(min(pi,t+eps),a)
        v=tuple(a2[i]-a1[i] for i in range(3));w0=tuple(b2[i]-b1[i] for i in range(3))
        q=(v[1]*w0[2]-v[2]*w0[1],v[2]*w0[0]-v[0]*w0[2],v[0]*w0[1]-v[1]*w0[0]);l2=sqrt(sum(c*c for c in q))
        return p,tuple(c/l2 for c in q) if l2>1e-10 else (0,1 if t<pi/2 else -1,0),(a/tau,t/pi*.6)
    rings=[[data(pi*j/M,tau*k/N) for k in range(N)] for j in range(1,M)]
    def face(ps,v):
        m.face([p[0] for p in ps],melange(tone,v),ÉTOFFE,normales=[p[1] for p in ps],uv=[p[2] for p in ps])
    for k in range(N):
        j=(k+1)%N;face([data(0,tau*(k+.5)/N),rings[0][j],rings[0][k]],1.0)
    for i,(r,s) in enumerate(zip(rings,rings[1:])):
        for k in range(N):
            j=(k+1)%N;face([r[k],r[j],s[j],s[k]],.84 if i==M//2-2 else .98+.018*sin(i))
    for k in range(N):
        j=(k+1)%N;face([data(pi,tau*(k+.5)/N),rings[-1][k],rings[-1][j]],.9)

def lit(d,x,z,y,a,v):
    w,l=(1.92,2.18) if v==0 else (1.24,2.08);m=d.lot('LitsSouvenirsChevets','Mobilier')
    with place(d,m,x,z,y,w,l,1.08,a):
        for u in (-w*.42,w*.42):
            for t in (-l*.43,l*.43):
                profil(m,u,0,t,[(0,.086),(.14,.08),(.29,.06),(.43,.066),(.49,.087),(.75 if t>0 else 1.02,.067)],NOYER,BOIS,n=22)
                m.boule((u,.78 if t>0 else 1.06,t),(.07,.07,.07),MIEL,BOIS,24,12)
        for t in (-l*.42,l*.42):m.taille_douce((0,.52,t),(w-.075,.18,.14),PETROLE if v==0 else PRUNE,BOIS,coupe=.028)
        for u in (-w*.43,w*.43):m.taille_douce((u,.52,0),(.14,.18,l-.14),NOYER,BOIS,coupe=.025)
        m.taille_douce((0,.67,0),(w-.12,.175,l-.11),LIN,ÉTOFFE,coupe=.051)
        m.taille_douce((0,.86,-l*.43),(w-.13,.31,.095),NOYER,BOIS,coupe=.032)
        for u in (-w*.27,0,w*.27):m.taille_douce((u,.864,-l*.43+.052),(w*.22,.20,.024),MIEL,BOIS,coupe=.014)
        # Woven blanket with deformed geometric panels and hem; no separate painted fold ropes.
        N,M=30,32;z0=-.22;z1=(l-.11)*.5+.009;rx=(w-.12)*.5+.008
        def pt(i,j):
            u=-rx+2*rx*i/N;z=z0+(z1-z0)*j/M
            # Rounded foot corners clear the turned posts on both bed sizes.
            taper=max(0.,min(1.,(z-(.43*l-.25))/.15));u*=1-.28*taper*taper*(3-2*taper)
            env=sin(pi*i/N)**.55*sin(pi*j/M)**.55
            yy=.800+env*(.014*sin(z*18+u*5)+.010*sin(u*21-z*8))-.005*cos(u*5)*(j/M)**2;return u,yy,z
        rows=[[pt(i,j) for i in range(N+1)] for j in range(M+1)]
        for j in range(M):
            for i in range(N):
                ps=[rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]];tone=MIEL if i in (2,3,N-4,N-3) or j in (2,3,M-4,M-3) else (PETROLE if v==0 else PRUNE)
                m.face(ps,melange(tone,.92+.068*sin(i*.81+j*.33)),ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3) for a in ps])
        border=rows[0]+[r[-1] for r in rows[1:]]+rows[-1][-2::-1]+[r[0] for r in rows[-2:0:-1]]
        for i,a0 in enumerate(border):
            b=border[(i+1)%len(border)];dist=sqrt((b[0]-a0[0])**2+(b[2]-a0[2])**2)
            # Deeper free edges, thin head hem; run from the exact mattress top .7575.
            def bas(q,k):
                loose=(abs(q[0])>(w-.12)*.5 or q[2]>(l-.11)*.5) and abs(q[2]-z0)>.015
                return .714+.013*sin(k*.44) if loose else .759
            ya,yb=bas(a0,i),bas(b,i+1)
            m.face([a0,b,(b[0],yb,b[2]),(a0[0],ya,a0[2])],PETROLE if v==0 else PRUNE,ÉTOFFE,uv=[(0,(a0[1]-ya)/1.3),(dist/1.3,(b[1]-yb)/1.3),(dist/1.3,0),(0,0)])
        for u in ((-w*.22,w*.22) if v==0 else (0,)):
            oreiller(m,u,.824,-l*.28,w*(.34 if v==0 else .63),.45,.134,LIN if v==0 else "d6c6b0")

def table_lecture(d,x,z,y,a,v):
    # The child's cabinet is an open shelf and drawing station; the adult's a letter secretary.
    m=d.lot('SecretaireSouvenirs','Mobilier')
    with place(d,m,x,z,y,1.61,.80,1.23,a):
        for u in (-.66,.66):
            for t in (-.29,.29):m.taille_douce((u,.42,t),(.13,.84,.14),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,.79,0),(1.60,.17,.79),MIEL,BOIS,coupe=.037)
        if v==1:
            m.taille_douce((0,1.03,-.25),(1.53,.28,.29),PETROLE,BOIS,coupe=.023)
            for u in (-.4,0,.4):
                m.taille_douce((u,1.025,-.091),(.37,.21,.045),NOYER,BOIS,coupe=.009)
                m.boule((u,1.024,-.062),(.026,.026,.020),OR,LAITON,18,8)
            # Adult: folded sealed letter, opened pages with abstract handwriting, hollow inkwell and quill.
            m.taille_douce((-.39,.891,.13),(.44,.024,.33),LIN,ÉTOFFE,coupe=.009)
            for i in range(5):m.poutre((-.56,.908,.027+.044*i),(-.23-.031*(i%2),.908,.027+.044*i),.004,MIEL,BOIS)
            m.taille_douce((.0,.889,.13),(.25,.020,.18),"d7c6a4",ÉTOFFE,coupe=.010)
            for k in (-1,1):m.poutre((k*.11,.902,.045),(0,.902,.13),.003,NOYER,BOIS)
            m.boule((0,.909,.13),(.022,.006,.022),ROSE,ÉMAIL,22,10)
            recipient(m,.44,.878,.055,[(0,.039),(.015,.066),(.11,.077),(.15,.040),(.154,.039),(.151,.027),(.115,.058),(.03,.022),(.02,.006)],"536b63",ÉMAIL,44)
            m.poutre((.44,1.00,.055),(.32,1.21,.087),.007,NOYER,BOIS)
            # Curved feather silhouette with a raised rachis and asymmetric vanes.
            for k in range(6):
                yy=1.055+k*.027;uu=.414-k*.015
                m.face([(uu,yy,.066),(uu-.055,yy+.018,.062),(uu-.014,yy+.048,.080)],LIN,ÉTOFFE)
            m.taille_douce((.34,1.184,-.24),(.22,.023,.16),MIEL,BOIS,coupe=.008)
            m.boule((.34,1.21,-.24),(.044,.018,.047),OR,LAITON,22,10)
        else:
            # Child: open cubby with geometric construction pieces and a little drawing slate.
            for u in (-.68,.68):
                m.taille_douce((u,1.035,-.26),(.13,.31,.29),MERISIER,BOIS,coupe=.023)
            m.taille_douce((0,1.17,-.26),(1.45,.09,.28),NOYER,BOIS,coupe=.026)
            m.taille_douce((0,1.00,-.39),(1.39,.24,.055),PRUNE,BOIS,coupe=.014)
            for j,u in enumerate((-.43,-.10,.25,.49)):
                t=-.24
                m.taille_douce((u,.933+.028*(j%2),t),(.18,.10+.056*(j%2),.18),MTS[j],BOIS,coupe=.03)
                m.face([(u-.063,.988+.056*(j%2),t-.058),(u+.06,.988+.056*(j%2),t-.058),(u,.988+.056*(j%2),t+.063)],MTS[(j+1)%4],BOIS)
            # Slate supported by two hinged feet; original simple drawing, no real text.
            for u in (-.57,-.19):m.poutre((u,.879,.10),(u,1.055,-.05),.042,NOYER,BOIS)
            p0=[(-.62,.902,.26),(-.12,.902,.26),(-.12,1.085,-.11),(-.62,1.085,-.11)]
            p1=[(u,yy+.025,t)for u,yy,t in p0]
            m.face(p1,NOYER,BOIS);m.face(p0[::-1],MIEL,BOIS)
            for i in range(4):
                j=(i+1)%4;m.face([p0[i],p0[j],p1[j],p1[i]],MIEL,BOIS)
            def card(u,t):return (u, .927+(.26-t)*.183/.37+.003,t)
            m.face([card(-.58,.22),card(-.16,.22),card(-.16,-.075),card(-.58,-.075)],"a4a39a",ÉTOFFE)
            m.courbe([card(-.54,.15),card(-.46,.01),card(-.37,.11),card(-.29,-.045),card(-.20,.12)],.006,IV,ÉTOFFE,8)
            m.poutre((-.06,.889,.18),(.16,.889,.12),.013,NOYER,BOIS)
            m.taille_douce((.38,.896,.10),(.29,.037,.27),ERABLE,BOIS,coupe=.014)
            for k in range(4):
                t=.10+(k%2-.5)*.11;u=.38+(k//2-.5)*.12
                m.taille_douce((u,.955,t),(.096,.08,.096),MTS[k],BOIS,coupe=.017)

def coffret_personnel(m,x,z,v):
    # A new intimate box, hinged lid and actual lining/contents, distinct from production stock.
    with m.repere(x,0,z):
        w,l=.53,.40
        m.taille_douce((0,.027,0),(w,.054,l),NOYER,BOIS,coupe=.015)
        for u in (-w*.45,w*.45):m.taille_douce((u,.116,0),(.049,.17,l-.015),MERISIER,BOIS,coupe=.012)
        for t in (-l*.44,l*.44):m.taille_douce((0,.115,t),(w-.032,.17,.047),MERISIER,BOIS,coupe=.012)
        m.taille_douce((0,.069,0),(w-.13,.029,l-.12),PRUNE if v==0 else PETROLE,ÉTOFFE,coupe=.015)
        for u in (-.17,.17):
            m.taille_douce((u,.16,-l*.5),(.069,.051,.021),OR,LAITON,coupe=.007)
            m.fut((u-.033,.189,-l*.5-.006),(u+.033,.189,-l*.5-.006),.011,.011,OR,LAITON,20)
        ang=72*pi/180;co,si=cos(ang),sin(ang)
        def p(u,v,d):return u,.19+v*si+d*co,-.186+v*co-d*si
        pp=[(-w*.5,0),(-w*.5,l),(w*.5,l),(w*.5,0)];a=[p(u,v,-.014)for u,v in pp];b=[p(u,v,.014)for u,v in pp]
        m.face(a,NOYER,BOIS);m.face(b[::-1],NOYER,BOIS)
        for i in range(4):
            j=(i+1)%4;m.face([a[i],a[j],b[j],b[i]],MIEL,BOIS)
        for k in range(6):
            for j in range(4):
                u0=-.22+k*.073;u1=u0+.073;v0=.045+j*.082;v1=v0+.082
                m.face([p(u0,v0,-.017),p(u0,v1,-.017),p(u1,v1,-.017),p(u1,v0,-.017)],MTS[(k+j+v)%4],BOIS)
        if v==0:
            # Pendant and ribbon kept in the lining; a tiny circular wood-inlay medallion.
            m.fut((-.10,.087,.015),(-.10,.105,.015),.067,.067,OR,LAITON,38)
            m.fut((-.10,.106,.015),(-.10,.111,.015),.049,.049,MERISIER,BOIS,36)
            for k in range(5):
                t=tau*k/5;m.face([(-.10,.113,.015),(-.10+.037*cos(t),.113,.015+.037*sin(t)),(-.10+.020*cos(t+.43),.113,.015+.020*sin(t+.43))],ERABLE,BOIS)
            m.courbe([(-.16,.098,.035),(-.18,.098,-.035),(-.10,.096,-.071),(.035,.097,-.058),(.12,.096,.018),(.12,.094,.084)],.007,LIN,ÉTOFFE,10)
            m.taille_douce((.117,.097,.027),(.15,.024,.20),LIN,ÉTOFFE,coupe=.008)
            m.boule((.117,.113,.027),(.018,.006,.02),ROSE,ÉMAIL,18,8)
        else:
            for k in range(3):
                u=-.13+k*.125
                m.taille_douce((u,.114,.05),(.083,.059,.095),MTS[k],BOIS,coupe=.026)
                m.face([(u-.033,.146,.025),(u+.033,.146,.025),(u,.146,.075)],MTS[(k+1)%4],BOIS)
            m.taille_douce((0,.094,-.08),(.30,.031,.13),LIN,ÉTOFFE,coupe=.012)
            m.courbe([(-.12,.113,-.08),(0,.121,-.07),(.12,.113,-.08)],.005,PRUNE,ÉTOFFE,8)

def jouet_enfant(m,x,y,z):
    # Carved rolling rabbit with real turned wheel axles and small upright ears.
    with m.repere(x,y,z):
        m.taille_douce((0,.065,0),(.36,.09,.23),ERABLE,BOIS,coupe=.024)
        for u in (-.112,.112):
            m.fut((u,.075,-.145),(u,.075,.145),.017,.017,NOYER,BOIS,22)
            for t in (-.14,.14):
                m.fut((u,.075,t-.022),(u,.075,t+.022),.059,.059,MERISIER,BOIS,32)
                m.fut((u,.075,t-.025),(u,.075,t+.025),.018,.018,OR,LAITON,22)
        m.boule((-.02,.169,0),(.13,.096,.077),ERABLE,BOIS,42,18)
        m.boule((.095,.206,0),(.07,.071,.061),MIEL,BOIS,36,16)
        m.boule((-.147,.169,0),(.038,.037,.039),MIEL,BOIS,28,12)
        for t in (-.030,.030):m.boule((.095,.298,t),(.027,.073,.018),MERISIER,BOIS,28,14)
        for t in (-.054,.054):m.boule((.125,.221,t),(.012,.012,.007),NOYER,BOIS,20,10)
        m.boule((.163,.201,0),(.011,.013,.012),ROSE,BOIS,18,8)
        m.courbe([(.16,.072,.0),(.22,.063,.05),(.29,.035,.16)],.008,PRUNE,ÉTOFFE,10)

def buffet_prive_decor(d,x,z,y,a,v):
    m=d.lot('SouvenirsPrivesHabites','Mobilier')
    with m.repere(x,y+1.001,z,a):
        if v==0:
            coffret_personnel(m,-.48,-.02,0)
            # Folded written keepsake and small framed original landscape, not copied images.
            m.taille_douce((.36,.017,.09),(.43,.033,.28),LIN,ÉTOFFE,coupe=.010)
            for k in range(4):m.poutre((.19,.038,.0+k*.051),(.52-.024*(k%2),.038,.0+k*.051),.004,NOYER,BOIS)
            m.boule((.36,.040,.17),(.024,.006,.022),ROSE,ÉMAIL,20,8)
            m.taille_douce((.43,.197,-.18),(.42,.34,.058),NOYER,BOIS,coupe=.024)
            m.bloc((.43,.197,-.145),(.34,.26,.014),LIN,ÉTOFFE)
            for j in range(3):
                u=.43+(j-1)*.101;m.face([(u-.048,.092,-.136),(u,.278+.014*cos(j),-.136),(u+.049,.092,-.136)],BLEU,ÉTOFFE)
            m.taille_douce((.43,.030,-.18),(.47,.06,.17),MIEL,BOIS,coupe=.022)
        elif v==1:
            jouet_enfant(m,-.40,0,.03)
            coffret_personnel(m,.39,-.02,1)
        else:
            # High storage: useful linen with folded curved faces, open memento box and household jar.
            for j in range(4):
                u=-.59+.006*sin(j*1.6);t=.01+.008*cos(j);w=.67-.013*j;l=.49-.013*j
                m.taille_douce((u,.046+j*.078,t),(w,.085,l),(LIN,"c8b7a4","a7b3a5",PRUNE)[j],ÉTOFFE,coupe=.038)
                for t0 in (-l*.40,l*.40):
                    m.courbe([(u-w*.43,.051+j*.078,t+t0),(u,.066+j*.078,t+t0),(u+w*.43,.052+j*.078,t+t0)],.005,LIN,ÉTOFFE,8)
            coffret_personnel(m,.15,-.02,1)
            recipient(m,.79,.002,0,[(0,.066),(.021,.101),(.10,.129),(.29,.119),(.32,.107),(.325,.094),(.315,.085),(.11,.106),(.04,.023)],"9b9f88",ÉMAIL,44)
            m.courbe([(.91,.077,0),(.977,.135,0),(.966,.247,0),(.896,.281,0)],.014,"9b9f88",ÉMAIL,12)

def chevet_personnel(d,x,z,y,a,v):
    m=d.lot('ChevetsHabitesMemoires','Mobilier');w,l=(.79,.65) if not v else (.73,.62)
    with place(d,m,x,z,y,w,l,1.30,a):
        if v==0:
            for u in (-w*.36,w*.36):
                for t in (-l*.32,l*.32):m.taille_douce((u,.10,t),(.11,.20,.12),NOYER,BOIS,coupe=.026)
            m.taille_douce((0,.40,0),(w-.05,.43,l-.06),PETROLE,BOIS,coupe=.036)
            for j in range(2):
                yy=.31+j*.18
                m.taille_douce((0,yy,l*.5),(.63,.14,.037),MIEL,BOIS,coupe=.018)
                m.poutre((-.084,yy,l*.5+.023),(.084,yy,l*.5+.023),.013,OR,LAITON)
        else:
            m.taille_douce((0,.29,0),(w-.06,.56,l-.04),MERISIER,BOIS,coupe=.049)
            m.taille_douce((0,.31,l*.5),(.60,.33,.041),PRUNE,BOIS,coupe=.024)
            m.boule((0,.31,l*.5+.032),(.028,.028,.022),OR,LAITON,22,10)
        m.taille_douce((0,.70,0),(w,.15,l),NOYER,BOIS,coupe=.033)
        if not v:
            # Parent bedside: bound personal book and candle, ceramic cup.
            m.taille_douce((-.16,.798,-.06),(.34,.040,.31),PRUNE,BOIS,coupe=.014)
            for k in range(4):m.taille_douce((-.16,.824+k*.006,-.06),(.31,.005,.28),LIN,ÉTOFFE,coupe=.002)
            m.taille_douce((-.16,.855,-.06),(.34,.021,.31),PRUNE,BOIS,coupe=.011)
            m.courbe([(-.24,.867,-.19),(-.24,.869,.07),(-.21,.86,.12)],.006,OR,ÉTOFFE,8)
            m.fut((.20,.777,-.11),(.20,.810,-.11),.072,.079,OR,LAITON,30)
            m.fut((.20,.81,-.11),(.20,1.112,-.11),.039,.035,LIN,ÉTOFFE,26)
            m.poutre((.20,1.112,-.11),(.20,1.137,-.11),.007,FERNOIR,FER)
            recipient(m,.16,.780,.19,[(0,.041),(.016,.052),(.11,.066),(.13,.061),(.12,.049),(.03,.033),(.02,.007)],IV,ÉMAIL,32)
        else:
            # Child bedside: small memory puzzle and a folded cloth with a visible corner seam.
            m.taille_douce((-.16,.793,-.08),(.32,.035,.31),LIN,ÉTOFFE,coupe=.015)
            for k in range(3):
                m.courbe([(-.29,.818,-.17+k*.08),(-.16,.828,-.17+k*.08),(-.03,.82,-.17+k*.08)],.005,PRUNE,ÉTOFFE,8)
            m.taille_douce((.17,.798,.12),(.26,.044,.23),ERABLE,BOIS,coupe=.018)
            for k in range(4):
                u=.17+(k//2-.5)*.11;t=.12+(k%2-.5)*.095
                m.taille_douce((u,.854,t),(.093,.069,.083),MTS[k],BOIS,coupe=.018)
            m.boule((.20,.866,-.14),(.067,.091,.052),MIEL,BOIS,34,16)
            m.boule((.20,.945,-.14),(.047,.048,.045),ERABLE,BOIS,30,14)
            for u in (.179,.221):m.boule((u,.952,-.100),(.006,.006,.004),NOYER,BOIS,14,7)

def panneau(d,x,z,y,a,v):
    m=d.lot('CadresPlacagesDivers','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.029),(1.04,.78,.060),NOYER,BOIS,coupe=.021)
        m.bloc((0,0,.003),(.94,.68,.014),MERISIER,BOIS)
        # Projection fitted tiled artwork in facade plane, differing motifs not copied imagery.
        if v%2:
            for i in range(8):
                u=-.45+i*.1125;u1=u+.1125
                for j in range(5):
                    y0=-.32+j*.128;y1=y0+.128
                    m.face([(u,y0,.012),(u1,y0,.012),(u1,y1,.012)],MTS[(i+j+v)%4],BOIS)
                    m.face([(u,y0,.012),(u1,y1,.012),(u,y1,.012)],MTS[(i-j+v+1)%4],BOIS)
        else:
            for i in range(12):
                a0=tau*i/12;a1=tau*(i+1)/12
                for k in (0,1):
                    R=(.0,.13,.29);r0,r1=R[k],R[k+1]
                    ps=[(r0*cos(a0),r0*sin(a0),.012),(r1*cos(a0),r1*sin(a0),.012),(r1*cos(a1),r1*sin(a1),.012)]
                    if k:ps.append((r0*cos(a1),r0*sin(a1),.012))
                    m.face(ps,MTS[(i+k+v)%4],BOIS)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisMemoiresChevron','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),PETROLE if v==0 else PRUNE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.055,.014,l-.04),MIEL,ÉTOFFE)
        for t in (-l*.37,0,l*.37):
            for u in (-w*.22,w*.22):
                m.face([(u-.12,.039,t-.09),(u,.039,t+.11),(u+.12,.039,t-.09),(u+.070,.039,t-.13),(u,.039,t+.016),(u-.07,.039,t-.13)],LIN,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,'Maison des coffrets de mémoire, E00167',ANCHOR,NORMAL,ambiance='logis',recul=2.20)
    d.plan.update(court=NOM,superpose=True,largeur_entree=1.22,largeur_sortie=1.18,portee=3.0,accueil=2.05,orientation_accueil=1.31,
        axe=[[0,0],[0,-2.05],[0,-4.8]],eclairage={'fond':'d7d9c9','ambiant':'daddcc','energie':.38,'brume':'cfd3be','densite':.0019,'lueur':.34})
    architecture(d)
    # Left side atelier visible from entry; shelves and wood raw stock; right side quiet family.
    etabli(d,-4.87,-3.15,0,-pi/2);bibliotheque(d,-7.42,-1.0,0,pi,2.45,0);placages(d,-8.19,-3.58,0,-pi/2,2.52);placages(d,-8.0,-6.32,0,-pi/2,2.47)
    buffet(d,-5.18,-.89,0,pi,1.92,2);bibliotheque(d,7.42,-1.0,0,pi,2.42,1);table_repas(d,5.75,-3.10,0);banc(d,5.75,-1.94,0,pi,2.08,0);banc(d,5.75,-4.30,0,0,2.08,1);buffet(d,8.05,-5.25,0,pi/2,2.28,1)
    for i in (-1,1):panneau(d,i*2.09,-.30,2.13,pi,int(i>0));panneau(d,i*W/4,-D+.33,2.12,0,i+1)
    for c in (-1,1):panneau(d,c*(W/2-.31),-5.0,2.10,pi/2*c,int(c>0))
    tapis(d,0,-2.5,0,2.39,3.04,0);tapis(d,3.55,-4.84,0,1.90,1.72,1)
    # Family chambers: parents' chest and children's letter desk, landing bench and private linen.
    lit(d,-6.25,-2.15,H,pi,0);buffet(d,-4.36,-.96,H,pi,1.76,1);lit(d,6.35,-2.10,H,pi,1);table_lecture(d,8.0,-3.44,H,pi/2,0)
    buffet(d,4.35,-.96,H,pi,1.58,0);banc(d,0,-.96,H,pi,2.26,1);buffet(d,-8.12,-6.16,H,-pi/2,2.08,2);table_lecture(d,5.63,-6.02,H,0,1);banc(d,8.0,-5.70,H,pi/2,1.65,0)
    buffet_prive_decor(d,-4.36,-.96,H,pi,0);buffet_prive_decor(d,4.35,-.96,H,pi,1);buffet_prive_decor(d,-8.12,-6.16,H,-pi/2,2)
    chevet_personnel(d,-6.22,-3.76,H,0,0);chevet_personnel(d,6.20,-3.76,H,0,1)
    for i in (-1,1):panneau(d,i*2.09,-.30,H+1.91,pi,i+1);panneau(d,i*W/4,-D+.33,H+1.90,0,int(i>0))
    for c in (-1,1):panneau(d,c*(W/2-.31),-5.00,H+1.86,pi/2*c,int(c>0))
    tapis(d,0,-2.13,H,2.14,2.22,1);tapis(d,0,-6.40,H,2.91,1.38,0)
    for x,z,p,t,r,e in [(0,-2.45,H,'e8e7d2',4.6,1.39),(-5.3,-2.08,H,'f6d69d',4.5,1.61),(-7.3,-6.1,H,'e4e6d7',4.4,1.15),(5.5,-2.10,H,'ece0c0',4.6,1.42),(7.7,-5.2,H,'dce7dc',4.4,1.21),(-5.6,-2.02,H+H2,'f5ddaf',4.6,1.33),(5.6,-2.1,H+H2,'f0e2c1',4.6,1.33),(0,-2.0,H+H2,'e6e9d8',4.5,1.13),(-6.3,-6.30,H+H2,'e7e5d7',4.3,1.15),(5.8,-6.3,H+H2,'ebd9b5',4.4,1.22)]:suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[('Entrée',0,-2.05,0),('Établi',-3.20,-3.15,0),('Collection ouest',-7.30,-2.04,0),('Placages',-6.82,-4.00,0),('Réserve',-6.75,-6.32,0),('Repas',3.99,-3.10,0),('Collection est',7.42,-2.24,0),('Buffet privé',6.82,-5.25,0),('Pied volée',-6.18,ZA,0),('Palier',6.08,ZA,H),('Galerie haute',6.08,-7.17,H),('Lettre',5.63,-4.83,H),('Parents',-4.62,-2.15,H),('Enfant',4.85,-2.10,H),('Secrétaire',7.05,-3.57,H),('Réserve haute',-6.82,-6.16,H)]
    for n,x,z,y in stations:d.repere(n,x,z,y)
    vues=[('entree',(0,1.67,-2.05),(-4.87,1.28,-3.15),74),('etabli',(-3.20,1.67,-3.15),(-4.87,1.28,-3.15),74),('collection-ouest',(-7.30,1.67,-2.04),(-7.42,1.20,-1.0),73),('placages',(-6.82,1.67,-4.0),(-8.19,1.0,-3.58),72),('reserve',(-6.75,1.67,-6.32),(-8.0,.96,-6.32),72),('repas',(3.99,1.67,-3.10),(5.75,.97,-3.10),74),('collection-est',(7.42,1.67,-2.24),(7.42,1.20,-1.0),73),('buffet',(6.82,1.67,-5.25),(8.05,1.1,-5.25),73),('montee',(-6.18,1.67,ZA),(0,2.00,ZA),72),('galerie',(6.08,H+1.67,-7.17),(0,H+1.12,-3.2),74),('parents',(-4.62,H+1.67,-2.15),(-6.25,H+.90,-2.15),73),('enfant',(4.85,H+1.67,-2.1),(6.35,H+.90,-2.10),73),('secretaire',(7.05,H+1.67,-3.57),(8.0,H+1.03,-3.44),73),('lettre',(5.63,H+1.67,-4.83),(5.63,H+1.03,-6.02),73),('reserve-haute',(-6.82,H+1.67,-6.16),(-8.12,H+.9,-6.16),72),('sortie',(0,1.67,-4.5),(0,1.30,-.10),73),
        ('detail-coffret-ouvert',(-3.20,1.67,-3.15),(-4.69,1.19,-4.14),45),('detail-presse',(-3.20,1.67,-3.15),(-5.10,1.21,-2.94),46),('detail-placage',(-3.20,1.67,-3.15),(-4.56,1.065,-2.67),46),('detail-coffrets-intarsia',(-7.30,1.67,-2.04),(-7.42,1.05,-1.0),43),('detail-rayon-bois',(-6.82,1.67,-4.0),(-8.19,.90,-3.58),45),('detail-repas',(3.99,1.67,-3.10),(5.75,.93,-3.10),47),('detail-lit',(-4.62,H+1.67,-2.15),(-6.25,H+.82,-2.15),48),('detail-lettre',(7.05,H+1.67,-3.57),(7.73,H+.93,-3.07),44),('detail-secret-parent',(5.63,H+1.67,-4.83),(5.63,H+1.02,-6.02),45),('detail-reserve-haute',(-6.82,H+1.67,-6.16),(-7.93,H+1.15,-6.16),45),('detail-chevet-parents',(-5.08,H+1.67,-3.76),(-6.22,H+.91,-3.76),46),('detail-chevet-enfant',(4.85,H+1.67,-3.76),(6.20,H+.89,-3.76),46)]
    for n,e,t,f in vues:d.vue(n,e,t,f)
    d.plan['parcours']=[[0,-2.05],[-3.20,-3.15],[-3.20,-5.12],[-6.82,-5.12],[-6.82,-4],[-6.82,-2.04],[-7.30,-2.04],[-6.82,-2.04],[-6.82,-6.32],[-6.75,-6.32],[-6.18,-7.15],[-6.18,ZA],[A,ZA,0],[B,ZA,H],[6.08,ZA,H],[6.08,-7.17,H],[4.32,-7.17,H],[4.32,-4.83,H],[5.63,-4.83,H],[4.85,-4.83,H],[4.85,-2.10,H],[4.85,-4.83,H],[7.05,-4.83,H],[7.05,-3.57,H],[7.05,-4.83,H],[4.85,-4.83,H],[4.85,-2.1,H],[0,-2.15,H],[-4.62,-2.15,H],[0,-2.15,H],[0,-6.16,H],[-6.82,-6.16,H],[0,-6.16,H],[4.32,-7.17,H],[6.08,-7.17,H],[6.08,ZA,H],[B,ZA,H],[A,ZA,0],[-6.18,ZA],[-6.18,-7.15],[0,-7.15],[6.82,-7.15],[6.82,-5.25],[6.82,-6.15],[3.99,-6.15],[3.99,-3.10],[3.99,-5.25],[7.34,-5.25],[7.34,-2.24],[7.42,-2.24],[7.34,-2.24],[7.34,-5.25],[3.99,-5.25],[0,-5.25],[0,-2.05]]
    return d

def lancer():
    if '--' not in sys.argv:raise SystemExit('Indiquer RACINE_SORTIE après --')
    sortie=Path(sys.argv[sys.argv.index('--')+1]);atelier.RECETTES[KEY]=(SCENE,'interieur_e00167');SCENES[SCENE]='interieurs_001'
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/'jeu/monde/interieurs_001_additions';dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+'.json')).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf8',newline='\n')
if __name__=='__main__':lancer()
