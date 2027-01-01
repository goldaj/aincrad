"""E00047 - Logis des joncs souples, invention non canonique."""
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
from mobilier_interieur import lame,cierge,vase
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00047";ID=100047;SCENE="E00047";NOM="Logis des joncs souples"
W,D=20.467200615,12.499862368;H,H2=4.372306095,3.786653287
ANCHOR=(3021.602160950,1214.922770386);NORMAL=(.321935217,-.946761700)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e4d8c6";MAUVE="687850";PRUNE="684c35";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b57b5f";FERNOIR="44413f";PIERRE="c4b197"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("b49b87","baa58e","c5ae98","bd9d85","ac917d")
def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f4d18c",VITRE)
def croisee_courte(m, w, h, typ, ton, ep):
    """Laisser la vue ouverte, garder les gonds et la traverse à l'intérieur."""
    from charpente_logis import cadre, lame, rang, retombe, BOIS_NOIR, CHENE, CIDRE, NOYER, FER_NOIR, OR, BRONZE, VITRE, melange, LAITON, FER, BOIS
    r, t = w * 0.5, h * 0.5
    cadre(m, 0, 0, 0, w + 0.047, h + 0.047, 0.097, BOIS_NOIR, profondeur=ep + 0.018)
    cadre(m, 0, 0, ep * 0.5, w + 0.218, h + 0.202, 0.104, CHENE, profondeur=0.132)
    cadre(m, 0, 0, ep * 0.5 + 0.068, w + 0.255, h + 0.249, 0.029, CIDRE, profondeur=0.035)
    lame(m, (0, -t - 0.072, 0.139), (w + 0.383, 0.125, ep + 0.298), CHENE)
    m.bloc((0, -t - 0.149, 0.181), (w + 0.157, 0.036, 0.217), BOIS_NOIR, BOIS)
    if typ == "clos":
        for i in range(8):
            x = w * ((i + 0.5) / 8 - 0.5)
            m.bloc((x, 0, -0.021), (w * 0.125 - 0.004, h, 0.074), melange(ton, 0.78 + 0.19 * (i % 3)), BOIS)
        for s in (-1, 1):
            m.bloc((0, h * s * 0.321, 0.06), (w - 0.018, 0.076, 0.054), NOYER, BOIS)
            for x in (-0.37, 0.37):
                m.disque(x * w, h * s * 0.321, 0.094, 0.018, FER_NOIR, FER, 6, 0.037)
        return
    if typ == "jour":
        m.bloc((0, 0, -0.049), (w, h, 0.019), "f4d18c", VITRE)
    for s in (-1, 1):
        m.bloc((s * (r - 0.031), 0, 0), (0.044, h, 0.078), ton, BOIS)
        m.bloc((0, t * s * 0.912, 0.012), (w - 0.061, 0.036, 0.064), ton, BOIS)
        m.bloc((s * 0.449 * w, -t - 0.219, 0.151), (0.082, 0.188, 0.225), BOIS_NOIR, BOIS)
        for j in (-1, 1):
            m.bloc((s * (r - 0.014), h * j * 0.351, 0.047), (0.093, 0.126, 0.041), FER_NOIR, FER)
            m.disque(s * (r - 0.03), h * j * 0.351, 0.073, 0.014, OR, LAITON, 6, 0.017)
    if typ != "libre":
        m.bloc((0, h * 0.219, 0.029), (w, 0.041, 0.045), NOYER, BOIS)
        m.bloc((0, 0, 0.029), (0.042, h, 0.059), NOYER, BOIS)
        m.bloc((0.0, -0.101, 0.086), (0.066, 0.142, 0.052), FER_NOIR, FER)
        rang(m, (0.0, -0.077, 0.123), (0.091, -0.17, 0.142), 0.018, BRONZE, LAITON, 7)
    if typ in ("jour", "rideau", "libre"):
        rang(m, (-r - 0.374, t + 0.247, 0.265), (r + 0.374, t + 0.247, 0.265), 0.023, NOYER, BOIS, 9)
        for s in (-1, 1):
            u = s * (r + 0.069)
            m.boule((s * (r + 0.374), t + 0.247, 0.265), (0.058, 0.041, 0.041), OR, LAITON)
            retombe(m, u, -t + 0.110, 0.497, h + 0.070, ton, s, passe=0.267)


