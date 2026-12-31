"""E00827 Atelier des heures retenues -- architecture et accessoires originaux, mécanismes statiques."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos,sqrt,exp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from maillage import PATE,FRUIT,BOIS,GRÈS,LAITON,FER,ÉTOFFE,ÉMAIL,ROC,VITRE,melange
KEY='e00827';ID=100827;SCENE='E00827';NOM='Atelier des heures retenues'
W,D=11.121066809,10.637241382;H,H2=3.977914305,3.108370223
ANCHOR=(2787.083069000,1495.013662109);NORMAL=(.429250425,.903185514)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
A,B,ZA,E=-3.27,3.30,-8.60,.84
VOILE='c9d4c9';BLEU='45696a';BLEU_D='294647';NOYER='594537';CUIR='93694d';PIN='9e7954';OR='b59760';CUIVRE='927249';FERNOIR='463f39';LIN='d7cdb5';IV='e2d9bf';ROUGE='954b43'
PLANCHES=('a89781','b29c88','a58d79','b9a489','ab987d');DALLES=('7e8d83','89958b','829489','95a99a','8f9b8e')
class Maison(Interieur):
    def verifier(self):
        assert self.plan['id']==ID
        self.plan['id']=1099
        try: super().verifier()
        finally:self.plan['id']=ID

def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,'vue',ton,ep);m.bloc((0,0,-.049),(w,h,.019),'ecd5a2',VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!='journu':return super().poser(d,origine,a,ep)
        d.serie('Croisee'+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)

def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/3.98;u=-span*((i+.5)/nb-.5)
    w=min(1.37*(sx if cote%2==0 else sz),span/nb*.426)
    typ='clos' if (n or cote) and (i+cote*5+n*3)%11==3 else 'journu'
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",BLEU_D if n==0 else BLEU)

def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H)):
        ht=H if n==0 else H2
        for c in range(4):
            span=W if c%2==0 else D;nb=(3,2,3,2)[c]
            # Rue0 front at ground occupied by doors + shop windows; upper central plaque blocks window.
            baies=[fenetre(n,c,i,span,nb) for i in range(nb) if not(c==0 and (n==0 or i==1))]
            if c==0 and n==0:baies.append(huis(0,1.241763349,2.667601326,ferme=True,modele='Heures',couleur=BLEU_D))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[c]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=VOILE if n==0 else IV,bois=BLEU_D if n==0 else NOYER,lambris=1.16 if n==0 else .83,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.49,.47));sol(d,0,X1,Z1,Z0,teintes=PLANCHES)
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):sol(d,x0,x1,z0,z1,y=H,teintes=PLANCHES)
    m=d.lot('BalustresHeuresRetenues','Charpente')
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.02,barre=NOYER,ornes=True)
        d.bloc(((A+B)/2,H+.49,z),(B-A,.96,.095),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.02,barre=NOYER,ornes=True)
    d.bloc((A,H+.49,ZA),(.10,.96,2*E),plan=False)
    escalier(d,A,B,ZA,1.52,H,n=21,ouvert=False,retour=None,couleur=BLEU)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.67,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.62,aisseliers=False)
    # Upper room division across front portion only, not across the stair opening. Wide archway.
    mur(d,0,-2.36,4.0,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=NOYER,lambris=.78,baies=[huis(-.09,1.58,2.24,modele='HeuresRepos')])

# --- Original decorative horology geometry ---
def anneau(m,x,y,z,ri,ro,ep,ton,mat=LAITON,n=72):
    """Hollow real circular ring, beveled face slopes and narrow backing."""
    dims=((ri,z-ep/2),(ri,z+ep*.24),(ri+ep*.18,z+ep/2),(ro-ep*.16,z+ep/2),(ro,z+ep*.22),(ro,z-ep/2))
    circles=[[(x+r*cos(tau*i/n),y+r*sin(tau*i/n),zz) for i in range(n)] for r,zz in dims]
    for jj,(a,b) in enumerate(zip(circles,circles[1:]+circles[:1])):
        for i in range(n):j=(i+1)%n;m.face([a[i],a[j],b[j],b[i]],melange(ton,.87+.08*(jj in (1,3))+.05*sin(i*.36)),mat)

def roue(m,x,y,z,r,nt=24,ep=.039,phase=0,teinte=OR):
    """Ring of deliberately stylized teeth with actual thickness, empty centre and five open spokes. Decorative, not operable."""
    N=nt*6;shape=(.82,.82,1.,1.,.82,.82);inner=r*.59
    outer=[];inside=[]
    for i in range(N):
        a=tau*i/N+phase;R=r*shape[i%6]
        outer.append((x+R*cos(a),y+R*sin(a)));inside.append((x+inner*cos(a),y+inner*sin(a)))
    def p(a,zz):return a[0],a[1],zz
    for i in range(N):
        j=(i+1)%N;f=z+ep/2;b=z-ep/2;ton=melange(teinte,.88+.09*sin(i*.35)+.035*cos(i*1.4))
        m.face([p(outer[i],f),p(outer[j],f),p(inside[j],f),p(inside[i],f)],ton,LAITON)
        m.face([p(inside[i],b),p(inside[j],b),p(outer[j],b),p(outer[i],b)],melange(ton,.77),LAITON)
        m.face([p(outer[i],f),p(outer[i],b),p(outer[j],b),p(outer[j],f)],melange(ton,.87),LAITON)
        m.face([p(inside[i],f),p(inside[j],f),p(inside[j],b),p(inside[i],b)],melange(ton,.68),LAITON)
    for k in range(5):
        a=phase+tau*k/5;v=(x+.12*r*cos(a),y+.12*r*sin(a),z);w=(x+.64*r*cos(a),y+.64*r*sin(a),z)
        m.poutre(v,w,.071*r,teinte,LAITON)
    m.fut((x,y,z-ep*.89),(x,y,z+ep*.89),r*.18,r*.16,CUIVRE,LAITON,32)
    m.fut((x,y,z-ep*1.2),(x,y,z+ep*1.6),r*.067,r*.055,FERNOIR,FER,24)

def cadran(m,x,y,z,r,v):
    # Thin enamel dial inset in a turned bronze bezel, patina follows ring segments.
    m.fut((x,y,z-.018),(x,y,z+.003),r*.88,r*.91,IV,ÉMAIL,72)
    anneau(m,x,y,z+.003,r*.902,r*1.013,.028,OR,LAITON,96)
    anneau(m,x,y,z+.018,r*.866,r*.889,.009,CUIVRE,LAITON,96)
    anneau(m,x,y,z+.014,r*.705,r*.716,.008,CUIVRE,LAITON,96)
    for i in range(60):
        a=tau*i/60;rr=r*(.765 if i%5==0 else .798);r2=r*.854;ww=(.013 if i%5==0 else .005)*r/.3
        m.poutre((x+rr*cos(a),y+rr*sin(a),z+.017),(x+r2*cos(a),y+r2*sin(a),z+.017),ww,FERNOIR,LAITON)
    # Cardinal Roman indicators physically applied at a fine readable scale, not a row of large blocks.
    def numeral(u,h,segments):
        for (a0,b0),(a1,b1) in segments:m.poutre((u+a0*r,h+b0*r,z+.022),(u+a1*r,h+b1*r,z+.022),.008*r/.3,FERNOIR,FER)
    numeral(x,y+r*.59,[((-.12,-.07),(-.035,.07)),((-.12,.07),(-.035,-.07)),((.015,-.07),(.015,.07)),((.08,-.07),(.08,.07))])
    numeral(x+r*.60,y,[((-.06,-.07),(-.06,.07)),((0,-.07),(0,.07)),((.06,-.07),(.06,.07))])
    numeral(x,y-r*.61,[((-.09,.06),(-.04,-.07)),((-.04,-.07),(.01,.06)),((.074,-.07),(.074,.07))])
    numeral(x-r*.60,y,[((-.08,-.07),(-.08,.07)),((-.012,-.07),(.075,.07)),((-.012,.07),(.075,-.07))])
    # Long taper, narrow raised bronze edge and dark steel field; static arbitrary indication.
    for aa,L,ww in ((.7+v*.45,r*.47,.029*r/.3),(2.28-v*.31,r*.72,.019*r/.3)):
        dx,dy=cos(aa),sin(aa);ux,uy=-dy,dx
        def p(mu,la,zz):return x+dx*mu+ux*la,y+dy*mu+uy*la,zz
        outline=[p(-.09*r,0,z+.033),p(0,ww*.52,z+.033),p(L*.67,ww*.26,z+.033),p(L,0,z+.033),p(L*.67,-ww*.26,z+.033),p(0,-ww*.52,z+.033)]
        m.face(outline,BLEU_D,FER);back=[(p[0],p[1],z+.025) for p in outline];m.face(back[::-1],FERNOIR,FER)
        for k in range(len(outline)):j=(k+1)%len(outline);m.face([outline[k],outline[j],back[j],back[k]],OR,LAITON)
    m.fut((x,y,z+.028),(x,y,z+.054),r*.055,r*.032,OR,LAITON,24)
    # A delicate subdial engraved with concentric brass rings, no extra function.
    anneau(m,x,y-r*.34,z+.012,r*.105,r*.115,.006,CUIVRE,LAITON,40)

def horloge(d,x,z,y,a,v):
    m=d.lot('HorlogesDomestiquesBoitiers','Mobilier');w=.97 if v==0 else .83;ht=2.28 if v==0 else 2.13
    with place(d,m,x,z,y,w,.66,ht,a):
        wood=NOYER if v==0 else BLEU_D;front=.28
        m.taille_douce((0,.10,0),(w,.20,.64),wood,BOIS,coupe=.065)
        m.taille_douce((0,.29,-.23),(w-.12,.17,.13),wood,BOIS,coupe=.03)
        m.bloc((0,1.12,-.27),(w-.13,1.74,.092),wood,BOIS)
        # Carved front pillars, bevel the plinth and the recessed side frames.
        for s in (-1,1):
            m.taille_douce((s*(w*.5-.073),1.14,0),(.117,1.86,.55),wood,BOIS,coupe=.027)
            m.fut((s*(w*.5-.08),.34,front),(s*(w*.5-.08),1.89,front),.043,.037,NOYER,BOIS,24)
            for yy in (.37,1.87):m.taille_douce((s*(w*.5-.08),yy,front),(.116,.095,.12),OR,LAITON,coupe=.018)
        m.taille_douce((0,1.91,0),(w,.13,.65),wood,BOIS,coupe=.041)
        # Crown profile differs by cabinet, both own relief and trim.
        if v==0:
            # Laminate a three dimensional arched crest with interior offset mouldings.
            n=40;rad=w*.46
            def pp(a,scale,zz):return (rad*scale*cos(a),1.955+rad*.56*scale*sin(a),zz)
            for i in range(n):
                a0=pi*i/n;a1=pi*(i+1)/n
                m.face([pp(a0,1,front),pp(a1,1,front),(rad*cos(a1),1.942,front),(rad*cos(a0),1.942,front)],wood,BOIS)
                m.face([pp(a0,1,-.16),pp(a1,1,-.16),pp(a1,1,front),pp(a0,1,front)],melange(wood,.88+.09*sin(i*.27)),BOIS)
                m.face([pp(a0,.84,front+.008),pp(a1,.84,front+.008),pp(a1,.91,front+.008),pp(a0,.91,front+.008)],melange(PIN,.80+.11*sin(i*.25)),BOIS)
            m.taille_douce((0,1.94,.214),(w-.035,.039,.12),NOYER,BOIS,coupe=.012)
        else:
            m.taille_douce((0,2.02,0),(w-.1,.12,.59),wood,BOIS,coupe=.052)
            m.taille_douce((0,2.079,.245),(w-.21,.025,.11),PIN,BOIS,coupe=.010)
        # Clockface upper separate from open lower movement bay.
        m.taille_douce((0,1.52,.08),(w-.22,.55,.28),NOYER,BOIS,coupe=.033)
        for s in (-1,1):m.taille_douce((s*(w*.35),1.52,.228),(.032,.48,.019),PIN,BOIS,coupe=.009)
        cadran(m,0,1.55,.251,w*.25,v)
        # Open restoration case: actual exposed back support, weights and suspended bob, no opaque fake glass.
        m.taille_douce((0,1.22,-.13),(w-.27,.24,.14),BLEU_D,BOIS,coupe=.019)
        for s in (-1,1):
            m.poutre((s*.12,1.28,-.025),(s*.12,.58,-.025),.018,OR,LAITON)
            m.fut((s*.12,.49,-.025),(s*.12,.79,-.025),.036,.040,CUIVRE,LAITON,32)
            for yy in (.495,.785):m.fut((s*.12,yy-.009,-.025),(s*.12,yy+.009,-.025),.045,.044,OR,LAITON,32)
        m.poutre((0,1.28,.117),(0,.50,.117),.020,OR,LAITON)
        m.fut((0,1.21,.096),(0,1.29,.096),.042,.035,OR,LAITON,24)
        m.fut((0,.57,.110),(0,.57,.15),.13,.14,OR,LAITON,48)
        anneau(m,0,.57,.152,.113,.139,.016,CUIVRE,LAITON,48)
        # Insets for missing glass door and brass hinge plates, visibly serviceable but static.
        for yy in (.46,1.36):m.taille_douce((w*.5-.127,yy,front),(.071,.088,.028),CUIVRE,LAITON,coupe=.009)

def horloge_table(m,v):
    # Portable clock silhouette: arched housing and low brass feet, not scaled-down grandfather clock.
    w=.62 if v==0 else .72;h=.55 if v==0 else .49
    for s in (-1,1):m.taille_douce((s*w*.34,.043,0),(.14,.086,.34),CUIVRE,LAITON,coupe=.02)
    m.taille_douce((0,.105,0),(w,.084,.36),NOYER,BOIS,coupe=.028)
    m.taille_douce((0,.154,0),(w-.07,.031,.31),PIN,BOIS,coupe=.012)
    # circular body with laminated wood frame, front/rear cap.
    m.fut((0,h*.61,-.13),(0,h*.61,.109),h*.43,h*.44,BLEU_D if v==0 else NOYER,BOIS,64)
    anneau(m,0,h*.61,.126,h*.415,h*.45,.023,NOYER,BOIS,72)
    cadran(m,0,h*.61,.147,h*.36,v+2)
    for s in (-1,1):m.poutre((s*w*.39,.15,0),(s*w*.22,h*.64,0),.036,PIN,BOIS)

def etabli(d,x,z,y,a):
    m=d.lot('EtabliDesMouvementsTenons','Mobilier')
    with place(d,m,x,z,y,2.42,1.11,1.14,a):
        for u in (-1.04,1.04):
            for t in (-.43,.43):
                m.taille_douce((u,.41,t),(.17,.82,.18),NOYER,BOIS,coupe=.034)
                for yy in (.19,.69):m.taille_douce((u,yy,t),(.20,.045,.21),PIN,BOIS,coupe=.012)
            m.poutre((u,.18,-.43),(u,.58,.43),.071,PIN,BOIS)
        for t in (-.45,.45):m.taille_douce((0,.73,t),(2.20,.22,.115),NOYER,BOIS,coupe=.029)
        for i in range(5):m.taille_douce((0,.91,(i-2)*.22),(2.42,.145,.213),melange(PIN,.83+.08*(i%3)),BOIS,k=0,coupe=.018)
        for z0 in (-.533,.533):m.taille_douce((0,.931,z0),(2.38,.083,.045),NOYER,BOIS,coupe=.014)
        for u in (-1.03,1.03):
            for t in (-.443,.443):m.boule((u,.985,t),(.017,.005,.017),melange(PIN,.52),BOIS,18,8)
        for u in (-.66,0,.66):
            m.taille_douce((u,.76,.514),(.56,.19,.075),BLEU_D,BOIS,coupe=.018)
            m.taille_douce((u,.76,.557),(.44,.13,.016),PIN,BOIS,coupe=.01)
            m.poutre((u-.078,.76,.581),(u+.078,.76,.581),.021,OR,LAITON)
        # Felt-lined mechanic's trays and cloth, trough walls actually modelled.
        m.taille_douce((.77,1.00,-.13),(.65,.044,.46),NOYER,BOIS,coupe=.023)
        m.taille_douce((.77,1.024,-.13),(.60,.016,.41),ROUGE,ÉTOFFE,coupe=.006)
        for u in (.49,1.05):m.taille_douce((u,1.043,-.13),(.043,.061,.46),PIN,BOIS,coupe=.012)
        for t in (-.34,.08):m.taille_douce((.77,1.043,t),(.60,.061,.039),PIN,BOIS,coupe=.01)
        # Gear on cloth facing up; varied winding keys and tools, miniature joints; stand fixed to work surface.
        with m.repere(.73,1.055,-.12):
            for i in range(3):
                u=(i-1)*.151
                m.fut((u,0,0),(u,.018,0),.055,.052,CUIVRE,LAITON,24)
                for j in range(10):
                    aa=tau*j/10;m.bloc((u+.056*cos(aa),.009,.056*sin(aa)),(.018,.017,.018),OR,LAITON)
                m.fut((u,.018,0),(u,.034,0),.015,.014,FERNOIR,FER,14)
        # Three genuinely different hand tools with restrained metal detail, on a small lined work area.
        # Screwdriver: turned wooden handle, ferrule and narrow slotted blade.
        m.fut((-.98,1.015,.15),(-.98,1.015,.26),.028,.025,NOYER,BOIS,28)
        for zz in (.17,.23):m.fut((-.98,1.015,zz),(-.98,1.015,zz+.010),.030,.029,PIN,BOIS,24)
        m.fut((-.98,1.015,.255),(-.98,1.015,.27),.027,.023,OR,LAITON,24)
        m.poutre((-.98,1.016,.27),(-.98,1.016,.43),.013,FERNOIR,FER)
        # Bow winding key with round opening and socket, oriented differently on board.
        m.courbe([(-.75+.067*cos(tau*i/34),1.024,.23+.045*sin(tau*i/34)) for i in range(35)],.012,OR,LAITON,12)
        m.poutre((-.75,1.024,.27),(-.72,1.024,.41),.018,OR,LAITON)
        m.fut((-.72,1.024,.40),(-.72,1.024,.43),.022,.023,OR,LAITON,18)
        # Small gripping tool with two slim handles, visible pivot and paired jaws.
        for s in (-1,1):
            m.poutre((-.47+s*.055,1.016,.17),(-.47+s*.018,1.016,.31),.019,NOYER,BOIS)
            m.poutre((-.47+s*.014,1.021,.30),(-.47+s*.029,1.021,.41),.013,FERNOIR,FER)
        m.fut((-.47,1.008,.30),(-.47,1.035,.30),.024,.019,OR,LAITON,18)
        # Open movement mounted on solid framework with a visible axle-bearing plate and separated gears.
        m.taille_douce((-.30,1.018,-.22),(.64,.064,.42),BLEU_D,BOIS,coupe=.025)
        for s in (-1,1):
            u=-.30+s*.265;m.taille_douce((u,1.27,-.30),(.055,.46,.075),NOYER,BOIS,coupe=.012)
            m.taille_douce((u,1.104,-.27),(.083,.043,.10),OR,LAITON,coupe=.009)
        m.poutre((-.565,1.49,-.30),(-.035,1.49,-.30),.047,CUIVRE,LAITON)
        for yy in (1.19,1.37):m.poutre((-.545,yy,-.294),(-.055,yy,-.294),.040,CUIVRE,LAITON)
        for u,yy in ((-.36,1.275),(-.095,1.22),(-.165,1.40)):
            m.fut((u,yy,-.326),(u,yy,-.230),.023,.020,OR,LAITON,24)
            m.fut((u,yy,-.31),(u,yy,-.175),.012,.011,FERNOIR,FER,22)
        roue(m,-.36,1.275,-.218,.17,26,.027,.02,OR)
        roue(m,-.095,1.22,-.218,.075,14,.020,.11,CUIVRE)
        roue(m,-.165,1.40,-.244,.079,16,.021,.27,OR)
        # Fine crosspiece and visible fastening pins, actual supports behind wheels, all stationary.
        for u in (-.542,-.058):
            for yy in (1.19,1.37,1.48):m.fut((u,yy,-.272),(u,yy,-.258),.018,.016,FERNOIR,FER,18)
        m.poutre((-.325,1.30,-.178),(-.295,1.47,-.178),.013,FERNOIR,FER)
    # Fixed focused light at worktable, without artificial ceiling fixture occupying player's lintel.
    d.lumiere((x-.10*sin(a),y+2.10,z+.40*cos(a)), 'f3ca84',2.55,1.27,.14)

def console(d,x,z,y,a,w=1.85,v=0):
    m=d.lot('ConsoleHorlogesMoulures','Mobilier')
    with place(d,m,x,z,y,w,.67,1.0,a):
        for u in (-w*.42,w*.42):
            for t in (-.24,.24):m.taille_douce((u,.40,t),(.15,.80,.15),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.55,0),(w-.13,.31,.52),BLEU_D if v==0 else NOYER,BOIS,coupe=.036)
        for u in (-w*.23,w*.23):
            m.taille_douce((u,.55,.278),(w*.40,.22,.08),BLEU,BOIS,coupe=.014)
            m.boule((u,.55,.327),(.028,.028,.019),OR,LAITON,20,10)
        for t in (-.23,0,.23):m.taille_douce((0,.944,t),(w,.112,.216),melange(PIN,.91+.11*(t==0)),BOIS,k=0,coupe=.016)
    if v==2 and y>0:
        with m.repere(x,y,z,a):
            # small closed wooden box for spare keys, book and a low pewter dish
            m.taille_douce((-.30,1.061,-.03),(.36,.122,.37),NOYER,BOIS,coupe=.022)
            m.taille_douce((-.30,1.136,-.03),(.37,.038,.38),PIN,BOIS,coupe=.015)
            m.taille_douce((-.30,1.091,.161),(.064,.056,.024),OR,LAITON,coupe=.01)
            m.taille_douce((.22,1.037,-.08),(.30,.069,.31),ROUGE,BOIS,coupe=.011)
            m.taille_douce((.22,1.081,-.08),(.29,.019,.29),LIN,ÉTOFFE,coupe=.006)
            m.fut((.26,1.004,.20),(.26,1.045,.20),.082,.096,FERNOIR,FER,30)
            m.courbe([(.26+.097*cos(tau*i/40),1.051,.20+.097*sin(tau*i/40))for i in range(41)],.008,OR,LAITON,10)
    if v!=2:
        for i in (-1,1):
            u=i*w*.24;xx=x+u*cos(a);zz=z+u*sin(a);variant=(i+1)//2
            d.serie('HorlogePortative'+str(variant),(xx,y+1.001,zz),a+(.06*i),horloge_table,variant)

# Small relief plaque motifs, not copied from the facade's external icon.
def cartouche(d,x,z,y,a,v):
    m=d.lot('CartouchesHorlogerPendules','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.025),(.82,.72,.045),NOYER,BOIS,coupe=.023)
        m.bloc((0,0,.002),(.73,.63,.012),BLEU_D,ÉTOFFE)
        if v==0:
            roue(m,-.11,.03,.021,.205,16,.017,0,CUIVRE)
            roue(m,.18,-.10,.022,.094,10,.015,.11,OR)
        elif v==1:
            # Decorative quarter engravings and winding-key silhouette, not the same gear composition.
            anneau(m,.01,.015,.023,.20,.225,.016,CUIVRE,LAITON,48)
            for i in range(8):
                a=tau*i/8;m.poutre((.01+.145*cos(a),.015+.145*sin(a),.034),(.01+.190*cos(a),.015+.190*sin(a),.034),.011,OR,LAITON)
            m.poutre((-.01,-.14,.033),(.13,.135,.033),.022,OR,LAITON)
            anneau(m,.13,.145,.036,.048,.066,.016,OR,LAITON,32)
        else:
            # Family motif: miniature stationary hands beside an asymmetrical brass leaf.
            cadran(m,-.12,.01,.029,.22,v)
            for i in range(5):
                yy=-.17+i*.077;m.face([(.115,yy,.035),(.224,yy+.035,.035),(.160,yy+.074,.035),(.130,yy+.028,.035)],OR,LAITON)
            m.poutre((.13,-.19,.037),(.18,.22,.037),.013,OR,LAITON)
        for u in (-.31,.31):m.boule((u,.28,.011),(.021,.021,.012),OR,LAITON,12,8)

def oreiller_horloger(m,x,z):
    # Stuffed rectangular silhouette with pressed center, edge seam and continuous fabric normals.
    n,st=48,20;w,l,h=.62,.43,.146;y=.850
    def p(t,a):
        c,s=cos(a),sin(a);r=sin(t);u=w*.5*(1 if c>=0 else -1)*abs(c)**.48*r**.66;v=l*.5*(1 if s>=0 else -1)*abs(s)**.56*r**.69
        py=y+h*.5*cos(t)*(1-.20*exp(-((u/.17)**2+(v/.12)**2)))+.009*sin(3*a+2*t)*r
        return x+u,py,z+v
    def vtx(t,a):
        q=p(t,a);eps=.0005;b=p(t,a+eps);c=p(t,a-eps);d=p(min(pi,t+eps),a);e=p(max(0,t-eps),a)
        u=tuple(b[i]-c[i] for i in range(3));w=tuple(d[i]-e[i] for i in range(3));N=(u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]);l2=sqrt(sum(v*v for v in N))
        return q,tuple(v/l2 for v in N) if l2>1e-10 else (0,1 if t<pi/2 else -1,0),(a/tau*1.3,t/pi*.6)
    def face(ps,ton):m.face([p[0] for p in ps],ton,ÉTOFFE,normales=[p[1] for p in ps],uv=[p[2] for p in ps])
    rows=[[vtx(pi*j/st,tau*i/n) for i in range(n)] for j in range(1,st)]
    for i in range(n):j=(i+1)%n;face([vtx(0,tau*(i+.5)/n),rows[0][j],rows[0][i]],LIN)
    for k,(a,b) in enumerate(zip(rows,rows[1:])):
        ton=melange(LIN,.87 if k==st//2-2 else .96+.04*cos(k*.55))
        for i in range(n):j=(i+1)%n;face([a[i],a[j],b[j],b[i]],ton)
    for i in range(n):j=(i+1)%n;face([vtx(pi,tau*(i+.5)/n),rows[-1][i],rows[-1][j]],melange(LIN,.86))
def lit_horloger(d,x,z,y,a):
    m=d.lot('LitHorlogerTournes','Mobilier');w,l=1.86,2.14
    with place(d,m,x,z,y,w,l,1.10,a):
        for u in (-w*.43,w*.43):
            for t in (-l*.44,l*.44):
                profil(m,u,0,t,[(0,.095),(.12,.08),(.20,.105),(.30,.067),(.42,.075),(.47,.098),(.74 if t>0 else 1.09,.075)],NOYER,BOIS,n=20)
                m.boule((u,.77 if t>0 else 1.12,t),(.077,.071,.077),PIN,BOIS,24,12)
        for t in (-l*.43,l*.43):m.taille_douce((0,.54,t),(w-.09,.21,.14),BLEU_D,BOIS,coupe=.033)
        for u in (-w*.43,w*.43):m.taille_douce((u,.54,0),(.14,.20,l-.11),NOYER,BOIS,coupe=.028)
        m.taille_douce((0,.69,0),(w-.12,.17,l-.11),LIN,ÉTOFFE,coupe=.052)
        m.taille_douce((0,.82,-l*.43),(w-.20,.34,.12),NOYER,BOIS,coupe=.033)
        for u in (-w*.26,0,w*.26):
            m.taille_douce((u,.86,-l*.43+.073),(.34,.20,.035),BLEU,BOIS,coupe=.018)
            m.face([(u-.04,.82,-l*.43+.094),(u,.93,-l*.43+.094),(u+.04,.82,-l*.43+.094),(u,.86,-l*.43+.094)],OR,BOIS)
        # Carefully shaped blanket grid with a contrasting band near the folded edge. Do not copy bedroom asset layout.
        N,M=30,36;z0=-.22;z1=(l-.11)*.5+.010;rx=(w-.12)*.5+.010
        def p(i,j):
            u=-rx+2*rx*i/N;z=z0+(z1-z0)*j/M
            # Blanket rounded toward the foot, avoiding both protruding turned posts.
            taper=max(0.,min(1.,(z-.70)/.16));u*=1-.26*taper*taper*(3-2*taper)
            env=sin(pi*i/N)**.53*sin(pi*j/M)**.55
            yy=.817+env*(.024*sin(z*11+u*5)+.010*sin(u*15-z*7))-.005*cos(u*6)*(j/M)**2
            return u,yy,z
        rows=[[p(i,j) for i in range(N+1)] for j in range(M+1)]
        for j in range(M):
            for i in range(N):
                ps=[rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]]
                m.face(ps,melange(OR if j in (2,3,22,23) else BLEU,.88+.09*cos(i*.7+j*.3)),ÉTOFFE,uv=[(a[0]/1.3,a[2]/1.3) for a in ps])
        border=rows[0]+[r[-1] for r in rows[1:]]+rows[-1][-2::-1]+[r[0] for r in rows[-2:0:-1]]
        for i,a0 in enumerate(border):
            b=border[(i+1)%len(border)];dist=sqrt((b[0]-a0[0])**2+(b[2]-a0[2])**2)
            def bas(q,k):
                # Folded hem where the tapered cloth is still over the mattress;
                # real drop only beyond a free side or foot.
                loose=(abs(q[0])>(w-.12)*.5 or q[2]>(l-.11)*.5) and abs(q[2]-z0)>.025
                return .710+.017*sin(k*.36) if loose else .777
            ya,yb=bas(a0,i),bas(b,i+1)
            m.face([a0,b,(b[0],yb,b[2]),(a0[0],ya,a0[2])],BLEU_D,ÉTOFFE,uv=[(0,(a0[1]-ya)/1.3),(dist/1.3,(b[1]-yb)/1.3),(dist/1.3,0),(0,0)])
        # Rectangular stuffed pillows with a seam and a rounded edge, not disks.
        for u in (-w*.225,w*.225):
            oreiller_horloger(m,u,-l*.27)

def commode_linge(d,x,z,y,a,w=1.58):
    m=d.lot('CommodeHeuresLinge','Mobilier')
    with place(d,m,x,z,y,w,.64,1.02,a):
        for u in (-w*.40,w*.40):
            for t in (-.22,.22):m.taille_douce((u,.08,t),(.15,.16,.15),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.51,0),(w-.09,.68,.58),PIN,BOIS,coupe=.038)
        for i in range(3):
            yy=.30+.22*i;m.taille_douce((0,yy,.30),(w-.19,.18,.071),BLEU_D,BOIS,coupe=.012)
            for u in (-w*.24,w*.24):m.poutre((u-.065,yy,.345),(u+.065,yy,.345),.018,OR,LAITON)
        m.taille_douce((0,.918,0),(w,.14,.64),NOYER,BOIS,coupe=.035)
        # Living folded linen with layered thickness and sewn hems.
        for i in range(3):
            u=-.30+.013*i;yy=1.018+.046*i
            m.taille_douce((u,yy,0),(.43-.025*i,.046,.33-.016*i),[LIN,"b3bfa8","a9a0a5"][i],ÉTOFFE,coupe=.018)
            m.courbe([(u-.17,yy+.018,.158-i*.008),(u-.07,yy+.022,.159-i*.008),(u+.06,yy+.021,.159-i*.008),(u+.16,yy+.018,.158-i*.008)],.005,melange(LIN,.72),ÉTOFFE,8)
        if x>0:
            # Bowl woven basket in the laundry: distinct from a bedroom pitcher.
            for k in range(20):
                a2=tau*k/20;m.courbe([(.24+.09*cos(a2),1.003,.075*sin(a2)),(.24+.145*cos(a2),1.09,.12*sin(a2)),(.24+.18*cos(a2),1.185,.15*sin(a2))],.012,PIN,BOIS,8)
            for k in range(8):
                r=.09+.09*k/7;yy=1.01+.175*k/7
                m.courbe([(.24+(r+.004*sin(i*pi/2))*cos(tau*i/40),yy+.003*sin(i*pi/2+k),r*.84*sin(tau*i/40))for i in range(41)],.012,melange(CUIR,.89+.04*(k%3)),BOIS,8)
            m.taille_douce((.23,1.034,0),(.18,.06,.15),LIN,ÉTOFFE,coupe=.024)
        else:
            m.fut((.27,.99,0),(.27,1.16,0),.097,.12,CUIR,ÉMAIL,40)
            m.courbe([(.37,1.13,0),(.41,1.08,0),(.39,1.02,0),(.35,1.02,0)],.017,OR,ÉMAIL,16)
            m.taille_douce((.02,1.015,.15),(.18,.025,.13),ROUGE,BOIS,coupe=.009)

def table_repas(d,x,z,y,a):
    m=d.lot('TableHorlogerMaison','Mobilier')
    with place(d,m,x,z,y,1.65,1.02,.92,a):
        for u in (-.66,.66):
            for t in (-.40,.40):
                profil(m,u,0,t,[(0,.08),(.07,.071),(.19,.084),(.32,.048),(.61,.053),(.68,.079),(.72,.087)],NOYER,BOIS,n=20)
        for t in (-.40,.40):m.taille_douce((0,.69,t),(1.49,.12,.10),NOYER,BOIS,coupe=.015)
        for t in (-.37,-.125,.125,.37):m.taille_douce((0,.782,t),(1.65,.105,.238),PIN,BOIS,k=0,coupe=.014)
        m.taille_douce((0,.846,.02),(.31,.018,.82),BLEU,ÉTOFFE,coupe=.006)
        for zz in (-.36,.40):
            for i in range(-2,3):m.poutre((i*.052,.856,zz),(i*.052+.006,.856,zz+.028),.005,LIN,ÉTOFFE)
        # Two uneven plates with hollow rim and pitcher, faint signs of meal.
        for u in (-.43,.44):
            m.fut((u,.836,0),(u,.850,0),.135,.145,IV,ÉMAIL,40)
            m.courbe([(u+.147*cos(tau*i/48),.861,.147*sin(tau*i/48)) for i in range(49)],.013,BLEU,ÉMAIL,10)
            m.poutre((u+.19,.85,-.13),(u+.192,.85,.12),.017,NOYER,BOIS)
            m.fut((u+.08,.837,.28),(u+.08,.968,.28),.046,.052,CUIR,ÉMAIL,26)
            m.courbe([(u+.126,.95,.28),(u+.156,.937,.28),(u+.146,.885,.28),(u+.123,.878,.28)],.012,CUIR,ÉMAIL,12)
        profil(m,0,.856,-.20,[(0,.064),(.025,.100),(.15,.115),(.23,.081),(.26,.088)],CUIR,ÉMAIL,n=32)
        m.courbe([(.084,1.091,-.20),(.146,1.072,-.20),(.147,.977,-.20),(.101,.959,-.20)],.018,CUIR,ÉMAIL,16)
        # Different plates: bread on one, fruit on another; two folded cloths.
        m.boule((-.43,.91,0),(.091,.059,.074),"a97643",PATE,36,16,nuance=.025)
        for k in range(3):
            u=.44+.045*cos(k*2.15);t=.047*sin(k*2.15)
            m.boule((u,.885,t),(.037,.034,.035),("bc8e3f","ac6740","a6a55d")[k],FRUIT,22,10)
        m.taille_douce((-.46,.851,-.28),(.22,.024,.18),LIN,ÉTOFFE,coupe=.012)
        for i in range(3):m.poutre((-.545+i*.055,.866,-.34),(-.545+i*.055,.866,-.23),.004,melange(LIN,.74),ÉTOFFE)

def banc(d,x,z,y,a,w=1.6):
    m=d.lot('BancHeuresFuseaux','Mobilier')
    with place(d,m,x,z,y,w,.52,.65,a):
        for u in (-w*.39,w*.39):m.taille_douce((u,.22,0),(.17,.44,.46),NOYER,BOIS,coupe=.032)
        m.taille_douce((0,.49,0),(w,.13,.52),PIN,BOIS,coupe=.031)
        m.taille_douce((0,.595,0),(w-.12,.08,.42),BLEU,ÉTOFFE,coupe=.032)
        for i in (-2,-1,0,1,2):m.poutre((i*w*.15,.633,-.16),(i*w*.15,.633,.16),.006,OR,ÉTOFFE)

def tapis(d,x,z,y,w,l):
    m=d.lot('TapisHeuresTissage','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),BLEU,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.06,.013,l-.04),OR,ÉTOFFE)
        for t in (-l*.36,0,l*.36):
            for u in (-w*.22,w*.22):
                m.face([(u-.14,.039,t),(u,.039,t-.14),(u+.14,.039,t),(u,.039,t+.14)],OR,ÉTOFFE)
                m.face([(u-.073,.04,t),(u,.04,t-.073),(u+.073,.04,t),(u,.04,t+.073)],ROUGE,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,'Atelier des heures retenues, E00827',ANCHOR,NORMAL,ambiance='boutique',recul=2.21)
    d.plan.update(court=NOM,superpose=True,largeur_entree=.60,largeur_sortie=.60,portee=3.0,accueil=2.06,orientation_accueil=1.08,
                  axe=[[0,0],[0,-2.06],[0,-5.7]],eclairage={'fond':'d0ddd1','ambiant':'d5dcce','energie':.36,'brume':'c1d3c9','densite':.0019,'lueur':.34})
    architecture(d)
    # Focal western movement bench seen at arrival; eastern display cases and smaller examples.
    etabli(d,-3.85,-4.10,0,-pi/2);console(d,-3.80,-1.03,0,pi,1.75,2)
    horloge(d,4.70,-1.80,0,pi/2,0);horloge(d,4.70,-3.25,0,pi/2,1);console(d,4.69,-5.20,0,pi/2,2.05,0)
    console(d,-4.70,-6.30,0,-pi/2,1.45,1)
    cartouche(d,-3.2,-.30,2.25,pi,0);cartouche(d,3.2,-.30,2.25,pi,1)
    # Stair flanks present simple occupational evidence instead of bare expanse; fixed within flank surface.
    m=d.lot('PanneauxTemoinsVollee','Ornement')
    for i in range(4):
        x=A+.95+i*1.25;yy=.18+H*(x-A)/(B-A)*.29
        with m.repere(x,yy,ZA+.833):
            m.taille_douce((0,0,.012),(.64,.30,.034),BLEU_D,BOIS,coupe=.018)
            for k in (-1,1):m.boule((k*.21,0,.036),(.026,.026,.008),CUIVRE,LAITON,14,7)
    tapis(d,0,-2.14,0,2.05,2.62);tapis(d,.35,-5.3,0,1.56,1.52)
    # Upper floor family; private bed behind partition, table and linen on opposite side.
    lit_horloger(d,-3.86,-2.12,H,-pi/2);commode_linge(d,-3.80,-4.40,H,-pi/2,1.55)
    table_repas(d,3.45,-2.15,H,0);banc(d,3.45,-.98,H,pi,1.65);banc(d,3.45,-3.33,H,0,1.65)
    commode_linge(d,4.60,-5.14,H,pi/2,1.49);console(d,-4.52,-6.12,H,-pi/2,1.32,2)
    cartouche(d,0,-.30,H+1.93,pi,0);cartouche(d,-5.22,-4.58,H+1.91,-pi/2,2);cartouche(d,5.22,-4.08,H+1.91,pi/2,1);tapis(d,0,-5.8,H,2.27,1.55)
    for x,z,p,t,r,e in [(0,-2.45,H,'e8eedb',3.65,1.13),(-3.2,-3.60,H,'f5dfa4',3.8,1.37),(3.3,-3.50,H,'eddfbe',3.90,1.37),(-3.6,-6.4,H,'dde7df',3.60,1.04),(3.2,-6.4,H,'e9e3cb',3.6,1.09),(-3.3,-2.3,H+H2,'ece2bb',3.5,1.18),(3.3,-2.4,H+H2,'f5dfb1',3.5,1.27),(-2.8,-5.9,H+H2,'e6e5d6',3.50,1.12),(2.8,-5.9,H+H2,'e4ebdc',3.6,1.12)]:
        suspension(d,x,z,p-.80,p-.25,taille=.34,rayon=r,niveau=e,teinte=t,mouvement=.28)
    # Path: front axis; move between fixed furniture bays; return via both ends of stair.
    stations=[('Arrivée',0,-2.06,0),('Établi',-2.60,-4.10,0),('Pendules',3.35,-2.3,0),('Petites heures',3.35,-5.20,0),('Réserve',-3.35,-6.30,0),('Pied volée',-4.40,ZA,0),('Palier',3.97,ZA,H),('Galerie haute',3.97,-6.34,H),('Repas',2.24,-2.15,H),('Chambre',-2.20,-2.12,H),('Commode',-2.70,-4.40,H),('Table linge',3.41,-5.14,H)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[('entree',(0,1.67,-2.06),(-3.85,1.27,-4.10),73),('etabli',(-2.60,1.67,-4.10),(-3.85,1.24,-4.10),73),('pendules',(3.35,1.67,-2.3),(4.7,1.36,-2.65),70),('portatives',(3.35,1.67,-5.20),(4.69,1.28,-5.20),74),('reserve',(-3.35,1.67,-6.18),(-4.70,1.3,-6.30),73),('montee',(-4.40,1.67,ZA),(0,2.12,ZA),72),('galerie',(3.97,H+1.67,-6.34),(0,H+1.15,-3.0),73),('chambre',(-2.20,H+1.67,-2.12),(-3.86,H+.95,-2.12),73),('repas',(2.24,H+1.67,-2.15),(3.45,H+1.0,-2.15),74),('commode',(-2.70,H+1.67,-4.40),(-3.80,H+.83,-4.40),72),('linge',(3.41,H+1.67,-5.14),(4.60,H+.90,-5.14),71),('sortie',(0,1.67,-4.4),(0,1.35,-.10),70),
          ('detail-mouvement',(-2.6,1.67,-4.1),(-4.04,1.2,-3.8),46),('detail-etabli-tenons',(-2.6,1.67,-4.1),(-3.33,0.75,-4.1),46),('detail-roues-clefs',(-2.6,1.67,-4.1),(-3.98,1.055,-4.86),46),('detail-cadran',(3.35,1.67,-2.3),(4.44,1.69,-1.8),45),('detail-balancier',(3.48,1.67,-3.25),(4.55,0.66,-3.25),44),('detail-portative',(3.35,1.67,-5.2),(4.52,1.29,-5.69),46),('detail-lit',(-2.2,H+1.67,-2.12),(-3.85,H+.86,-2.1),50),('detail-repas',(2.24,H+1.67,-2.15),(3.43,H+.88,-2.15),47)]
    for n,e,t,f in vues:d.vue(n,e,t,f)
    d.vue('detail-cadran-face-premier',(3.35,1.67,-1.80),(4.44,1.55,-1.80),46)
    d.vue('detail-cadran-face-second',(3.35,1.67,-3.25),(4.44,1.55,-3.25),46)
    d.plan['parcours']=[[0,-2.06],[-2.60,-4.10],[0,-4.10],[3.35,-2.3],[3.35,-5.20],[0,-5.20],[-3.35,-6.30],[-3.35,-7.45],[-4.40,-7.45],[-4.40,ZA],[A,ZA,0],[B,ZA,H],[3.97,ZA,H],[3.97,-6.34,H],[2.24,-6.34,H],[2.24,-2.15,H],[2.24,-4.85,H],[-2.70,-4.85,H],[-2.70,-4.40,H],[-2.20,-2.12,H],[-2.2,-4.85,H],[2.24,-4.85,H],[3.41,-5.14,H],[2.24,-6.34,H],[3.97,-6.34,H],[3.97,ZA,H],[B,ZA,H],[A,ZA,0],[-4.40,ZA],[-4.40,-7.45],[0,-7.00],[0,-2.06]]
    return d

def lancer():
    if '--' not in sys.argv:raise SystemExit('Indiquer RACINE_SORTIE après --')
    sortie=Path(sys.argv[sys.argv.index('--')+1]);atelier.RECETTES[KEY]=(SCENE,'interieur_e00827');SCENES[SCENE]='interieurs_001'
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/'jeu/monde/interieurs_001_additions';dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+'.json')).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n',encoding='utf8',newline='\n')
if __name__=='__main__':lancer()
