"""Des rives du 004 aux talus du 005, positions par tronçons de la V1.

Le modèle de la pierre est indépendant de l'axe, du profil du terrain et
de l'écart de pose. Une annexe RP01 se lit par case comme les berges du 004.
"""
from argparse import ArgumentParser
from math import hypot, sin, cos, pi, tau, ceil, atan2
from pathlib import Path
from random import Random
import tempfile

from karluin_bords_plan import FORMES, MASSE, Ligne, cadre, placer, sceller
from karluin_parcelles import Sol,Emprise
from karluin_meridien_plan import sur, VX, VZ, chemins as meridien
from relief_jeu import Relief
from secteurs_plan import Boites


RACINE=Path(__file__).resolve().parents[2]
NOM="karluin_voies"
# Laisser l'emprise des lieux de la carte et leurs abords aux compositions
# du plateau. Les cotes sont celles des ouvrages, dans le sens X, Z.
RESERVES=(
    (-180.,4510.,37.,37.),(190.,4160.,136.,154.),
    (640.,3730.,786.,790.),(1260.,3520.,313.,311.),
    (285.,3160.,66.,78.),(-240.,340.,85.,89.),(0.,0.,668.,659.),
    (-700.,-2650.,337.,337.),(1960.,-1630.,163.,194.),
    (-3330.,-1490.,239.,193.),(-2680.,1405.,248.,237.),
    (3460.,820.,269.,277.),(2040.,2480.,195.,191.),
    (-1630.,-3860.,154.,143.),(-3950.,120.,171.,168.),
    (3201.,-3590.,1148.,1148.),
)


def preparer(plan):
    sol=Sol(42.)
    for x,z,w,e in RESERVES: sol.reserver(Emprise(x,z,w,e,0.,"site"))
    for j,trajet in enumerate(plan["voies"]):
        if j==2: continue
        sol.rue(trajet,plan["largeurs"][j]+1.714)
    for trajet in plan["sentiers"]: sol.rue(trajet,6.127)
    for trajet in meridien().values(): sol.rue([(x,z) for x,y,z in trajet],5.631)
    for x,d,l,e in ((-48.,24.,32.,32.),(-18.,24.,38.,8.617),(-48.,1.,7.14,21.),
                    (-48.,-24.,42.,45.)):
        a,_,b=sur(x,d)
        sol.reserver(Emprise(a,b,l,e,atan2(VX,-VZ),"méridien"))
    return sol


class Lisiere:
    def __init__(self,relief):
        self.relief=relief
        self.sol=preparer(relief.plan)
        self.masses=Boites()
        self.details=Boites()
        self.refus=0
        self.accord=0

    def inscrire(self,banque,nom,x,y,z,angle,e,limite):
        groupe=self.masses if banque==MASSE else self.details
        groupe.placer(banque,nom,x,y,z,angle,e,limite)

    def appui(self,x,z,a,k,e):
        if hypot(x,z)>4819.: return False
        y=sceller(self.sol,self.relief.hauteur,k,x,z,a,e)
        if y is None:
            self.refus+=1
            return False
        placer(self.inscrire,k,x,y,z,a,e)
        self.accord+=1
        return True

    def bouquet(self,x,z,a,k,e):
        if hypot(x,z)>4832.: return
        if not self.sol.prendre(Emprise(x,z,e*2.821,e*2.821,a,"herbes"),.208): return
        y=self.relief.hauteur(x,z)
        self.details.placer("bocage",f"CanopSimple{k}",x,y,z,a,e,77)
        self.details.placer("duvets",f"Corolles{k}",x,y,z,a,e,39)

    def enfilade(self,ligne,d0,d1,bord,ecart,mode,graine):
        """Passages, colonnettes, pans de mur et fossés aux rythmes différents."""
        r=Random(graine)
        d=d0
        while d<d1:
            groupe=r.choice(mode)
            nombre=r.randrange(1,5) if groupe!=2 else r.randrange(2,7)
            portee=r.uniform(.851,1.121)
            hauteur=r.uniform(.764,1.194)
            biais=r.uniform(-.347,.347)
            if groupe==1: biais*=.37
            for j in range(nombre):
                if d>=d1: break
                k=groupe*4+r.randrange(4)
                facteur=portee*r.uniform(.913,1.107)
                e=(facteur,hauteur*r.uniform(.814,1.091),facteur)
                x,z,a=cadre(ligne,d,bord*(ecart+.794*sin(j*.99)+r.uniform(-.731,.731)))
                self.appui(x,z,a+biais+.03*j,k,e)
                d+=FORMES[k].largeur*facteur+r.uniform(1.619,5.231)
            d+=r.uniform(4.713,14.479)

    def voie(self,numero,debut,fin,rythmes):
        ligne=Ligne(self.relief.plan["voies"][numero])
        rayon=.5*self.relief.plan["largeurs"][numero]
        for s in (-1,1):
            graine=505104+numero*7919+s*55471+round(debut)
            for i,(delta,choix) in enumerate(rythmes):
                self.enfilade(ligne,debut,fin,s,rayon+delta,choix,graine+3511*i)
            r=Random(graine+539)
            d=debut+1.619
            while d<fin:
                x,z,a=cadre(ligne,d,s*(rayon+r.uniform(2.24,5.168)))
                if r.random()<.329:
                    self.appui(x,z,a+r.uniform(-.17,.17),r.choice((16,18,18,19)),r.uniform(.73,1.15))
                d+=r.uniform(4.136,11.431)
            d=debut
            while d<fin:
                d+=r.uniform(.834,3.911)
                x,z,a=cadre(ligne,d,s*(rayon+r.uniform(2.39,7.64)))
                self.bouquet(x,z,a,r.randrange(6,16),r.uniform(.719,1.217))

    def sud(self):
        # Deux angles de pierre encadrent la percée vers la ville. Les
        # lanternes sur les murs bas du pavillon restent devant le décor.
        for x,d,a,k,e in ((-10.,18.,0.,8,.873),(10.1,17.6,.059,10,.879),
                          (-10.617,31.,.061,4,1.03),(11.6,30.,-.119,7,1.194),
                          (13.209,6.217,.581,0,.81),(18.423,-3.15,.447,3,.751),
                          (-16.147,-2.62,-.683,5,.883),(5.,-16.11,1.457,7,.837)):
            u,_,v=sur(x,d)
            angle=atan2(VZ,VX)+a+(.0 if x>0. else pi)
            self.appui(u,v,angle,k,e)
        self.voie(0,21.,897.,[(5.02,(2,3,3,4)),(12.527,(0,1,1,2,2)),
                              (27.541,(0,1,1,2)),(47.142,(0,0,1,2))])

    def produire(self):
        self.sud()
        return {NOM:self.masses,NOM+"_proches":self.details}