class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type=="jour":
            return d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_courte,self.w,self.h,self.type,self.couleur,ep)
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
    typ="clos" if (i+12+cote*5+n*3)%11==3 else "jour"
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
    m=d.lot("BalustresJoncs","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)


SAUGE="687850";JONC="c9a56d";CLAIR="d8c6a0";BRUN="77583f";TERRE="a96d51";LIEN="b18b5f";FONCE="514735";LIN="e8d9b8"
A=-3.6;B=6.9;ZA=-10.64;ZB=-7.65;E=.94;U=H+H2
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.779800084,3.338586275,ferme=True,modele="Joncs",couleur=PRUNE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=SAUGE if n<2 else BRUN,lambris=1.02 if n==0 else .82,ep=.19)
    sol(d,X0,-3.35,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.56,.54))
    sol(d,-3.35,3.35,Z1,Z0,teintes=PLANCHES)
    sol(d,3.35,X1,Z1,Z0,teintes=("c2b19a","d4c2aa","cdb9a2","c6b7a4"),mat=GRÈS,module=(.61,.62))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.66,H,n=23,ouvert=False,retour=None,couleur=SAUGE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.66,U,bas=H,n=20,ouvert=False,retour=None,couleur=BRUN)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=BRUN,portee=1.91,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=BRUN,portee=1.87,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=BRUN,portee=1.78,aisseliers=False)
    for n,y in ((0,0),(1,H),(2,U)):
        ht=H if n==0 else H2
        for xw in (-3.35,3.35):
            # Two discrete front alcoves, wide passage in left-hand working room.
            mur(d,xw,-3.31,6.20,ht-.34,y=y,a=pi/2,cloison=True,ep=.18,bois=SAUGE if xw<0 else BRUN,lambris=.86,
                baies=[huis(.29,2.36 if xw<0 and n==0 else 1.94,2.63,modele=f"Alcove{n}{int(xw>0)}")])
    # Reprise historique : seules fermetures visuelles des jours mesurés.
    # Appuis et plan restent intacts ; joint décalé des coins pour éviter faces coplanaires.
    for niveau in (H,U,U+H2):
        haut=niveau==U+H2
        m=d.lot("Solives","Charpente") if haut else d.lot("Sols")
        bas=niveau-(.181 if haut else .307)
        dessus=niveau-(.023 if haut else .004)
        for signe in (-1,1):
            xx=signe*(W/2-.228)
            m.bloc((xx,(bas+dessus)/2,(Z1-.043+Z0-.007)/2),(.066,dessus-bas,Z0-Z1+.036),BRUN,BOIS)
        m.bloc(((X0+X1)/2,(bas+dessus)/2+.003,Z1-.0105),(X1-X0+.002,dessus-bas,.066),BRUN,BOIS)
    m=d.lot("Solives","Charpente")
    for h,z0,z1,portee in ((H-.34,ZA+E+.15,Z0,1.91),(U-.31,ZB+E+.15,Z0,1.87),(U+H2-.18,Z1,Z0,1.78)):
        n=max(1,round((z1-z0)/portee))
        for i in range(n):
            z=z0+(i+.5)*(z1-z0)/n
            for signe in (-1,1):
                m.bloc((signe*(W/2-.224),h-.093,z),(.048,.175,.140),BRUN,BOIS)
    # Couronnes de chaux en retrait des parois, au-dessus du volume marchable.
    m=d.lot("Pans")
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        bas=y+ht-.345
        haut=y+ht-(.175 if n==2 else .301)
        for xx in (-3.35,3.35):
            m.bloc((xx,(bas+haut)/2,-3.31),(.176,haut-bas,6.196),IVOIRE,CHAUX)
    m=d.lot("ClaiesFlancEscalier","Charpente")
    for x,z,y,hh in [(A+1.6,ZA+.89,0,H),(A+3.45,ZA+.89,0,H),(A+5.25,ZA+.89,0,H),(A+7.0,ZA+.89,0,H),(A+8.8,ZA+.89,0,H),(B-2.0,ZB+.89,H,H2),(B-4.1,ZB+.89,H,H2),(B-6.5,ZB+.89,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A)
        yy=y+.22+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),BRUN,BOIS,coupe=.015)
        m.bloc((x,yy,z-.05625),(.30,.18,.0875),BRUN,BOIS)
        for k in range(5):m.bloc((x+(k-2)*.12,yy,z+.022),(.028,.25,.016),JONC,BOIS)
        for k in range(3):m.bloc((x,yy+(k-1)*.075,z+.034),(.57,.024,.016),SAUGE,BOIS)
