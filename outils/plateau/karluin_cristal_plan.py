"""Coupe jouable du cristal noir, dans le repère local du fût du 005.

Le plan de la V1 donne la section, les deux portes et les axes des deux
derniers escaliers. Les replis de l'ascension intermédiaire sont du projet.
Aucun chargement de carte ne sépare la grande porte du palier supérieur.
"""
from math import cos, sin, pi, tau, sqrt, dist, hypot
from pathlib import Path
import json

RAYON=15.24
SEUIL=18.40
COULOIR=72.22
SALLE=76.44
SORTIE=91.44
A=8.24
L=1.89
R=A*sqrt(2.)
COLIMAÇON=3.18
BAS=(0.,0.,12.98)
HAUT=(12.89,SEUIL,0.)
PALIER=(2.38,SORTIE,0.)
VUE=(3150.,17.,-3500.)
SOMMET=311
BRANCHE=[HAUT,(A,SEUIL,0.)]
PIERRE="333c60"
LUEUR="6adbf9"


MARCHES={1:22,2:24,3:20,5:18,6:22}


def tracer():
    """Chaque tronçon donne le chemin des pieds entre ses deux paliers."""
    sections=[]
    def ligne(cle,points,l=3.12,n=0,large=False):
        if not len(points)>1: raise ValueError(cle)
        p=[tuple(t) for t in points]
        if sections and dist(sections[-1]["points"][-1],p[0])>1.e-6:
            raise ValueError(f"{cle} · le palier ne rejoint pas la volée")
        sections.append(dict(cle=cle,points=p,largeur=l,marches=n,vaste=large))
    def marches(cle,a,b,n,l=3.12):
        ligne(cle,[a,b],l,n)
    # Quatre volées encadrent la nef de la porte basse. La rue haute
    # donne sur la passerelle située juste à la verticale de la première.
    ligne("portail",[BAS,(0.,0.,A),(A,0.,A),(A,0.,A-L)],large=True)
    for k in range(4):
        def carre(x,z,y):
            for _ in range(k):
                x,z=z,-x
            return (x,y,z)
        y=SEUIL*(k+1)/4.
        marches("loge%d"%k,carre(A,A-L,SEUIL*k/4.),carre(A,-A+L,y),26)
        q=[carre(A,-A+L,y),carre(A,-A,y)]
        if k==3: q.extend([(A,y,0.),(A-L,y,0.)])
        else: q.append(carre(A-L,-A,y))
        ligne("angle%d"%k,q)
    # La seconde porte débouche à l'est sur le palier de la galerie.
    marches("fleche",(A-L,SEUIL,0.),(-A+L,25.02,0.),38)
    ligne("orfevres",[(-A+L,25.02,0.),(-A,25.02,0.),(-A,25.02,-A),(-A+L,25.02,-A)])
    marches("orfraie",(-A+L,25.02,-A),(A-L,31.64,-A),38)
    ligne("virage",[(A-L,31.64,-A),(A,31.64,-A),(A,31.64,-A+L)])
    marches("faucons",(A,31.64,-A+L),(A,38.26,A-L),38)
    ligne("pont",[(A,38.26,A-L),(A,38.26,A),(-A,38.26,A)])
    # La galerie monte sur la paroi courbe. Chaque repos entre deux
    # groupes de marches garde sa propre cote sur les deux cartes.
    repos={0,1,2,3,48,49,50,51,106,107,108,109,160,161,162,163,212,213,214,215}
    marches_totales=196
    n=marches_totales+len(repos)
    bas=38.26
    def flanc(j,t):
        a=pi*(.75+2.75*j/n)
        return (R*cos(a),bas+(COULOIR-bas)*t/marches_totales,R*sin(a))
    j0=t=0
    points=[flanc(0,0)]
    for j in range(n):
        t+=int(j not in repos)
        points.append(flanc(j+1,t))
        if (j in repos)!=((j+1) in repos) or j==n-1:
            ligne("rampe%d"%j0,points,3.26,0 if j in repos else j+1-j0)
            points=points[-1:]
            j0=j+1
    assert t==marches_totales
    ligne("registres",[(x,COULOIR,z) for x,z in [(0.,-R),(5.93,-10.),(8.82,-6.79),
          (8.82,6.91),(6.13,9.91),(3.18,12.181),(0.,12.181)]],4.18)
    ligne("repos",[(0.,COULOIR,12.181),(0.,COULOIR,11.44)],4.18)
    marches("encre",(0.,COULOIR,11.44),(0.,SALLE,3.),24,4.18)
    ligne("cercles",[(0.,SALLE,3.),(-1.123,SALLE,2.351),(-1.138,SALLE,0.),(0.,SALLE,0.)],2.96,large=True)
    def spire(j):
        a=tau*2*j/88
        return (COLIMAÇON*sin(a),SALLE+(SORTIE-SALLE)*j/88,COLIMAÇON*(cos(a)-1.))
    ligne("spirale",[spire(j) for j in range(89)],2.84,88)
    ligne("sortie",[(0.,SORTIE,0.),PALIER],2.84)
    verifier(sections)
    return sections