def verifier_dalles(terrain,bandes,dossier,*,voies=(0,)):
    """Contrôler le gabarit sur les poses du fichier, sans les autres quartiers."""
    from gabarit_trajet import Degagement
    def bande(pts):
        resultat=[]
        for (x,z),(u,v) in zip(pts,pts[1:]):
            n=max(1,ceil(hypot(x-u,z-v)/3.12))
            for i in range(n):
                a,b=x+(u-x)*i/n,z+(v-z)*i/n
                resultat.append((a,terrain.hauteur(a,b),b))
        resultat.append((u,terrain.hauteur(u,v),v))
        return resultat
    trajets={"voie"+str(k):bande(terrain.plan["voies"][k][:107] if k==0 else terrain.plan["voies"][k]) for k in voies}
    trajets["heures"]=bande(terrain.plan["sentiers"][3])
    trajets.update(meridien())
    test=Degagement(trajets)
    table={}
    for boite in bandes.values():
        for cle,banques in boite.cellules.items():
            for banque,modeles in banques.items():
                table.setdefault(banque,{})[cle]=modeles
    art=RACINE/"jeu/art/karluin"
    plan={"chantiers":{"voies":{"instances":table}}}
    for b in sorted(table):
        destination=dossier if (dossier/(b+".glb")).exists() else art
        test.lire(destination,[b],plan)
    test.verifier("Chaussées")
    print(f"Couronnement à {test.sous_dalle(108.44):.3f} m")


def generer(terrain,verifier,dossier):
    bande=Lisiere(terrain)
    boites=bande.produire()
    for nom,b in boites.items():
        dest=dossier/(nom+".bin")
        if verifier:
            with tempfile.TemporaryDirectory() as test:
                copie=Path(test)/dest.name
                b.ecrire(copie)
                if dest.read_bytes()!=copie.read_bytes(): raise ValueError(f"{nom} · poses à régénérer")
        else: b.ecrire(dest)
        print(f"{nom} · {len(b.cellules)} cellules · {b.n} poses")
    return boites


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--verifier",action="store_true")
    p.add_argument("--gabarit",action="store_true")
    p.add_argument("--dossier",type=Path,default=RACINE/"jeu/monde",help="Dossier de sortie")
    p.add_argument("--art",type=Path,default=RACINE/"jeu/art/karluin",help="GLB à vérifier")
    args=p.parse_args()
    terrain=Relief(RACINE,"karluin")
    boites=generer(terrain,args.verifier,args.dossier)
    if args.gabarit: verifier_dalles(terrain,boites,args.art)