def cage_tressee(m,w,d,h,ton,forme):
    # Panier ovale artisanal, montants courbes, brins alternés et anses massives.
    r=w*.5;s=d*.5;n=16
    for k in range(n):
        a=k*tau/n
        pts=[(r*(.78+.22*i/5)*cos(a),h*i/5,s*(.78+.22*i/5)*sin(a))for i in range(6)]
        m.courbe(pts,.017,BRUN,BOIS,6)
    for i in range(8):
        t=(i+.45)/8
        pts=[(r*(.78+.22*t+.012*sin(k*pi/2+i))*cos(k*tau/32),h*t,s*(.78+.22*t+.012*sin(k*pi/2+i))*sin(k*tau/32))for k in range(33)]
        m.courbe(pts,.0125,ton if i%2 else JONC,BOIS,5)
    # Fond plat fermé et rebord discret.
    m.face([(r*.78*cos(k*tau/24),.012,s*.78*sin(k*tau/24))for k in range(24)],BRUN,BOIS)
    m.courbe([(r*cos(k*tau/32),h,s*sin(k*tau/32))for k in range(33)],.022,BRUN,BOIS,6)
    if forme:
        for side in (-1,1):
            m.courbe([(side*r*(.88+.03*sin(k*pi/12)),h+.10*sin(k*pi/12),s*.25*cos(k*pi/12))for k in range(13)],.024,BRUN,BOIS,7)
def panier_sol(d,x,z,y,w,l,h,ton,forme,a=0):
    m=d.lot("GrandesCorbeillesRecolte","Mobilier")
    with place(d,m,x,z,y,w+.08,l+.08,h+.14,a):cage_tressee(m,w,l,h,ton,forme)
def claie(m,w,h,variant,ton):
    for k in (-1,1):
        m.taille_douce((k*(w*.5-.045),h*.5,0),(.09,h,.08),BRUN,BOIS,coupe=.015)
        m.bloc((0,h*.5+k*(h*.5-.045),0),(w,.09,.08),BRUN,BOIS)
    for i in range(9):m.bloc((((i+.5)/9-.5)*(w-.13),h*.5,0),(.021,h-.10,.025),JONC,BOIS)
    for j in range(9):
        yy=(j+.5)/9*(h-.11)+.055
        pts=[(((i+.5)/14-.5)*(w-.11),yy,.023*sin(i*pi/2+j))for i in range(14)]
        m.courbe(pts,.012,ton if (j+variant)%3 else JONC,BOIS,4)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("PanneauxClaiesTressees","Ornement")
    with m.repere(x,y-h*.5,z,a):
        m.taille_douce((0,h*.5,-.047),(w+.06,h+.06,.066),SAUGE if v else TERRE,BOIS,coupe=.021)
        for vpos in (-h*.24,h*.24):
            m.bloc((0,h*.5+vpos,-.0855),(w-.15,.077,.019),BRUN,BOIS)
        claie(m,w,h,v,JONC if v else LIN)
def fagot(m,h,r,ton,bagues):
    for i in range(12):
        a=i*2.399963; rad=r*(.35+.55*((i%4)/3))
        x,z=rad*cos(a),rad*sin(a);dy=.08*cos(i*1.6)
        m.courbe([(x,0,z),(x+.019*sin(i),h*.5,z),(x+.035*sin(i),h+dy,z+.03*cos(i))],.012,ton if i%3 else JONC,BOIS,5)
    # V3c: garder les UV/couleurs natifs des bagues et translater uniquement leur hauteur.
    for y,cible in zip((h*.25,h*.66),bagues):
        debut=len(m.sommets)
        m.courbe([(r*cos(k*tau/24),y,r*sin(k*tau/24))for k in range(25)],.015,BRUN,BOIS,6)
        for i in range(debut,len(m.sommets)):
            x,by,bz=m.sommets[i];m.sommets[i]=(x,by,bz+cible-y)
def pot_joncs(d,x,z,y,a,h):
    m=d.lot("PotsJoncsSechage","Mobilier")
    with place(d,m,x,z,y,.69,.69,h+1.0,a):
        profil(m,0,0,0,[(0,.23),(.07,.31),(.26,.33),(h*.82,.27),(h,.28)],TERRE,ÉMAIL,19)
        for k in range(3):
            u=(k-1)*.13
            with m.repere(u,h*.78,.01):fagot(m,.96-.11*(k%2),.12,JONC if k%2 else SAUGE,((.205,.54),(.265,.60),(.305,.66))[k])
def banc(d,x,z,y,a,w,ton):
    m=d.lot("BanquetteJoncsArceau","Mobilier")
    with place(d,m,x,z,y,w,.79,1.17,a):
        for u in (-w*.5+.15,w*.5-.15):
            m.poutre((u,.04,-.30),(u,.58,-.26),.096,BRUN,BOIS)
            m.poutre((u,.04,.30),(u,.58,.26),.096,BRUN,BOIS)
            m.poutre((u,.56,-.27),(u,1.12,-.32),.077,BRUN,BOIS)
        m.taille_douce((0,.53,0),(w,.13,.78),SAUGE,BOIS,coupe=.028)
        for j in range(8):m.bloc((0,.603,(j-3.5)*.084),(w-.11,.026,.036),JONC if j%2 else LIEN,BOIS)
        for i in range(13):
            u=((i+.5)/13-.5)*(w-.12)
            m.bloc((u,.631,0),(.027,.018,.69),CLAIR,BOIS)
        with m.repere(0,.64,-.28):claie(m,w-.10,.45,1,ton)
        for j in range(3):
            u=((j+.5)/3-.5)*w*.70
            m.boule((u,.725,.035),(w*.13,.081,.27),ton if j%2 else TERRE,ÉTOFFE,16,8)
