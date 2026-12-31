"""E00042 - Logis du rucher de cire, invention non canonique."""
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
KEY="e00042";ID=100042;SCENE="E00042";NOM="Logis du rucher de cire"
W,D=16.094577536,11.828965479;H,H2=3.703285959,3.207245706
ANCHOR=(2475.031339417,1222.482008057);NORMAL=(-.544199850,.838955614)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e5d7b4";MAUVE="a87b3f";PRUNE="514f40";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b57b5f";FERNOIR="44413f";PIERRE="c4b197"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("b49b87","baa58e","c5ae98","bd9d85","ac917d")
def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f4d18c",VITRE)
# E42 : seule la retombe des baies jour est raccourcie de 346 mm; cadre, vitrage,
# tringle, attaches et haut du tissu conservent leurs parametres historiques.
def croisee_courte(m, w, h, typ, ton, ep):
    """Laisser la vue ouverte, garder les gonds et la traverse à l'intérieur."""
    from charpente_logis import cadre, lame, rang, retombe, BOIS_NOIR, CHENE, CIDRE, NOYER, FER_NOIR, OR, BRONZE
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
            d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_courte,self.w,self.h,self.type,self.couleur,ep)
            return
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
    typ="clos" if (i+28+cote*5+n*3)%11==3 else "jour"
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
    m=d.lot("BalustresRucher","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)

MIEL="d7a446";CHARBON="514f40";CIRE="efd283";BRUN="77573a";CHANVRE="d5c295";OR="d1aa55";SAUGE="7d8868"
A=-3.6;B=4.8;ZA=-10.02;ZB=-7.20;E=.89;U=H+H2
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.185922189,2.827738819,ferme=True,modele="Rucher",couleur=CHARBON))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=MAUVE if n==0 else CHARBON,lambris=.86 if n==0 else .70,ep=.19)
    sol(d,X0,-2.70,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.52,.47))
    sol(d,-2.70,2.70,Z1,Z0,teintes=PLANCHES)
    sol(d,2.70,X1,Z1,Z0,teintes=("c5b29b","d0bfa9","cdb9a2","c6b7a4"),mat=GRÈS,module=(.53,.61))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.56,H,n=20,ouvert=False,retour=None,couleur=MAUVE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.56,U,bas=H,n=17,ouvert=False,retour=None,couleur=CHARBON)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.31,fermer=False,ton=BRUN,portee=1.92,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.30,fermer=False,ton=BRUN,portee=1.88,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=BRUN,portee=1.70,aisseliers=False)
    # Trois alcôves en façade, cuisine et couchages. Ce mur se termine avant la deuxième trémie.
    for n,y in ((0,0),(1,H),(2,U)):
        ht=H if n==0 else H2
        for xw in (-2.70,2.70):
            mur(d,xw,-3.18,5.98,ht-.29,y=y,a=pi/2,cloison=True,ep=.17,bois=MAUVE if xw<0 else CHARBON,lambris=.80,
                baies=[huis(.27,1.91,2.38,modele=f"Alcove{n}{int(xw>0)}")])
    # Reprise historique : fermer uniquement les bords visuels mesurés.
    # Les surfaces Appuis, le pavage et les rectangles pièce existants restent exacts.
    for niveau in (H,U,U+H2):
        haut=niveau==U+H2
        m=d.lot("Solives","Charpente") if haut else d.lot("Sols")
        bas=niveau-(.181 if haut else .307)
        dessus=niveau-(.023 if haut else .004)
        for signe in (-1,1):
            xx=signe*(W/2-.228)
            m.bloc((xx,(bas+dessus)/2,(Z1-.043+Z0-.007)/2),(.066,dessus-bas,Z0-Z1+.036),BRUN,BOIS)
        # 1 mm stagger prevents a coplanar strip end at the intentional corner contact.
        m.bloc(((X0+X1)/2,(bas+dessus)/2+.003,Z1-.0105),(X1-X0+.002,dessus-bas,.066),BRUN,BOIS)
    m=d.lot("Solives","Charpente")
    for h,z0,z1,portee in ((H-.31,ZA+E+.15,Z0,1.92),(U-.30,ZB+E+.15,Z0,1.88),(U+H2-.18,Z1,Z0,1.70)):
        n=max(1,round((z1-z0)/portee))
        for i in range(n):
            z=z0+(i+.5)*(z1-z0)/n
            for signe in (-1,1):
                m.bloc((signe*(W/2-.224),h-.093,z),(.048,.175,.140),BRUN,BOIS)
    # Deux cloisons sous toiture seulement, sans surface de collision nouvelle.
    m=d.lot("Pans")
    for xx in (-2.70,2.70):
        bas=U+H2-.295; haut=U+H2-.175
        m.bloc((xx,(bas+haut)/2,-3.18),(.166,haut-bas,5.976),IVOIRE,CHAUX)
    m=d.lot("ReliefsAlveolesFlanc","Charpente")
    for x,z,y,hh,a in [(A+1.7,ZA+.84,0,H,0),(A+3.4,ZA+.84,0,H,0),(A+5.1,ZA+.84,0,H,0),(A+6.85,ZA+.84,0,H,0),(B-2,ZB+.84,H,H2,pi),(B-4,ZB+.84,H,H2,pi),(B-6,ZB+.84,H,H2,pi)]:
        t=abs(x-(A if y==0 else B))/(B-A)
        yy=y+.21+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),CHARBON,BOIS,coupe=.017)
        m.bloc((x,yy,z-.05625),(.52,.23,.0875),CHARBON,BOIS)
        for k in (-1,0,1):
            hexagone(m,x+k*.18,yy,z+.022,.071,MIEL)
