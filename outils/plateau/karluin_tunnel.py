"""Profil des trois niveaux puis raccord à la mine par un puits distinct.

Le plan 005-v1 donne l'axe du passage. Les deux franchissements verticaux,
la place des marches, l'altitude des galeries et les salles sont nos choix.
Ce module n'a besoin ni de Blender ni de NumPy.
"""
from math import cos, sin, tau, dist, hypot
from pathlib import Path
import json

RAYON_VOLÉE=5.33
MARCHES=240
FOND=-10.6
LÈVRE=32.
PUITS=(-240.,340.)
# Segment, côté dans le sens de la descente, longueur de l'approche,
# demi-largeur et profondeur du caveau, nom.
CAVEAUX={
    14:(1,8.5,4.4,8.7,"ex_voto"),
    43:(-1,15.,5.5,10.5,"faille"),
    66:(1,11.,4.7,10.2,"trappe"),
    97:(1,6.,6.9,13.8,"lanternes"),
    138:(-1,17.1,7.3,15.2,"pontons"),
    192:(1,8.6,5.3,9.7,"geodes"),
    233:(-1,11.,6.8,12.6,"cadrans"),
    278:(1,6.,5.5,10.4,"atelier"),
    319:(1,21.,7.1,14.4,"sanctuaire"),
    369:(-1,11.,4.88,10.1,"vigie"),
}
# Largeurs à la naissance de la voûte, changements de rythme et de matière.
# Le dernier secteur près de chaque dédoublement reste droit.
PALIERS=[
    (2,2.3,3.8,1.96),(5,2.3,3.8,1.96),(7,1.55,2.54,1.15),
    (11,1.55,2.54,1.15),(13,2.05,3.,1.43),(20,2.05,3.,1.43),
    (22,3.7,3.73,2.11),(25,3.7,3.73,2.11),(28,1.86,3.,1.42),
    (39,1.86,3.,1.42),(41,1.56,2.66,1.24),(55,1.56,2.66,1.24),
    (57,2.73,3.86,2.46),(61,2.73,3.86,2.46),(64,1.4,2.5,1.14),
    (74,1.4,2.5,1.14),(77,2.51,3.2,2.18),(86,2.51,3.2,2.18),
    (90,3.6,4.34,2.67),(100,3.6,4.34,2.67),(103,1.61,2.75,1.46),
    (117,1.61,2.75,1.46),(121,2.88,3.76,2.4),(133,2.88,3.76,2.4),
    (136,5.88,5.86,4.25),(151,5.88,5.86,4.25),(155,2.27,3.12,2.01),
    (168,2.27,3.12,2.01),(172,1.45,2.68,1.16),(183,1.45,2.68,1.16),
    (188,3.62,3.09,2.8),(209,3.62,3.09,2.8),(215,2.14,3.38,1.96),
    (237,2.14,3.38,1.96),(242,4.48,4.08,3.66),(258,4.48,4.08,3.66),
    (262,1.51,2.73,1.37),(272,1.51,2.73,1.37),(275,2.24,2.87,1.46),
    (286,2.24,2.87,1.46),(289,3.83,4.99,2.99),(302,3.83,4.99,2.99),
    (306,1.72,2.75,1.56),(315,1.72,2.75,1.56),(318,3.41,3.9,2.29),
    (329,3.41,3.9,2.29),(333,2.53,3.93,2.02),(345,2.53,3.93,2.02),
    (348,1.47,2.72,1.22),(357,1.47,2.72,1.22),(362,2.51,3.67,1.95),
    (378,2.51,3.67,1.95),(382,2.11,3.16,1.68),(388,2.11,3.16,1.68),
]


def profil(i):
    for (a,*p),(b,*q) in zip(PALIERS,PALIERS[1:]):
        if a<=i<=b:
            return tuple(x+(y-x)*(i-a)/(b-a) for x,y in zip(p,q))
    raise ValueError(f"Sous-sol hors profil · {i}")