def table_tresse(d,x,z,y,a):
    m=d.lot("EtabliReprisesVannerie","Mobilier")
    with place(d,m,x,z,y,3.13,1.30,1.01,a):
        for s in (-1,1):
            for k in (-1,1):m.taille_douce((s*1.37,.44,k*.46),(.17,.88,.18),BRUN,BOIS,coupe=.023)
        m.taille_douce((0,.91,0),(3.13,.16,1.30),PIN,BOIS,coupe=.031,k=2)
        m.bloc((0,.37,0),(2.83,.11,1.09),SAUGE,BOIS)
        with m.repere(-.80,.997,-.04):cage_tressee(m,.84,.83,.31,JONC,0)
        # Loose reeds resting horizontally on the table; curved profiles not recolored objects.
        for i in range(6):
            v=(i-2.5)*.08
            m.courbe([(-.32,1.025,v),(.15,1.034,v+.035),(.85,1.021,v+.055)],.014,SAUGE if i%3 else JONC,BOIS,6)
        for v in (-.35,.03,.35):
            m.poutre((1.02,1.03,v),(1.30,1.03,v+.03),.029,BRUN,BOIS)
            m.poutre((1.30,1.03,v+.03),(1.47,1.03,v+.03),.021,"c4a36a",LAITON)
def ratisseur(d,x,z,y,a):
    m=d.lot("RatelierClaiesJoncs","Mobilier")
    with place(d,m,x,z,y,2.76,.72,2.27,a):
        for u in (-1.28,1.28):
            m.taille_douce((u,1.08,-.06),(.16,2.16,.19),BRUN,BOIS,coupe=.025)
            m.bloc((u,.18,0),(.22,.16,.71),SAUGE,BOIS)
        for yy in (.43,1.12,2.15):m.taille_douce((0,yy,-.06),(2.76,.105,.17),BRUN,BOIS,coupe=.018)
        for i in range(3):
            u=(i-1)*.80
            d.serie(f"ClaieBas{i}",point((x,y,z),a,u,.48,.12),a,claie,.72,.56,i,JONC)
            d.serie(f"ClaieHaut{i}",point((x,y,z),a,u,1.18,.12),a,claie,.69,.76,2-i,CLAIR if i%2 else SAUGE)
def rayonnage(d,x,z,y,a,w,usage):
    m=d.lot("RayonnagesJoncsPaniers","Mobilier")
    with place(d,m,x,z,y,w,.82,2.11,a):
        for s in (-1,1):m.taille_douce((s*(w*.5-.07),1.04,0),(.14,2.08,.77),BRUN,BOIS,coupe=.023)
        for j in range(4):m.taille_douce((0,.12+j*.62,0),(w,.11,.82),PIN,BOIS,coupe=.020)
        for j in range(3):
            for i in range(3):
                u=((i+.5)/3-.5)*(w-.30)
                if usage==0:
                    h=.32+.04*(j%2)
                    d.serie(f"PetitPanierJoncs{i%2}{j%2}",point((x,y,z),a,u,.198+j*.62,0),a,cage_tressee,.55,.57,h,JONC if j%2 else SAUGE,i%2)
                elif usage==1:
                    d.serie(f"RouleLingeJoncs{i%2}",point((x,y,z),a,u,.177+j*.62,0),a,linge,.56,.59,3)
def buffet(d,x,z,y,a,w,ton,usage):
    m=d.lot("CoffreEtCommodeTreillis","Mobilier")
    with place(d,m,x,z,y,w,.73,.96,a):
        m.taille_douce((0,.43,0),(w,.84,.70),SAUGE if usage==1 else BRUN,BOIS,coupe=.036)
        for j in range(3):
            u=((j+.5)/3-.5)*(w-.10)
            m.taille_douce((u,.44,.352),((w-.22)/3,.52,.055),PIN,BOIS,coupe=.018)
            for k in range(4):
                v=.27+k*.10
                m.bloc((u,v,.389),((w-.30)/3,.026,.014),ton,BOIS)
            m.boule((u,.62,.400),(.031,.029,.022),BRUN,BOIS,10,5)
        m.taille_douce((0,.895,0),(w+.03,.13,.73),PIN,BOIS,coupe=.025)
        if usage==0:
            d.serie("CorbeilleConsole",point((x,y,z),a,-w*.26,.988,0),a,cage_tressee,.39,.39,.23,JONC,0)
            vase(m,w*.25,.965,.01,.28,TERRE,anse=True)
        elif usage==1:
            with m.repere(-w*.23,.965,0):linge(m,.54,.42,3)
            cierge(m,w*.24,.965,.05,.22,allume=True)
        else:
            cierge(m,-w*.25,.965,-.02,.29,allume=True)
            d.serie("CorbeilleChambre",point((x,y,z),a,w*.23,.988,0),a,cage_tressee,.35,.36,.19,LIN,1)