def hexagone(m,x,y,z,r,ton):
    outer=[(x+r*cos(k*tau/6),y+r*sin(k*tau/6),z) for k in range(6)]
    inner=[(x+r*.69*cos(k*tau/6),y+r*.69*sin(k*tau/6),z+.003) for k in range(6)]
    for k in range(6):m.face([outer[k],outer[(k+1)%6],inner[(k+1)%6],inner[k]],ton,BOIS)
def panneau_miel(d,x,y,z,a,w,h,variant):
    m=d.lot("PanneauxRucherAlveoles","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.031),(w,h,.062),BRUN,BOIS,coupe=.025,k=2)
        for v in (-h*.24,h*.24):
            m.bloc((0,v,-.080),(w-.15,.077,.045),BRUN,BOIS)
        m.bloc((0,0,.006),(w-.095,h-.095,.026),CHARBON if variant else CHANVRE,BOIS)
        for row in range(3):
            for i in range(4):
                u=(i-1.6)*w*.19+(row%2)*w*.075
                v=(row-1)*h*.255
                hexagone(m,u,v,.021,min(w*.092,h*.132),CIRE if (i+row)%2 else MIEL)
def pot(m,h,ton,forme):
    r=.14 if forme==0 else .18
    profil(m,0,0,0,[(0,r*.60),(.03,r*.80),(h*.28,r),(h*.61,r*.96),(h*.80,r*.72),(h*.92,r*.74),(h,r*.82)],ton,ÉMAIL,17)
    profil(m,0,h,0,[(0,r*.84),(.025,r*.76),(.047,r*.57)],BRUN,BOIS,16)
    m.bloc((0,h*.53,r*.968),(.12,h*.24,.013),CIRE,ÉTOFFE)
    for k in range(3):m.bloc((0,h*.53+((k-1)*.025),r*.978),(.075,.008,.01),BRUN,BOIS)
def cadre_ruche(m,ton,variant):
    # Cadre stocké à froid, pas d'insectes; grille sculptée de cellules hexagonales visibles.
    w=.63;h=.44
    m.bloc((0,h*.5,0),(w-.08,h-.08,.037),"b78136",BOIS)
    for s in (-1,1):
        m.bloc((s*(w*.5-.025),h*.5,0),(.05,h,.065),ton,BOIS)
        m.bloc((0,h*.5+s*(h*.5-.025),0),(w+.06,.05,.074),ton,BOIS)
    for j in range(5):
        for i in range(6):
            u=(i-2.75)*.082+(j%2)*.027
            v=.065+j*.073
            hexagone(m,u,v,.022,.037,CIRE if (i+j+variant)%3 else MIEL)
def ruche_vide(d,x,z,y,a,forme):
    m=d.lot("RuchesVidesPiedsToit","Mobilier")
    h=.92 if forme else .75
    with place(d,m,x,z,y,.86,.72,h+.10,a):
        for s in (-1,1):
            m.taille_douce((s*.31,.11,0),(.15,.22,.68),BRUN,BOIS,coupe=.022)
        for j in range(3):
            yy=.25+j*(h-.25)/3
            hh=(h-.25)/3
            m.taille_douce((0,yy+hh*.5,0),(.79,hh-.019,.67),PIN if j%2 else MIEL,BOIS,coupe=.019)
            m.bloc((0,yy+hh*.5,.34),(.31,.065,.028),BRUN,BOIS)
        m.taille_douce((0,h+.025,0),(.86,.06,.72),CHARBON,BOIS,coupe=.025)
        m.bloc((0,.24,.347),(.40,.042,.016),NOYER,BOIS)
def petit_panier(m,h,r):panier(m,h,r,anse=False,charge="linge",n=14)
def etagere_miel(d,x,z,y,a,usage,w=2.24):
    m=d.lot("EtagereRayonnagesCire","Mobilier")
    with place(d,m,x,z,y,w,.62,1.93,a):
        for s in (-1,1):m.taille_douce((s*(w*.5-.065),.96,0),(.13,1.92,.59),BRUN,BOIS,coupe=.021)
        for j in range(4):m.taille_douce((0,.12+j*.58,0),(w,.09,.62),PIN,BOIS,coupe=.016)
        if usage==0:
            for j in range(3):
                for i in range(4):
                    u=((i+.5)/4-.5)*(w-.30)
                    hh=.25+.04*((i+j)%3);forme=(i+j)%2
                    d.serie(f"PotMiel{j%2}{i%2}{int(round(hh*100))}",point((x,y,z),a,u,.169+j*.58,-.025),a,pot,hh,("e1ad5f" if j%2 else "b77c39"),forme)
        elif usage==1:
            for j in range(3):
                for i in range(3):
                    u=((i+.5)/3-.5)*(w-.36)
                    d.serie(f"CadreRuche{i%2}",point((x,y,z),a,u,.17+j*.58,-.025),a,cadre_ruche,PIN,i%2)
        else:
            for j in range(3):
                for i in range(3):
                    u=((i+.5)/3-.5)*(w-.35)
                    d.serie(f"ReserveFibre{j%2}",point((x,y,z),a,u,.17+j*.58,0),a,petit_panier,.23,.20)
def buffet(d,x,z,y,a,w,ton,usage):
    m=d.lot("BuffetsRucherCannages","Mobilier")
    with place(d,m,x,z,y,w,.69,.95,a):
        for s in (-1,1):m.taille_douce((s*(w*.5-.09),.42,0),(.15,.82,.59),BRUN,BOIS,coupe=.024)
        m.bloc((0,.47,-.025),(w-.30,.66,.58),ton,BOIS)
        for i in range(3):
            u=((i+.5)/3-.5)*(w-.31)
            m.taille_douce((u,.45,.28),((w-.42)/3,.49,.055),PIN,BOIS,coupe=.02)
            for k in (-1,0,1):m.bloc((u+k*.105,.43,.315),(.025,.20,.014),BRUN,BOIS)
            m.boule((u,.60,.323),(.041,.032,.021),OR,LAITON,10,5)
        m.taille_douce((0,.88,0),(w,.13,.69),PIN,BOIS,coupe=.024)
        if usage==0:
            with m.repere(-w*.26,.947,-.06):pot(m,.31,MIEL,0)
            with m.repere(w*.24,.947,.05):pot(m,.25,"ba8844",1)
            cierge(m,0,.947,0,.21,allume=False)
        elif usage==1:
            with m.repere(-w*.25,.947,0):panier(m,.39,.39)
            with m.repere(w*.21,.947,.01):linge(m,.54,.42,3)
        else:
            vase(m,-w*.23,.947,0,.30,CUIVRE,anse=True)
            cierge(m,w*.26,.947,.02,.28,allume=True)
def banc(d,x,z,y,a,w,ton):
    m=d.lot("BancsDemiLunesRucher","Mobilier")
    with place(d,m,x,z,y,w,.70,1.04,a):
        for s in (-1,1):
            m.taille_douce((s*(w*.5-.14),.25,0),(.18,.48,.64),BRUN,BOIS,coupe=.025)
            m.poutre((s*(w*.5-.12),.48,-.29),(s*(w*.5-.12),1.03,-.31),.068,BRUN,BOIS)
        m.taille_douce((0,.49,0),(w,.13,.70),PIN,BOIS,coupe=.028)
        m.taille_douce((0,.82,-.30),(w-.10,.37,.09),CHARBON,BOIS,coupe=.026)
        for j in range(4):
            u=((j+.5)/4-.5)*w*.83
            m.boule((u,.615,.03),(w*.113,.081,.27),ton if j%2 else SAUGE,ÉTOFFE,16,8)
            hexagone(m,u,.84,-.249,.070,MIEL)
def tabouret(d,x,z,y):
    m=d.lot("TabouretsPailleRuche","Mobilier")
    with place(d,m,x,z,y,.57,.57,.54,0):
        for i in range(3):
            a=i*tau/3
            m.poutre((.23*cos(a),.04,.23*sin(a)),(.15*cos(a),.47,.15*sin(a)),.067,BRUN,BOIS)
        profil(m,0,.46,0,[(0,.25),(.04,.28),(.09,.24)],CHARBON,BOIS,16)
        for k in range(3):m.bloc((0,.555,(k-1)*.105),(.36,.011,.036),CHANVRE,ÉTOFFE)
def table_repas(d,x,z,y):
    m=d.lot("TableRepasMielNappe","Mobilier")
    with place(d,m,x,z,y,3.10,1.20,.91,0):
        for u in (-1.35,1.35):
            for v in (-.43,.43):profil(m,u,.03,v,[(0,.095),(.13,.11),(.26,.061),(.65,.074),(.77,.11)],BRUN,BOIS,14)
        m.taille_douce((0,.843,0),(3.10,.134,1.20),PIN,BOIS,coupe=.028,k=2)
        m.bloc((0,.915,0),(2.70,.022,.44),SAUGE,ÉTOFFE)
        for u in (-1.02,0,1.02):
            profil(m,u,.93,.12,[(0,.12),(.025,.17),(.062,.185)],IVOIRE,ÉMAIL,16)
            m.boule((u,.997,.12),(.126,.047,.10),"c18b48",GRÈS,14,7)
        with m.repere(-.47,.929,-.17):pot(m,.25,MIEL,0)
        vase(m,.46,.929,-.15,.32,CUIVRE,anse=True)
def poele(d,x,z,y,a):
    m=d.lot("FoyerCuitMiel","Mobilier")
    with place(d,m,x,z,y,2.14,.91,2.15,a):
        m.taille_douce((0,.16,0),(2.14,.32,.91),"b7a58b",GRÈS,coupe=.036)
        for u in (-.85,.85):
            m.taille_douce((u,.85,-.06),(.43,1.45,.75),"b0a387",GRÈS,coupe=.035)
        m.taille_douce((0,1.24,0),(2.10,.19,.88),CHARBON,GRÈS,coupe=.031)
        m.bloc((0,.67,-.337),(1.30,1.03,.10),"5b4b38",GRÈS)
        m.bloc((0,.35,.09),(1.32,.08,.56),"504738",GRÈS)
        for u,v in ((-.36,.15),(.10,.12),(.42,-.07)):
            m.poutre((u-.17,.40,v-.10),(u+.17,.40,v+.10),.075,BRUN,BOIS)
        # Feu éteint ; cendres et bois non symétriques, pas de fausse lumière.
        profil(m,0,1.348,0,[(0,.20),(.025,.27),(.17,.30),(.25,.22)],CHARBON,FER,18)
        m.courbe([(-.27,1.50,0),(-.32,1.65,0),(-.19,1.78,0),(0,1.82,0),(.19,1.78,0),(.32,1.65,0),(.27,1.50,0)],.020,BRUN,BOIS,8)
        m.taille_douce((0,1.83,-.25),(.71,.64,.37),"b8a78d",GRÈS,coupe=.035)
def etabli_cire(d,x,z,y,a):
    m=d.lot("EtabliCireMoulesCadres","Mobilier")
    with place(d,m,x,z,y,2.70,1.23,.99,a):
        for u in (-1.13,1.13):
            for v in (-.43,.43):m.taille_douce((u,.43,v),(.18,.86,.18),BRUN,BOIS,coupe=.025)
        m.taille_douce((0,.90,0),(2.70,.15,1.23),PIN,BOIS,coupe=.031,k=2)
        m.bloc((0,.35,0),(2.35,.10,1.02),CHARBON,BOIS)
        # Moules de cire et cadre à plat, outils posés de manière dissymétrique.
        for u in (-.92,-.50):
            m.taille_douce((u,1.019,-.17),(.32,.08,.45),BRUN,BOIS,coupe=.018)
            for i in (-1,0,1):profil(m,u+i*.087,1.063,-.17,[(0,.028),(.085,.031),(.14,.02)],CIRE,BOIS,10)
        m.bloc((.17,.987,.0),(.69,.021,.48),CIRE,ÉTOFFE)
        for i in range(5):
            for k in range(3):
                m.bloc((.17+(i-2)*.12,1.002,(k-1)*.135),(.085,.012,.072),MIEL,BOIS)
        for v in (-.30,.04,.32):
            m.poutre((.67,1.016,v),(1.07,1.016,v+.06),.022,BRUN,BOIS)
            m.poutre((1.07,1.016,v+.06),(1.19,1.016,v+.08),.018,OR,LAITON)
def separateur(d,x,z,y):
    m=d.lot("CuveCireManuelle","Mobilier")
    with place(d,m,x,z,y,1.29,1.29,1.59,0):
        for i in range(3):
            a=i*tau/3
            m.poutre((.51*cos(a),.04,.51*sin(a)),(.40*cos(a),.54,.40*sin(a)),.125,CHARBON,BOIS)
        profil(m,0,.48,0,[(0,.37),(.10,.45),(.58,.47),(.64,.42)],"b58c53",BOIS,24)
        for q in (.60,1.03):
            profil(m,0,q,0,[(0,.474),(.055,.474)],CHARBON,FER,24)
        m.taille_douce((0,1.17,0),(.91,.10,.91),PIN,BOIS,coupe=.09,k=2)
        m.poutre((-.35,1.28,0),(.35,1.28,0),.057,CHARBON,FER)
        m.poutre((0,1.30,0),(0,1.51,0),.048,CHARBON,FER)
        m.poutre((0,1.51,0),(.40,1.51,0),.036,BRUN,BOIS)
        m.poutre((.40,1.51,0),(.40,1.58,0),.048,BRUN,BOIS)
def lit(d,x,z,y,a,grand,ton):
    m=d.lot("LitTisseCireChanvre","Mobilier")
    w=1.80 if grand else 1.26;L=2.12 if grand else 1.95
    with place(d,m,x,z,y,w+.12,L+.13,1.30,a):
        for s in (-1,1):
            for k in (-1,1):
                ht=1.23 if k<0 else .73
                m.taille_douce((s*w*.49,ht*.5,k*L*.47),(.15,ht,.15),BRUN,BOIS,coupe=.03)
                m.boule((s*w*.49,ht+.025,k*L*.47),(.088,.09,.084),PIN,BOIS,12,7)
            m.bloc((s*w*.47,.30,0),(.16,.27,L),BRUN,BOIS)
        m.bloc((0,.45,0),(w-.12,.23,L-.18),CHANVRE,ÉTOFFE)
        for j in range(7):
            u=((j+.5)/7-.5)*w*.85
            m.boule((u,.61,L*.19),(w*.076,.086,L*.251),melange(ton,.90+.12*(j%3)),ÉTOFFE,15,8)
        for s in (-1,1):m.boule((s*w*.22,.625,-L*.265),(w*.194,.12,.225),IVOIRE,ÉTOFFE,16,8)
        m.taille_douce((0,.93,-L*.48),(w-.12,.50,.12),CHARBON,BOIS,coupe=.025)
        for k in range(5):hexagone(m,(k-2)*w*.16,.92,-L*.48+.066,w*.065,CIRE)
        m.bloc((0,.61,L*.48),(w-.12,.27,.12),BRUN,BOIS)
def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisAlveolesSerrage","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.013,0),(w,.026,l),ton,ÉTOFFE)
        for s in (-1,1):m.bloc((s*(w*.5-.065),.031,0),(.07,.012,l-.05),CIRE,ÉTOFFE)
        for j in range(5):
            for i in range(3):
                u=(i-1)*w*.23+(j%2)*w*.07;v=(j-2)*l*.16;r=min(w*.105,l*.10)
                pts=[(u+r*cos(k*tau/6),.036,v+r*sin(k*tau/6)) for k in range(6)]
                m.face(pts,MIEL if (i+j)%2 else CIRE,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Logis du rucher de cire, E00042",ANCHOR,NORMAL,ambiance="ferme",recul=2.20)
    d.plan.update(court="Cire et miel",superpose=True,largeur_entree=1.22,largeur_sortie=1.18,portee=3.12,accueil=2.16,orientation_accueil=-1.2150163606566495,
      axe=[[0,0],[0,-2.16],[0,-5.22]],eclairage={"fond":"dfd4b8","ambiant":"eae0ca","energie":.46,"brume":"e3d6af","densite":.0024,"lueur":.32})
    architecture(d)
    buffet(d,2.14,-1.24,0,pi/2,1.35,CHARBON,0)
    banc(d,-2.14,-1.26,H,-pi/2,1.42,CHANVRE)
    buffet(d,-2.14,-1.26,U,-pi/2,1.34,MAUVE,2)
    table_repas(d,-5.25,-2.60,0)
    tabouret(d,-6.12,-3.66,0);tabouret(d,-4.64,-3.66,0)
    banc(d,-5.25,-.91,0,pi,2.95,CHANVRE)
    buffet(d,-7.22,-5.35,0,-pi/2,1.66,MAUVE,0)
    etagere_miel(d,-6.8,-10.65,0,0,0,1.78)
    poele(d,6.97,-4.75,0,pi/2)
    buffet(d,5.63,-.88,0,pi,2.50,MAUVE,0)
    etagere_miel(d,6.87,-9.60,0,pi/2,0,1.88)
    panneau_miel(d,7.74,2.02,-6.50,pi/2,.83,.68,0)
    panneau_miel(d,-2.52,1.99,-1.22,-pi/2,.83,.68,0)
    panneau_miel(d,2.52,2.10,-4.80,pi/2,.93,.73,1)
    panneau_miel(d,-2.52,2.01,-4.86,-pi/2,1.06,.64,1)
    tapis(d,0,-2.47,0,2.73,3.8,CHARBON)
    tapis(d,5.00,-2.32,0,2.51,2.62,SAUGE)
    # Premier étage : fabrication familiale puis réserve. Escalier sur l'aile arrière.
    etabli_cire(d,-5.40,-2.44,H,0)
    tabouret(d,-5.00,-3.60,H)
    etagere_miel(d,-5.35,-.96,H,pi,1,2.54)
    separateur(d,-6.12,-6.58,H)
    ruche_vide(d,-7.14,-8.63,H,-pi/2,1)
    ruche_vide(d,-7.14,-9.89,H,-pi/2,0)
    buffet(d,-5.75,-10.65,H,0,1.88,CHARBON,1)
    etagere_miel(d,5.48,-.96,H,pi,2,2.25)
    banc(d,7.14,-3.05,H,pi/2,2.28,CHANVRE)
    buffet(d,6.22,-5.44,H,0,1.80,MAUVE,0)
    panneau_miel(d,-7.74,H+1.92,-5.80,-pi/2,.93,.75,1)
    panneau_miel(d,7.74,H+1.92,-5.93,pi/2,.85,.67,0)
    panneau_miel(d,-2.52,H+1.93,-1.23,-pi/2,.82,.65,1)
    panneau_miel(d,2.52,H+1.91,-4.80,pi/2,.88,.63,0)
    tapis(d,0,-2.52,H,2.72,3.07,SAUGE)
    tapis(d,5.22,-2.59,H,2.43,2.39,CHARBON)
    # Deuxième étage : deux chambres séparées, une salle centrale, lecture près du mur arrière.
    lit(d,-5.91,-2.04,U,pi,True,SAUGE)
    buffet(d,-4.20,-1.03,U,pi,1.21,CHARBON,2)
    banc(d,-6.12,-4.94,U,0,2.16,CHANVRE)
    lit(d,5.61,-2.32,U,pi,False,CIRE)
    buffet(d,7.05,-3.93,U,pi/2,1.58,MAUVE,2)
    banc(d,5.88,-5.40,U,0,2.38,CHANVRE)
    buffet(d,-6.03,-10.65,U,0,2.35,MAUVE,1)
    buffet(d,5.60,-10.65,U,0,2.27,CHARBON,2)
    panneau_miel(d,-7.74,U+1.90,-5.82,-pi/2,.91,.72,0)
    panneau_miel(d,7.74,U+1.88,-5.93,pi/2,.87,.71,1)
    panneau_miel(d,-2.52,U+1.83,-4.88,-pi/2,.92,.72,0)
    panneau_miel(d,2.52,U+1.83,-1.25,pi/2,.73,.60,1)
    panneau_miel(d,-2.88,U+1.86,-1.25,pi/2,.77,.61,0)
    tapis(d,0,-2.44,U,2.8,3.24,CHARBON)
    tapis(d,-5.11,-3.96,U,2.58,1.35,SAUGE)
    tapis(d,0,-9.32,U,2.88,1.76,MAUVE)
    for x,z,p,t,r,e in [(-5.4,-3.48,H,"f7e4bf",4.7,1.76),(0,-2.80,H,"f5dda9",5.2,1.77),(5.4,-3.05,H,"f4e3bf",5.1,1.76),
        (-6.14,-7.55,H,"f1e2bb",4.8,1.46),(6.16,-7.60,H,"f7dbac",4.92,1.56),
        (-5.35,-3.48,U,"f5e5c7",4.7,1.69),(0,-2.83,U,"f3e5b7",5.0,1.66),(5.27,-3.22,U,"f2e7cb",4.75,1.63),
        (-6.18,-7.58,U,"f5e6ca",4.63,1.46),(6.4,-5.50,U,"eee5c6",4.35,1.42),
        (-5.3,-3.10,U+H2,"f4e0b0",4.7,1.64),(0,-2.8,U+H2,"eddec4",5.0,1.60),(5.3,-3.19,U+H2,"f7e3bb",4.6,1.62),
        (-5.7,-9.26,U+H2,"e9dfc3",4.25,1.37),(5.52,-9.25,U+H2,"f2ddba",4.55,1.41)]:
        suspension(d,x,z,p-.76,p-(.176 if p>U+.01 else .23),taille=.43,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.16,0),("Repas",-3.31,-2.91,0),("Réserve",-6.8,-9.42,0),("Foyer",5.75,-4.75,0),("Miel",5.72,-9.60,0),("Volée A",-4.52,ZA,0),
       ("Palier premier",5.74,ZA,H),("Etabli",-3.44,-2.91,H),("Cuve",-4.42,-6.58,H),("Ruches",-5.91,-8.63,H),("Réserve cire",5.28,-2.55,H),("Volée B",5.75,ZB,H),
       ("Palier second",-4.52,ZB,U),("Chambre ouest",-3.70,-2.91,U),("Chambre est",3.70,-2.91,U),("Salon",4.30,-4.68,U),("Linge arrière",-6.03,-9.28,U),("Lecture arrière",5.60,-9.28,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.16,0,6.97,1.4,-4.75,73),("repas",-3.31,-2.91,0,-5.25,1.12,-2.60,73),("reserve",-6.8,-9.42,0,-6.8,1.29,-10.65,71),
       ("foyer",5.75,-4.75,0,6.97,1.30,-4.75,72),("miel",5.72,-9.60,0,6.87,1.27,-9.60,73),("montee",-4.52,ZA,0,.4,1.8,ZA,73),
       ("palier1",5.74,ZA,H,5.74,H+1.21,-6.9,74),("etabli",-3.44,-2.91,H,-5.4,H+1.13,-2.44,75),("cuve",-4.42,-6.58,H,-6.12,H+1.11,-6.58,73),
       ("ruches",-5.91,-8.63,H,-7.14,H+.91,-8.63,74),("stock",5.28,-2.55,H,5.48,H+1.24,-.73,74),("montee2",5.75,ZB,H,.5,H+1.56,ZB,75),
       ("palier2",-4.52,ZB,U,-2.7,U+1.22,-4.3,73),("chambre-ouest",-3.70,-2.91,U,-5.91,U+1.04,-2.04,73),("chambre-est",3.70,-2.91,U,5.61,U+1.06,-2.32,73),
       ("salon",4.30,-4.68,U,5.88,U+.93,-5.40,73),("linge",-6.03,-9.28,U,-6.03,U+1.02,-10.65,74),("lecture",5.60,-9.28,U,5.6,U+1.08,-10.65,74),
       ("sortie",0,-3.65,0,0,1.35,-.1,70)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.16],[-1.95,-2.91],[-3.31,-2.91],[-3.31,-5.59],[-3.31,-6.6],[-5.15,-7.5],[-6.8,-9.42],[-5.15,-7.5],[-1.95,-6.6],[1.95,-6.6],[4.3,-6.6],[5.75,-4.75],[5.75,-9.6],[5.7,-7.96],[0,-7.96],[-4.52,-8.68],[-4.52,-10.02],[-3.6,-10.02,0],[4.8,-10.02,3.703285959],[5.74,-10.02,3.703285959],[5.74,-8.63,3.703285959],[6.22,-6.105,3.703285959],[4.65,-6.105,3.703285959],[4.65,-4.56,3.703285959],[3.56,-4.56,3.703285959],[3.56,-2.91,3.703285959],[5.28,-2.55,3.703285959],[3.56,-2.91,3.703285959],[1.95,-2.91,3.703285959],[-1.95,-2.91,3.703285959],[-3.44,-2.91,3.703285959],[-3.44,-5.95,3.703285959],[-4.42,-5.95,3.703285959],[-4.42,-6.58,3.703285959],[-4.42,-8.63,3.703285959],[-5.91,-8.63,3.703285959],[-4.42,-8.63,3.703285959],[-4.42,-6.58,3.703285959],[-4.42,-5.95,3.703285959],[-3.44,-5.95,3.703285959],[-3.44,-2.91,3.703285959],[-1.95,-2.91,3.703285959],[1.95,-2.91,3.703285959],[3.56,-2.91,3.703285959],[4.43,-4.56,3.703285959],[4.65,-6.105,3.703285959],[5.75,-6.105,3.703285959],[5.75,-7.2,3.703285959],[4.8,-7.2,3.703285959],[-3.6,-7.2,6.910531665000001],[-4.52,-7.2,6.910531665000001],[-4.52,-5.75,6.910531665000001],[-3.7,-5.75,6.910531665000001],[-3.7,-2.91,6.910531665000001],[-1.95,-2.91,6.910531665000001],[1.95,-2.91,6.910531665000001],[3.7,-2.91,6.910531665000001],[4.3,-4.68,6.910531665000001],[3.7,-2.91,6.910531665000001],[1.95,-2.91,6.910531665000001],[-1.95,-2.91,6.910531665000001],[-3.7,-2.91,6.910531665000001],[-3.7,-5.75,6.910531665000001],[-4.52,-5.75,6.910531665000001],[-4.52,-7.2,6.910531665000001],[-4.52,-9.28,6.910531665000001],[-6.03,-9.28,6.910531665000001],[-4.52,-9.28,6.910531665000001],[5.6,-9.28,6.910531665000001],[4.3,-9.28,6.910531665000001],[-4.52,-9.28,6.910531665000001],[-4.52,-7.2,6.910531665000001],[-3.6,-7.2,6.910531665000001],[4.8,-7.2,3.703285959],[5.75,-7.2,3.703285959],[5.74,-8.63,3.703285959],[5.74,-10.02,3.703285959],[4.8,-10.02,3.703285959],[-3.6,-10.02,0],[-4.52,-10.02],[-4.52,-8.68],[0,-7.96],[0,-5.22],[0,-2.16]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00042");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
