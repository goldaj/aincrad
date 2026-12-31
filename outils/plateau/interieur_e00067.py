"""E00067 - Logis des trois apprentis, invention non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase,parchemin
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00067";ID=100067;SCENE="E00067";NOM="Logis des trois apprentis"
W,D=12.711111393,8.933517349;H,H2=3.826010153,3.184075884
ANCHOR=(2443.818555298,1236.083240662);NORMAL=(-.568992494,.822342716)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e5d7b6";MAUVE="6f825a";PRUNE="775c42";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b57b5f";FERNOIR="44413f";PIERRE="c4b197"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("b49b87","baa58e","c5ae98","bd9d85","ac917d")
def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f4d18c",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)
class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:super().verifier()
        finally:self.plan["id"]=ID

def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/3.737
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+20+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and (cote in (0,1,3) or n>0):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          MAUVE if n==0 else TERRE)
def tremie(d,y,x0,x1,z0,z1,ton):
    sol(d,X0,X1,z1,Z0,y=y,teintes=ton)
    sol(d,X0,x0,z0,z1,y=y,teintes=ton)
    sol(d,x1,X1,z0,z1,y=y,teintes=ton)
    sol(d,X0,X1,Z1,z0,y=y,teintes=ton)
    m=d.lot("BalustresApprentis","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)



MIEL="d1ae76";SAUGE="6f825a";SAFRAN="c99b4e";BLEU="527482";CUIR="a47a57";LIN="e4d3ae";BRUN="77583f";BEIGE="d9c5a5";A=-3.85;B=3.85;ZA=-7.19;ZB=-4.57;E=.89;U=H+H2
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,1.726388927,2.807310634,ferme=True,modele="Apprentis",couleur=SAUGE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=SAUGE if n==0 else BLEU,lambris=.84 if n==0 else .70,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.49,.51))
    sol(d,0,X1,Z1,Z0,teintes=PLANCHES)
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.52,H,n=20,ouvert=False,retour=None,couleur=SAUGE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.52,U,bas=H,n=17,ouvert=False,retour=None,couleur=BLEU)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.31,fermer=False,ton=BRUN,portee=1.77,aisseliers=False)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.30,fermer=False,ton=BRUN,portee=1.75,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=BRUN,portee=1.67,aisseliers=False)
    for xw in (-2.02,2.02):
        mur(d,xw,-1.75,3.10,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=SAUGE if xw<0 else BLEU,lambris=.66,
            baies=[huis(.13,1.55,2.27,modele=f"AlcoveApprenti{int(xw>0)}")])
    # Petite troisième chambre au fond, entre l'extrémité gauche et la partie arrière du plancher.
    mur(d,-3.58,-7.12,2.64,H2-.20,y=U,a=pi/2,cloison=True,ep=.18,bois=SAUGE,lambris=.67,
        baies=[huis(.10,1.45,2.27,modele="NuitApprenti")])
    m=d.lot("PanneauxTroisSignesFlanc","Charpente")
    for x,z,y,hh in [(A+1.4,ZA+.865,0,H),(A+3.1,ZA+.865,0,H),(A+4.8,ZA+.865,0,H),(A+6.6,ZA+.865,0,H),(B-2.0,ZB+.865,H,H2),(B-4.0,ZB+.865,H,H2),(B-6.1,ZB+.865,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.22+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),SAUGE,BOIS,coupe=.019)
        for k in (-1,0,1):m.bloc((x+k*.15,yy+.023*sin(k*1.1),z+.025),(.074,.21,.019),(BLEU,SAFRAN,CUIR)[k+1],BOIS)
def signe(m,x,y,z,r,ton,v):
    # Trois signes fictifs, un motif vert, un losange safran, une vague bleue.
    if v==0:
        for k in (-1,1):
            m.face([(x,y-r,z),(x+k*r,y,z),(x,y+r,z)],ton,ÉTOFFE)
    elif v==1:
        m.face([(x-r,y,z),(x,y+r,z),(x+r,y,z),(x,y-r,z)],ton,ÉTOFFE)
        for s in (-1,1):m.bloc((x+s*r*.47,y,z+.004),(.033,r*.82,.009),LIN,ÉTOFFE)
    else:
        m.courbe([(x-r+i*r/5,y+r*.24*sin(i*.88),z)for i in range(11)],.014,ton,BOIS,5)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("PanneauxSignesCompagnons","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.038),(w,h,.075),BRUN,BOIS,coupe=.025,k=2)
        m.bloc((0,0,.01),(w-.10,h-.10,.021),(SAUGE,SAFRAN,BLEU)[v],BOIS)
        for i in range(3):signe(m,(i-1)*w*.22,0,.027,min(w*.092,h*.22),LIN,(i+v)%3)
def sac(m,w,h,d,v):
    ton=(SAUGE,SAFRAN,BLEU)[v]
    m.taille_douce((0,h*.38,-.025),(w,h*.74,d),ton,ÉTOFFE,coupe=min(w,d)*.15,k=2)
    m.boule((0,h*.67,-d*.10),(w*.44,h*.18,d*.43),CUIR,ÉTOFFE,16,8)
    for u in (-w*.27,w*.27):
        m.courbe([(u,h*.74,d*.44),(u,h*.5,d*.52),(u,h*.24,d*.48)],.025,CUIR,BOIS,7)
        m.bloc((u,h*.44,d*.50),(.084,.054,.024),MIEL,BOIS)
    m.bloc((0,h*.27,d*.48),(w*.51,h*.22,.035),BRUN,ÉTOFFE)
    signe(m,0,h*.29,d*.508,w*.11,LIN,v)
def casier(d,x,z,y,a,w):
    m=d.lot("CasierTroisCompagnonsVestiaire","Mobilier")
    with place(d,m,x,z,y,w,.73,1.96,a):
        m.bloc((0,1.00,-.30),(w-.12,1.82,.095),BRUN,BOIS)
        for j in range(4):
            u=(j-1.5)*w/3
            m.taille_douce((u,.96,0),(.11,1.92,.70),PIN,BOIS,coupe=.019)
        for yy in (.13,.67,1.89):m.taille_douce((0,yy,0),(w,.11,.73),PIN,BOIS,coupe=.019)
        for j in range(3):
            u=(j-1)*w/3
            with m.repere(u,.728,0):sac(m,w*.25,.82,.50,j)
            for k in (-1,1):
                m.taille_douce((u+k*.105,.25,.10),(.19,.20,.35),CUIR,BOIS,coupe=.035,k=2)
                m.bloc((u+k*.105,.27,.25),(.19,.045,.02),MIEL,BOIS)
            m.bloc((u,1.79,.335),(.30,.12,.028),(SAUGE,SAFRAN,BLEU)[j],BOIS)
            signe(m,u,1.79,.355,.042,LIN,j)
def table_commune(d,x,z,y,a):
    m=d.lot("TableCommunePlanchesRecup","Mobilier")
    with place(d,m,x,z,y,2.26,1.12,.88,a):
        for u in (-.94,.94):
            for v in (-.40,.40):
                m.taille_douce((u,.39,v),(.15,.77,.15),BRUN,BOIS,coupe=.028)
        m.bloc((0,.63,0),(1.96,.14,.95),SAUGE,BOIS)
        for j in range(6):
            v=(j-2.5)*.177
            m.taille_douce((0,.817,v),(2.26,.125,.176),melange(PIN,.89+.07*(j%3)),BOIS,coupe=.018)
        for i,u in enumerate((-.71,0,.71)):
            profil(m,u,.888,.11,[(0,.11),(.025,.15),(.057,.17)],(SAUGE,SAFRAN,BLEU)[i],ÉMAIL,16)
            m.boule((u,.947,.10),(.11,.047,.09),"ba8648",GRÈS,14,7)
        vase(m,-.34,.888,-.17,.25,CUIR,anse=True)
        cierge(m,.35,.888,-.20,.20,allume=True)
def banc(d,x,z,y,a,w,ton):
    m=d.lot("BancRecupTraverse","Mobilier")
    with place(d,m,x,z,y,w,.67,.91,a):
        for u in (-w*.5+.15,w*.5-.15):
            m.taille_douce((u,.22,0),(.17,.43,.63),BRUN,BOIS,coupe=.024)
            m.poutre((u,.42,-.25),(u,.87,-.29),.067,BRUN,BOIS)
        m.taille_douce((0,.46,0),(w,.12,.67),PIN,BOIS,coupe=.025)
        m.taille_douce((0,.75,-.27),(w-.08,.27,.08),ton,BOIS,coupe=.024)
        for j in range(3):
            u=(j-1)*w*.27
            m.boule((u,.58,.04),(w*.124,.069,.25),(SAUGE,SAFRAN,BLEU)[j],ÉTOFFE,16,8)
def tabouret(d,x,z,y,v):
    m=d.lot("TabouretsApprentis","Mobilier")
    with place(d,m,x,z,y,.56,.56,.50,0):
        for i in range(3):
            a=i*tau/3;m.poutre((.23*cos(a),.04,.23*sin(a)),(.15*cos(a),.42,.15*sin(a)),.067,BRUN,BOIS)
        profil(m,0,.42,0,[(0,.25),(.04,.28),(.09,.25)],(SAUGE,SAFRAN,BLEU)[v],BOIS,16)
def coffre(d,x,z,y,a,w,v,usage):
    m=d.lot("CoffresPersoSignes","Mobilier")
    ton=(SAUGE,SAFRAN,BLEU)[v]
    with place(d,m,x,z,y,w,.65,.79,a):
        m.taille_douce((0,.34,0),(w-.04,.66,.62),ton,BOIS,coupe=.039,k=2)
        m.taille_douce((0,.707,0),(w,.15,.65),PIN,BOIS,coupe=.032)
        for u in (-w*.28,w*.28):
            m.bloc((u,.35,.322),(.105,.61,.039),BRUN,BOIS)
        signe(m,0,.44,.356,.14,LIN,v)
        m.boule((0,.56,.353),(.042,.027,.02),MIEL,BOIS,10,5)
        if usage==0:
            with m.repere(0,.784,0):linge(m,.48,.42,2)
        elif usage==1:parchemin(m,0,.784,0,.45,.32,ouvert=False,teinte=CUIR)
        else:
            cierge(m,0,.784,-.04,.20,allume=True)
def ecritoire(d,x,z,y,a,w,v):
    m=d.lot("EcritoireCahiersApprentis","Mobilier")
    with place(d,m,x,z,y,w,.65,.93,a):
        for u in (-w*.5+.12,w*.5-.12):
            m.taille_douce((u,.42,0),(.16,.82,.58),BRUN,BOIS,coupe=.026)
        m.taille_douce((0,.86,0),(w,.14,.65),PIN,BOIS,coupe=.022)
        m.bloc((0,.27,0),(w-.19,.11,.53),SAUGE,BOIS)
        parchemin(m,-w*.16,.937,.02,.66,.43,ouvert=True,teinte=(SAUGE,SAFRAN,BLEU)[v])
        cierge(m,w*.31,.937,.05,.22,allume=True)
        for j in range(4):
            u=-w*.26+j*.13;hh=.21+.03*((j+v)%3)
            m.taille_douce((u,.326+hh*.5,0),(.10,hh,.34),(SAUGE,SAFRAN,BLEU)[(j+v)%3],BOIS,coupe=.012)
def lit_simple(d,x,z,y,a,v):
    m=d.lot(("LitTeteAssemblee","LitPetitBaldaquinOuvert","LitBanquetteVoyage")[v],"Mobilier")
    w,L=1.32,2.04;ton=(SAUGE,SAFRAN,BLEU)[v]
    with place(d,m,x,z,y,w+.12,L+.14,1.35 if v!=1 else 1.88,a):
        for u in (-w*.48,w*.48):
            for k in (-1,1):
                ht=(1.87 if v==1 else 1.22) if k<0 else .65
                m.taille_douce((u,ht*.5,k*L*.47),(.14,ht,.15),BRUN,BOIS,coupe=.028)
                m.boule((u,ht+.025,k*L*.47),(.077,.086,.080),PIN,BOIS,12,7)
            m.bloc((u,.30,0),(.15,.27,L),BRUN,BOIS)
        m.bloc((0,.44,0),(w-.12,.23,L-.18),LIN,ÉTOFFE)
        for i in range(5):
            u=((i+.5)/5-.5)*w*.86
            m.boule((u,.59,L*.19),(w*.096,.085,L*.25),melange(ton,.90+.12*(i%3)),ÉTOFFE,16,8)
        m.boule((0,.61,-L*.27),(w*.34,.12,.225),IVOIRE,ÉTOFFE,18,8)
        m.taille_douce((0,.91,-L*.47),(w-.08,.51,.12),ton,BOIS,coupe=.028)
        if v==0:
            for i in range(4):m.bloc(((i-1.5)*w*.18,.91,-L*.47+.068),(.055,.31,.015),LIN,BOIS)
        elif v==1:
            m.bloc((0,1.80,-L*.47),(w+.05,.12,.16),PIN,BOIS)
            for i in range(4):m.boule(((i-1.5)*w*.20,1.64,-L*.47+.04),(w*.10,.13,.06),SAFRAN,ÉTOFFE,14,7)
        else:
            m.bloc((0,.18,L*.20),(w-.14,.22,.71),BLEU,BOIS)
            m.bloc((0,.20,L*.56),(w-.27,.07,.07),PIN,BOIS)
            signe(m,0,.91,-L*.47+.065,.15,LIN,2)
        m.bloc((0,.57,L*.48),(w-.10,.23,.12),BRUN,BOIS)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisCompagnonsTroisBandes","Textiles")
    ton=(SAUGE,SAFRAN,BLEU)[v]
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for s in (-1,1):m.bloc((s*(w*.5-.07),.031,0),(.075,.013,l-.04),LIN,ÉTOFFE)
        for j in range(5):
            z0=((j+.5)/5-.5)*l*.76
            for i in range(3):
                u=(i-1)*w*.23;r=min(w*.08,l*.07)
                m.face([(u-r,.038,z0),(u,.038,z0-r),(u+r,.038,z0),(u,.038,z0+r)],(SAUGE,SAFRAN,BLEU)[(i+j+v)%3],ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des trois apprentis, E00067",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Trois apprentis",superpose=True,largeur_entree=1.04,largeur_sortie=1.00,portee=2.90,accueil=2.08,
      axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"dfd6bf","ambiant":"e7e5d6","energie":.45,"brume":"d6d4bd","densite":.0024,"lueur":.32})
    architecture(d)
    table_commune(d,-3.93,-2.41,0,0)
    banc(d,-3.93,-.83,0,pi,2.25,SAUGE)
    tabouret(d,-4.42,-3.56,0,1);tabouret(d,-3.41,-3.56,0,2)
    casier(d,5.30,-2.64,0,pi/2,2.65)
    coffre(d,3.54,-.84,0,pi,1.52,0,0)
    ecritoire(d,4.43,-5.30,0,0,1.92,1)
    coffre(d,-5.66,-4.75,0,-pi/2,1.32,2,1)
    panneau(d,-1.51,2.11,-.30,pi,.46,.72,0)
    panneau(d,1.51,2.11,-.30,pi,.46,.72,1)
    panneau(d,-6.02,2.12,-4.47,-pi/2,.83,.72,2)
    tapis(d,0,-2.50,0,2.27,3.05,0)
    # Deux chambres individuelles étroites. Couleurs et têtes de lit distinctes.
    lit_simple(d,-4.33,-1.64,H,pi,0)
    coffre(d,-2.95,-.81,H,pi,1.02,0,1)
    lit_simple(d,4.28,-1.64,H,pi,1)
    coffre(d,2.97,-.81,H,pi,1.02,1,2)
    panneau(d,-1.28,H+1.90,-.30,pi,.45,.60,0)
    panneau(d,1.28,H+1.90,-.30,pi,.45,.60,1)
    tapis(d,0,-1.90,H,2.10,2.65,2)
    # Niveau 2 : troisième chambre à l'arrière et préparation/lecture en façade.
    ecritoire(d,-4.41,-.86,U,pi,2.05,0)
    banc(d,4.65,-1.24,U,pi,2.18,BEIGE)
    coffre(d,1.91,-.83,U,pi,1.23,1,1)
    lit_simple(d,-1.00,-7.40,U,pi/2,2)
    coffre(d,.92,-7.88,U,0,1.24,2,1)
    ecritoire(d,4.63,-7.52,U,0,1.88,2)
    tabouret(d,4.63,-6.56,U,2)
    panneau(d,-6.03,U+2.10,-4.45,-pi/2,.82,.77,0)
    panneau(d,6.03,U+2.12,-4.46,pi/2,.82,.77,2)
    panneau(d,-3.40,U+1.91,-8.13,-pi/2,.45,.61,2)
    tapis(d,0,-1.7,U,2.4,2.4,1)
    tapis(d,-1.07,-6.16,U,2.52,1.22,2)
    for x,z,p,t,r,e in [(-3.92,-2.74,H,"f4e3bf",4.55,1.72),(0,-2.55,H,"f4e4b7",4.9,1.74),(4.30,-3.25,H,"e8e9d8",4.68,1.65),(-4.65,-5.47,H,"f3ddbb",4.2,1.44),
       (-4.2,-2.10,U,"f3e5b7",4.6,1.66),(0,-2.02,U,"e5e9d8",4.7,1.62),(4.26,-2.10,U,"f5deb9",4.7,1.66),
       (-4.19,-1.94,U+H2,"f4e3bd",4.6,1.63),(0,-1.88,U+H2,"e6e9dc",4.8,1.58),(4.27,-1.93,U+H2,"f4e1b9",4.6,1.65),
       (-1.18,-7.0,U+H2,"e6e9db",4.6,1.55),(4.44,-7.32,U+H2,"f3e0c3",4.2,1.46)]:
        suspension(d,x,z,p-.76,p-.23,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.08,0),("Repas",-2.48,-2.41,0),("Casier",4.11,-2.64,0),("Préparation",3.00,-5.30,0),("Pied de volée",-4.82,ZA,0),("Palier",4.87,ZA,H),("Galerie",4.87,ZB,H),
       ("Chambre sauge",-3.03,-1.64,H),("Chambre safran",3.03,-1.64,H),("Palier second",-4.82,ZB,U),("Lecture",-4.41,-2.10,U),("Salon",3.54,-2.15,U),
       ("Chambre bleue",-2.62,-7.12,U),("Bureau haut",3.23,-7.52,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,0,1.34,-4.9,73),("repas",-2.48,-2.41,0,-3.93,1.07,-2.41,73),("casier",4.11,-2.64,0,5.30,1.18,-2.64,74),
       ("preparation",3.00,-5.3,0,4.43,1.03,-5.30,74),("montee",-4.82,ZA,0,0,1.92,ZA,73),("palier",4.87,ZA,H,4.87,H+1.2,-4.40,73),
       ("sauge",-3.03,-1.64,H,-4.33,H+1.05,-1.64,74),("safran",3.03,-1.64,H,4.28,H+1.05,-1.64,74),("montee2",4.87,ZB,H,0,H+1.75,ZB,75),
       ("palier2",-4.82,ZB,U,-2.6,U+1.05,-2.6,73),("lecture",-4.41,-2.10,U,-4.41,U+1.1,-.86,73),("salon",3.54,-2.15,U,4.65,U+.95,-1.24,73),
       ("bleue",-2.62,-7.12,U,-1.0,U+1.03,-7.40,75),("bureau-haut",3.23,-7.52,U,4.63,U+1.09,-7.52,73),("sortie",0,-3.82,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[-2.48,-2.41],[-2.48,-4.32],[0,-4.32],[2.86,-2.64],[4.11,-2.64],[2.86,-2.64],[2.86,-4.67],[3,-5.3],[2.86,-4.67],[0,-5.3],[-4.82,-5.92],[-4.82,ZA],[A,ZA,0],[B,ZA,H],[4.87,ZA,H],[4.87,ZB,H],[5.25,-3.43,H],[3.03,-3.43,H],[3.03,-1.64,H],[2.02,-1.62,H],[1.35,-1.62,H],[-1.35,-1.62,H],[-3.03,-1.64,H],[-1.35,-1.62,H],[1.35,-1.62,H],[3.03,-1.64,H],[3.03,-3.43,H],[5.25,-3.43,H],[4.87,ZB,H],[B,ZB,H],[A,ZB,U],[-4.82,ZB,U],[-4.82,-2.10,U],[-4.41,-2.10,U],[-2.50,-2.15,U],[2.50,-2.15,U],[3.54,-2.15,U],[2.50,-2.15,U],[-2.50,-2.15,U],[-4.82,-2.10,U],[-4.82,ZB,U],[-4.82,-7.12,U],[-2.62,-7.12,U],[-2.62,-5.96,U],[1.90,-5.96,U],[3.23,-7.52,U],[1.90,-5.96,U],[-2.62,-5.96,U],[-2.62,-7.12,U],[-4.82,-7.12,U],[-4.82,ZB,U],[A,ZB,U],[B,ZB,H],[4.87,ZB,H],[4.87,ZA,H],[B,ZA,H],[A,ZA,0],[-4.82,ZA],[-4.82,-5.92],[0,-5.3],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00067");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