def tabouret(d,x,z,y,ton):
    m=d.lot("TabouretsJoncsQuadrilles","Mobilier")
    with place(d,m,x,z,y,.58,.58,.55,0):
        for u in (-.21,.21):
            for v in (-.21,.21):m.poutre((u,.05,v),(u*.78,.47,v*.78),.066,BRUN,BOIS)
        m.taille_douce((0,.47,0),(.57,.10,.57),ton,BOIS,coupe=.022)
        for i in range(5):m.bloc((0,.528,(i-2)*.09),(.51,.024,.032),JONC,BOIS)
        for i in range(5):m.bloc(((i-2)*.09,.555,0),(.029,.020,.51),LIN,BOIS)
def table_repas(d,x,z,y):
    m=d.lot("TableRepasNapperonsJoncs","Mobilier")
    with place(d,m,x,z,y,3.43,1.30,.92,0):
        for u in (-1.49,1.49):
            for v in (-.47,.47):profil(m,u,.03,v,[(0,.10),(.13,.11),(.26,.064),(.65,.074),(.77,.11)],BRUN,BOIS,14)
        m.taille_douce((0,.842,0),(3.43,.144,1.30),PIN,BOIS,coupe=.028,k=2)
        for u in (-1.12,0,1.12):
            m.bloc((u,.924,.17),(.59,.020,.46),JONC,ÉTOFFE)
            for k in range(4):m.bloc((u,.939,.035+k*.09),(.52,.01,.02),SAUGE,ÉTOFFE)
            profil(m,u,.949,.17,[(0,.12),(.025,.17),(.062,.185)],IVOIRE,ÉMAIL,16)
            m.boule((u,1.019,.15),(.10,.047,.09),"ba8648",GRÈS,14,7)
        with m.repere(-.47,.919,-.14):cage_tressee(m,.37,.38,.20,JONC,0)
        vase(m,.47,.919,-.15,.34,TERRE,anse=True)
def poele(d,x,z,y,a):
    m=d.lot("FourneauPortePaniers","Mobilier")
    with place(d,m,x,z,y,2.28,.98,2.35,a):
        m.taille_douce((0,.18,0),(2.28,.36,.98),"b4a48b",GRÈS,coupe=.037)
        for u in (-.88,.88):m.taille_douce((u,.92,-.06),(.42,1.47,.83),"ada18a",GRÈS,coupe=.037)
        m.taille_douce((0,1.28,0),(2.24,.19,.95),FONCE,GRÈS,coupe=.031)
        m.bloc((0,.70,-.397),(1.30,1.03,.095),"5c5143",GRÈS)
        for u,v in ((-.40,.16),(.05,.07),(.41,-.09)):
            m.poutre((u-.17,.40,v-.10),(u+.17,.40,v+.10),.075,BRUN,BOIS)
        # Foyer éteint ; trois petits outils de cuisine posés sur la dalle.
        profil(m,.24,1.397,0,[(0,.18),(.035,.25),(.22,.27),(.29,.18)],FONCE,FER,18)
        m.courbe([(-.01,1.62,0),(.0,1.78,0),(.24,1.88,0),(.47,1.78,0),(.49,1.62,0)],.020,BRUN,BOIS,8)
        m.taille_douce((-.30,1.91,-.25),(.82,.92,.43),"b8a78d",GRÈS,coupe=.035)
def lit(d,x,z,y,a,grand,ton):
    m=d.lot("LitTeteClaiesSouples","Mobilier")
    w=1.91 if grand else 1.30;L=2.21 if grand else 2.01
    with place(d,m,x,z,y,w+.16,L+.13,1.35,a):
        for s in (-1,1):
            for k in (-1,1):
                ht=1.28 if k<0 else .74
                m.taille_douce((s*w*.49,ht*.5,k*L*.47),(.16,ht,.16),BRUN,BOIS,coupe=.031)
                m.boule((s*w*.49,ht+.025,k*L*.47),(.093,.093,.092),PIN,BOIS,12,7)
            m.bloc((s*w*.47,.30,0),(.17,.27,L),BRUN,BOIS)
        m.bloc((0,.46,0),(w-.15,.23,L-.18),LIN,ÉTOFFE)
        for j in range(8):
            u=((j+.5)/8-.5)*w*.86
            m.boule((u,.62,L*.19),(w*.065,.086,L*.249),melange(ton,.90+.12*(j%3)),ÉTOFFE,15,8)
        for s in (-1,1):m.boule((s*w*.22,.635,-L*.27),(w*.19,.12,.225),IVOIRE,ÉTOFFE,16,8)
        with m.repere(0,.69,-L*.48):claie(m,w-.13,.56,1,JONC)
        m.bloc((0,.61,L*.48),(w-.12,.27,.12),BRUN,BOIS)