def altitude(i):
    if i==0: return 19.
    if i<6: return 6.4
    if i<8: return 6.4-.7*(i-6)
    if i<46: return 5.
    if i<48: return 5.-4.2*(i-46)
    if i<69: return -3.4
    if i<71: return -3.4-3.6*(i-69)
    return FOND


def escalier(j):
    angle=tau*(.25+3.75*j/MARCHES)
    return (PUITS[0]+RAYON_VOLÉE*cos(angle),
            FOND+(LÈVRE-FOND)*j/MARCHES,PUITS[1]+RAYON_VOLÉE*sin(angle))


def caveau(points,i):
    a,b=points[i:i+2]
    dx,dz=b[0]-a[0],b[2]-a[2]
    s,l,w,e,nom=CAVEAUX[i]
    n=hypot(dx,dz)
    assert a[1]==b[1] and profil(i)==profil(i+1) and n>5.3
    return ((a[0]+b[0])*.5,a[1],(a[2]+b[2])*.5),(dz*s/n,0.,-dx*s/n),l,w,e,nom


def cote(t):
    return [round(x,5) for x in t]


def relier(d):
    v=json.loads((Path(__file__).resolve().parents[2]/"docs/cartes/005-v1/donnees/traces.json")
                 .read_text(encoding="utf-8"))["voies"]
    axe=v[2]["trace"]
    assert len(axe)==392 and axe[33]==[285,3160]
    axe[:8]=[(560.,3430.),(560.,3400.),(560.,3398.),(560.,3391.),(554.,3384.),
             (540.,3384.),(533.,3385.6),(525.,3387.)]
    axe[31:36]=[(x,3160.) for x in (301.,295.,285.,275.,268.)]
    axe[387:]=[(-240.,365.),(-240.,347.5)]
    points=[cote((x,altitude(i),z)) for i,(x,z) in enumerate(axe)]
    d["galerie_005"]=points
    montee=[cote(escalier(j)) for j in range(0,MARCHES+1,2)]
    montee.extend([[-234.67,32.,341.52],[-229.5,32.,341.52],[-229.5,32.,340.]])
    d["cotes_puits"]=montee
    d["voies"][2]=[[x,z] for x,y,z in points+montee]
    d["voies"][3]=[[-229.5,340.],[-227.25,335.5]]+v[3]["trace"][3:]
    for i in [2,3]:
        ligne=d["voies"][i]
        d["longueurs"][i]=round(sum(dist(a,b) for a,b in zip(ligne,ligne[1:])),2)
    d["caveaux"]={}
    for i in CAVEAUX:
        p,u,l,w,e,nom=caveau(points,i)
        rayon=profil(i)[0]
        def q(r):
            return cote((p[0]+u[0]*r,p[2]+u[2]*r))
        d["caveaux"][nom]=[q(.0),q(rayon),q(rayon+l),q(rayon+l+e),w,p[1]]
    return d


def bifurcations(d,ajouter):
    for nom,(a,b,c,fin,w,y) in d["caveaux"].items():
        ajouter(nom,y+.91,[a,b,c,cote(((c[0]+fin[0])*.5,(c[1]+fin[1])*.5))])
    ajouter("nef",5.91,[(285.,3166.),(285.,3157.),(285.,3160.),(295.,3160.)])
    ajouter("puits",FOND+.93,[(-240.,347.35)]+d["voies"][2][389:])
    ajouter("seconde_ronde",6.99,d["voies"][2][2:49])
    ajouter("troisieme_ronde",-2.49,d["voies"][2][48:76])
    ajouter("logis",33.,d["sentiers"][4]+[(320.63,3410.63)])
    ajouter("profil",5.86,[(285.,3189.),(285.,3183.),(285.,3179.),(285.,3174.),
                            (285.,3170.),(285.,3160.)])
    ajouter("tabletiers",33.,[(285.,3177.),(285.,3167.6),(287.5,3167.6),
                            (287.5,3153.4),(282.5,3153.4),(282.5,3166.54),
                            (287.5,3166.54),(287.5,3153.4),(282.5,3153.4),
                            (282.5,3167.),(281.25,3167.),(281.25,3202.),
                            (285.,3202.)]+d["detours"]["profil"])