def verifier(sections):
    assert sections[0]["points"][0]==BAS and sections[-1]["points"][-1]==PALIER
    assert abs(SORTIE-SALLE-15.)<1.e-6 and abs(SORTIE-300*.3048)<1.e-6
    assert abs(2*RAYON-SORTIE/3.)<1.e-6
    assert any(BRANCHE[-1] in d["points"] for d in sections)
    for part in sections:
        p=part["points"]
        for a,b in zip(p,p[1:]):
            pente=(b[1]-a[1])/hypot(b[0]-a[0],b[2]-a[2])
            if not -.00001<=pente<.55: raise ValueError((part["cle"],pente))
        if part["marches"]: assert (p[-1][1]-p[0][1])/part["marches"]<=.181
        assert all(hypot(x,z)<RAYON for x,y,z in p)


def assembler(secteurs):
    trajet=[]
    for d in secteurs:
        if not trajet: trajet.append(d["points"][0])
        trajet.extend(d["points"][1:])
    return trajet


def donnees(lumieres=()):
    sections=tracer()
    axe=assembler(sections)
    def arrondir(p):
        return [round(x,5) for x in p]
    def chemin(p):
        return [arrondir(q) for q in p]
    disque=[[15.*cos(k*tau/96),15.*sin(k*tau/96)] for k in range(96)]
    stations=[("Grande porte",BAS),("Chemin de ronde",HAUT),("Pont des faucons",(-A,38.26,A)),
              ("Galerie inscrite",(8.82,COULOIR,-6.79)),("Cristal noir",(0.,SALLE,3.)),
              ("Dernier palier",PALIER)]
    return dict(format="aincrad.cristal/1",nom="Tour du cristal noir",numero=1,
        centre=VUE,pierre=PIERRE,lueur=LUEUR,largeur=3.12,pieces=[],batiments=[],annexes=[],
        axe=chemin((x,z) for x,_,z in axe),contour=chemin(disque),montee=chemin(axe),
        longueur=round(sum(dist(p,q) for p,q in zip(axe,axe[1:])),4),
        marches=sum(d["marches"] for d in sections),seconde=chemin(BRANCHE),
        stations=[[s,x,z,h] for s,(x,h,z) in stations],lumieres=list(lumieres),
        troncons=[[d["cle"],d["largeur"],chemin(d["points"])] for d in sections])


def ecrire(racine,lampes):
    d=donnees(lampes)
    cible=Path(racine)/"jeu/monde/cristal.json"
    cible.write_text(json.dumps(d,ensure_ascii=False,separators=(",",":"))+"\n",
                     newline="\n",encoding="utf-8")
    print(f'{d["marches"]} marches, {d["longueur"]:.3f} m et {len(lampes)} feux')


if __name__=="__main__":
    d=donnees()
    cible=Path(__file__).resolve().parents[2]/"jeu/monde/cristal.json"
    if cible.is_file():
        f=json.loads(cible.read_text(encoding="utf-8"))
        assert f==json.loads(json.dumps(donnees(f["lumieres"]))), "Plan du cristal à reproduire"
    print(d["marches"],"marches,",d["longueur"],"m")