def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisTresseDiagonale","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for s in (-1,1):m.bloc((s*(w*.5-.07),.031,0),(.08,.013,l-.04),CLAIR,ÉTOFFE)
        for j in range(8):
            v=((j+.5)/8-.5)*l*.87
            for i in range(5):
                u=((i+.5)/5-.5)*w*.81
                m.face([(u-.045,.039,v-.08),(u+.05,.039,v-.08),(u+.09,.039,v+.08),(u-.006,.039,v+.08)],CLAIR if (i+j)%2 else JONC,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Logis des joncs souples, E00047",ANCHOR,NORMAL,ambiance="ferme",recul=2.2)
    d.plan.update(court="Joncs souples",superpose=True,largeur_entree=1.38,largeur_sortie=1.32,portee=3.15,accueil=2.19,orientation_accueil=1.4839237689397966,
      axe=[[0,0],[0,-2.19],[0,-5.7]],eclairage={"fond":"dfd6bf","ambiant":"e7e8d1","energie":.45,"brume":"e3d6c0","densite":.0024,"lueur":.32})
    architecture(d)
    buffet(d,2.77,-1.30,0,pi/2,1.56,SAUGE,0)
    banc(d,-2.77,-5.22,0,-pi/2,1.62,LIN)
    banc(d,-2.77,-1.34,H,-pi/2,1.62,LIN)
    banc(d,2.77,-5.25,H,pi/2,1.62,SAUGE)
    buffet(d,2.77,-1.31,U,pi/2,1.50,TERRE,2)
    banc(d,-2.77,-5.22,U,-pi/2,1.62,LIN)
    table_tresse(d,-6.43,-2.75,0,0)
    tabouret(d,-6.12,-4.05,0,SAUGE);tabouret(d,-7.56,-4.05,0,BRUN)
    ratisseur(d,-6.56,-.92,0,pi)
    pot_joncs(d,-9.12,-4.65,0,-pi/2,.67)
    panier_sol(d,-8.66,-7.42,0,1.14,.90,.70,JONC,1)
    panier_sol(d,-9.09,-8.85,0,.81,.82,.59,SAUGE,1)
    buffet(d,-6.86,-11.25,0,0,2.24,SAUGE,0)
    poele(d,9.12,-5.22,0,pi/2)
    table_repas(d,6.17,-2.66,0)
    tabouret(d,5.46,-3.85,0,TERRE);tabouret(d,6.89,-3.85,0,SAUGE)
    banc(d,6.20,-.94,0,pi,3.10,LIN)
    rayonnage(d,8.94,-10.16,0,pi/2,2.48,0)
    panier_sol(d,7.88,-7.64,0,1.05,.86,.54,JONC,1)
    panneau(d,-3.17,2.25,-1.08,-pi/2,.77,.85,0)
    panneau(d,3.17,2.25,-5.17,pi/2,1.17,.92,1)
    panneau(d,-9.93,2.54,-6.03,-pi/2,1.05,.86,0)
    panneau(d,9.93,2.53,-6.88,pi/2,1.05,.86,1)
    panneau(d,-3.17,2.19,-5.28,-pi/2,.95,.77,1)
    tapis(d,0,-2.62,0,3.2,3.94,SAUGE)
    tapis(d,6.1,-2.72,0,3.72,2.38,TERRE)
    # Premier : séchage et réparation de claies, réserve légère, salon et lecture.
    ratisseur(d,-6.50,-.92,H,pi)
    ratisseur(d,-9.08,-5.63,H,-pi/2)
    table_tresse(d,-6.45,-3.15,H,0)
    tabouret(d,-6.40,-4.31,H,SAUGE)
    panier_sol(d,-8.84,-7.55,H,1.15,.84,.60,SAUGE,1)
    pot_joncs(d,-9.15,-9.84,H,-pi/2,.62)
    rayon=rayonnage(d,-6.80,-11.20,H,0,2.68,0)
    rayonnage(d,6.62,-.91,H,pi,2.83,1)
    banc(d,9.07,-3.28,H,pi/2,2.72,SAUGE)
    buffet(d,7.84,-5.94,H,0,2.27,TERRE,1)
    panneau(d,0,H+2.18,-12.20,0,1.08,.82,1)
    panneau(d,-3.17,H+2.18,-5.25,-pi/2,1.02,.86,0)
    panneau(d,3.17,H+2.25,-1.08,pi/2,.77,.79,1)
    panneau(d,-9.93,H+2.42,-6.05,-pi/2,.95,.80,1)
    panneau(d,9.93,H+2.42,-6.12,pi/2,1.00,.82,0)
    tapis(d,0,-2.71,H,3.04,3.25,TERRE)
    tapis(d,6.6,-2.77,H,3.10,2.70,SAUGE)
    # Dernier niveau, deux chambres à claies et espace arrière habité.
    lit(d,-7.32,-2.16,U,pi,True,SAUGE)
    buffet(d,-5.50,-.98,U,pi,1.40,BRUN,2)
    banc(d,-7.11,-5.55,U,0,2.64,LIN)
    lit(d,7.30,-2.45,U,pi,False,TERRE)
    buffet(d,9.03,-4.33,U,pi/2,1.85,TERRE,2)
    banc(d,6.97,-5.55,U,0,2.72,LIN)
    rayonnage(d,-7.02,-11.20,U,0,2.68,1)
    buffet(d,7.47,-11.25,U,0,2.56,SAUGE,2)
    panier_sol(d,9.03,-9.76,U,.85,.82,.53,LIN,1)
    panneau(d,0,U+2.11,-12.20,0,1.08,.82,0)
    panneau(d,-3.17,U+2.11,-1.08,-pi/2,.77,.81,1)
    panneau(d,3.17,U+2.10,-5.20,pi/2,1.01,.81,0)
    panneau(d,-9.93,U+2.40,-6.15,-pi/2,1.02,.84,0)
    panneau(d,9.93,U+2.42,-6.15,pi/2,1.10,.85,1)
    tapis(d,0,-2.72,U,3.1,3.30,SAUGE)
    tapis(d,-6.85,-3.88,U,3.03,1.35,TERRE)
    tapis(d,.50,-9.63,U,3.12,1.36,TERRE)
    for x,z,p,t,r,e in [(-6.43,-3.60,H,"f4e5cb",5.2,1.82),(0,-2.83,H,"f3e5b7",5.6,1.82),(6.13,-3.30,H,"f2e7cb",5.2,1.82),(-8.04,-7.68,H,"f7e6bf",5.14,1.54),(8.06,-8.04,H,"eadfc2",5.03,1.50),
       (-6.35,-3.77,U,"e5edcf",5.0,1.72),(0,-2.74,U,"f4e2c3",5.4,1.70),(6.62,-3.20,U,"f5e5bb",5.1,1.66),(-8.10,-8.14,U,"e6edda",4.8,1.51),(8.55,-6.0,U,"e5e4ce",4.75,1.50),
       (-7.15,-3.13,U+H2,"f4e0b0",5.25,1.70),(0,-2.83,U+H2,"eddec4",5.2,1.67),(7.22,-3.30,U+H2,"f7e3bb",5.2,1.70),(-7.12,-9.75,U+H2,"e9dfc3",4.65,1.42),(7.3,-9.65,U+H2,"f2ddba",4.58,1.39)]:
        # Les 2 seuls caps sans appui ; les trois autres ont déjà une attache réelle aux solives.
        flottant=p>U+.01 and x in (-7.15,7.22)
        suspension(d,x,z,p-.80,p-(.176 if flottant else .24),taille=.43,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.19,0),("Reprises",-4.42,-3.02,0),("Joncs",-8.07,-4.65,0),("Corbeilles",-7.23,-7.42,0),("Repas",4.02,-3.02,0),("Foyer",7.80,-5.22,0),("Rayonnage",7.30,-10.16,0),("Volée A",-4.55,ZA,0),
       ("Palier premier",7.86,ZA,H),("Etabli",-4.46,-3.02,H),("Claies",-7.70,-5.63,H),("Réserve",-6.8,-9.88,H),("Linge",6.55,-2.55,H),("Salon",7.86,-3.28,H),("Volée B",7.86,ZB,H),
       ("Palier second",-4.55,ZB,U),("Chambre ouest",-5.20,-3.02,U),("Chambre est",5.32,-3.02,U),("Repos haut",5.24,-5.22,U),("Linge arrière",-7.02,-9.76,U),("Lecture arrière",7.47,-9.75,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.19,0,-6.43,1.18,-2.75,73),("reprises",-4.42,-3.02,0,-6.43,1.15,-2.75,74),("joncs",-8.07,-4.65,0,-9.12,1.0,-4.65,73),
       ("corbeilles",-7.23,-7.42,0,-8.66,.92,-7.42,73),("repas",4.02,-3.02,0,6.17,1.11,-2.66,74),("foyer",7.8,-5.22,0,9.12,1.32,-5.22,73),("rayonnage",7.3,-10.16,0,8.94,1.14,-10.16,74),
       ("montee",-4.55,ZA,0,.9,2.0,ZA,73),("palier",7.86,ZA,H,7.86,H+1.23,-6.7,73),("etabli",-4.46,-3.02,H,-6.45,H+1.16,-3.15,73),("claies",-7.70,-5.63,H,-9.08,H+1.37,-5.63,74),
       ("reserve",-6.8,-9.88,H,-6.8,H+1.25,-11.20,72),("linge",6.55,-2.55,H,6.62,H+1.28,-.91,74),("salon",7.86,-3.28,H,9.07,H+1.10,-3.28,73),("montee2",7.86,ZB,H,1.2,H+1.75,ZB,75),
       ("palier2",-4.55,ZB,U,-2.5,U+1.05,-4.35,74),("chambre-ouest",-5.20,-3.02,U,-7.32,U+1.08,-2.16,74),("chambre-est",5.32,-3.02,U,7.3,U+1.05,-2.45,73),
       ("repos",5.24,-5.22,U,6.97,U+1.01,-5.55,73),("linge-haut",-7.02,-9.76,U,-7.02,U+1.2,-11.20,72),("lecture",7.47,-9.75,U,7.47,U+1.10,-11.25,74),("sortie",0,-4.1,0,0,1.36,-.10,70)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.19],[-2.35,-3.02],[-4.42,-3.02],[-4.42,-5.06],[-7.16,-5.1],[-8.07,-4.65],[-7.23,-7.42],[-6.0,-8.86],[-2.35,-7.0],[2.35,-7.0],[4.02,-6.85],[4.02,-3.02],[4.04,-5.0],[7.8,-5.22],[6.68,-7.08],[6.68,-8.81],[7.3,-8.81],[7.3,-10.16],[7.3,-8.81],[0,-8.0],[-4.55,-9.32],[-4.55,-10.64],[-3.6,-10.64,0],[6.9,-10.64,4.372306095],[7.86,-10.64,4.372306095],[7.86,-9.4,4.372306095],[7.86,-7.65,4.372306095],[9.42,-6.8,4.372306095],[9.42,-5.2,4.372306095],[6.2,-5.2,4.372306095],[5.16,-4.58,4.372306095],[5.16,-3.02,4.372306095],[6.55,-2.55,4.372306095],[7.86,-3.28,4.372306095],[5.16,-3.02,4.372306095],[2.35,-3.02,4.372306095],[-2.35,-3.02,4.372306095],[-4.46,-3.02,4.372306095],[-4.46,-5.63,4.372306095],[-7.7,-5.63,4.372306095],[-7.28,-8.49,4.372306095],[-6.8,-9.88,4.372306095],[-6.0,-8.66,4.372306095],[-4.46,-6.5,4.372306095],[-4.46,-3.02,4.372306095],[-2.35,-3.02,4.372306095],[2.35,-3.02,4.372306095],[5.16,-3.02,4.372306095],[5.16,-4.58,4.372306095],[6.2,-5.2,4.372306095],[9.42,-5.2,4.372306095],[9.42,-6.8,4.372306095],[7.86,-7.65,4.372306095],[6.9,-7.65,4.372306095],[-3.6,-7.65,8.158959381999999],[-4.55,-7.65,8.158959381999999],[-4.55,-6.42,8.158959381999999],[-5.2,-6.42,8.158959381999999],[-5.2,-3.02,8.158959381999999],[-2.35,-3.02,8.158959381999999],[2.35,-3.02,8.158959381999999],[5.32,-3.02,8.158959381999999],[5.24,-5.22,8.158959381999999],[5.32,-3.02,8.158959381999999],[2.35,-3.02,8.158959381999999],[-2.35,-3.02,8.158959381999999],[-5.2,-3.02,8.158959381999999],[-5.2,-6.42,8.158959381999999],[-4.55,-6.42,8.158959381999999],[-4.55,-7.65,8.158959381999999],[-4.55,-9.76,8.158959381999999],[-7.02,-9.76,8.158959381999999],[-4.55,-9.76,8.158959381999999],[7.47,-9.75,8.158959381999999],[-4.55,-9.76,8.158959381999999],[-4.55,-7.65,8.158959381999999],[-3.6,-7.65,8.158959381999999],[6.9,-7.65,4.372306095],[7.86,-7.65,4.372306095],[7.86,-9.4,4.372306095],[7.86,-10.64,4.372306095],[6.9,-10.64,4.372306095],[-3.6,-10.64,0],[-4.55,-10.64],[-4.55,-9.32],[0,-8.0],[0,-5.7],[0,-2.19]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00047");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
