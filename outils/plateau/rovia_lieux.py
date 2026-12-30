"""Départs et trajets propres à la réalisation 3D, en complément des points de l'atlas."""
from __future__ import annotations

import json
from math import cos, sin, pi, dist
from pathlib import Path



USCO=(-2030.,1.58,1610.)


def maison_usco(i):
    t=(i%12)*pi/6.
    return round(USCO[0]+43.2*cos(t),2),USCO[1],round(USCO[2]+43.2*sin(t),2),t+pi*.5


def flotter(i,dx,dz,cote=1.58):
    x,h,z,a=maison_usco(i)
    return (x+dx*cos(a)-dz*sin(a),cote,z+dx*sin(a)+dz*cos(a))


def rives_usco(i):
    return flotter(i,6.961,5.811),flotter(i+1,-6.961,5.811)


def amarres_usco():
    return [(flotter(i,.0,7.172),flotter(i,.0,43.2-(12.553 if i%2==0 else 10.221)))
            for i in [0,3,6,9]]


def trace(points):
    return [[round(x,4),round(z,4)] for x,y,z in points]


def quai_usco(d):
    # Le trait de liaison de la V1 se termine au centre du hameau. Le
    # cheminement précis passe par le flanc de la cabane du nord-est.
    v=d["voies"][7]
    n=v.index([-1974.73,1583.27])
    d["voies"][7]=v[:n+1]+trace([flotter(11,5.364,z) for z in (-16.642,-13.471,-7.172,5.811)]+[
            *rives_usco(11),flotter(0,0.,5.811),*amarres_usco()[0],USCO])
    d["detours"]["usco"]=trace([q for i in range(12) for q in
        [flotter(i,.0,5.811),*rives_usco(i)]]+[flotter(0,.0,5.811)])
    for i,(a,b) in enumerate(amarres_usco()[1:],1):
        d["detours"]["flottant%d"%i]=trace([flotter(i*3,.0,5.811),a,b,USCO])


def vire(t):
    angle=(114.-59.*t)*pi/180.
    h=1.145+14.726*max(.0,min(1.,(t-.046)/.843))
    s=max(.0,min(1.,(t-.638)/.36))
    rayon=30.83+2.55*sin(pi*t)+3.71*s*s*(3.-2.*s)
    return (rayon*cos(angle)-1080.,h,rayon*sin(angle)-4140.)


# La cible visée et l'appui sont enregistrés séparément. Les indices restent
# permanents, même si les groupes de la carte changent d'ordre.
def au_bord():
    x,y,z=vire(1.)
    a=55.*pi/180
    return (x-1.411*cos(a),y,z-1.411*sin(a))


VIRE=au_bord()
DETOURS=[
    ("vire","Balcon des embruns","Une corniche monte entre la nappe et la pierre. Le passage redescend jusqu’à la barque, au sud de l’îlot.",
     (*VIRE,-1080.,-4141.,-.343)),
    ("gondoles","Arc des gondoles","Les proues encadrent la grande arche. Derrière elle, le campanile marque l’approche du bassin.",
     (1040.768,1.,-3026.491,1039.072,-2987.,.164)),
    ("palan","Sous le palan","Une barque d’ivoire attend au fond de la cale. Les marches de l’atelier remontent vers les quais.",
     (967.394,1.48,-2691.67,963.316,-2692.817,-.378)),
    ("entree_nord","La ville sur l’eau","Depuis la rivière, le canal passe entre les débarcadères et rejoint la place de transfert.",
     (1040.,1.,-3243.,1040.73,-3185.,.124)),
    ("joncs","L’anse des roseaux","Contre le jour, les amarres et les toits de chaume découpent les chutes du croissant.",
     (*flotter(9,6.669,5.121),-1989.,1596.,.044)),
    ("cuisine","La table d’Usco","Au centre de l’anneau, la salle du restaurant reste ouverte sur les quatre pontons.",
     (-2030.36,1.58,1617.325,-2027.7,1608.758,-.064)),
    ("terrasse","Blocs de granit","Passé le ponton, les volées du jardin montent vers les verrières et la porte du château.",
     (2610.,2.511,2846.74,2610.,2682.,.153)),
    ("bains","Bains du couchant","La plage du bord ouest se devine entre les colonnes. Un escalier donne sur ce balcon depuis le jardin.",
     (2514.28,16.716,2691.67,1891.,2775.,-.068)),
    ("citrons","Quai des citrons","Au bout de la rampe, un appontement donne sur le pont fleuri et le campanile. Une voie reste libre entre les deux files de bateaux.",
     (1047.153,1.286,-3017.194,1037.9,-2987.,.139)),
]


def completer(d):
    d["stations"]=d["stations"][:35]
    d["poses"]=d["poses"][:35]
    d["poses"][5]=[1026.217,3.,-3220.773,1042.29,-3175.113,.069]
    d["poses"][6]=[1040.,3.,-2902.061,1040.,-2920.,.132]
    d["poses"][8]=[1271.183,5.882,-3145.47,1270.3,-3168.4,-.131]
    d["poses"][10]=[811.864,3.,-2669.672,812.,-2698.,.171]
    d["poses"][18]=[-2039.,1.58,1605.16,-2035.52,1596.,.081]
    d["poses"][29]=[-158.018,8.054,4401.26,-158.60448,4404.14051,.133]
    d["poses"][28]=[-236.34,1.14,4313.,-204.,4334.,.108]
    # La V1 pose le petit pont en travers de la cale. Les deux culées
    # sont déportées de huit mètres sur la rive est du chenal.
    def pont_cale(ligne):
        if ligne==[[963,-2775.8],[963,-2756.2]]: return [[971.,-2775.8],[971.,-2756.2]]
        return ligne
    for cle in ["passerelles","annexes"]:
        d[cle]=[pont_cale(ligne) for ligne in d[cle]]
    d["voies"][12]=[*d["voies"][12][:10],[-159.04,4386.],[-157.69,4394.53],[-158.018,4401.26]]
    d["axe"]=sum((d["voies"][k][:-1] for k in (0,1,4,5,6)),[])+d["voies"][12]
    d["longueur"]=round(sum(dist(a,b) for a,b in zip(d["axe"],d["axe"][1:])),2)
    for ident,nom,description,pose in DETOURS:
        x,h,z,a,b,p=pose
        d["stations"].append([nom,round(x,3),round(z,3),description,ident,"Extrapolation"])
        d["poses"].append([round(v,4) for v in pose])
    # Les débarcadères de la porte orientale laissent le fil d'eau libre.
    if d["voies"][14][0]==[1348,-2920]:
        d["voies"][14]=[[1342.,-2912.], [1348.,-2912.], [1357.,-2912.], [1365.,-2912.],
                        *d["voies"][14][4:]]
    # La gondole de l'atelier est tenue à tribord. Accoster à bâbord.
    # L'angle du quai sud-est se prend depuis le sol pavé. L'axe du
    # platelage est encore au-dessus du canal à la hauteur du dernier mur.
    v=d["voies"][14]
    d["voies"][14]=[[1342.,-2908.427],[1347.793,-2910.49],[1349.47,-2911.797],*v[v.index([1357.,-2912.]):]]
    d["voies"][20]=[[963.,-2766.],[963.,-2722.],[963.,-2707.],[961.81,-2699.],
                    [961.81,-2694.],[961.81,-2688.69],[961.81,-2685.],[961.81,-2683.]]
    d["detours"]={"balcon":[[round(x,4),round(z,4)] for x,y,z in
                             [vire(j/72.) for j in range(73)]+[VIRE]]}
    quai_usco(d)
    d["poses"][25]=[2610.,10.14,2756.3,2610.,2682.,.208]
    d["poses"][26]=[2610.,1.43,2920.,2610.,2687.,.043]
    # Le haubanage laisse une rampe de 3,60 m avant le ponton.
    v=d["voies"][9]
    d["voies"][9]=v[:v.index([2598.86,2940.23])+1]+[[2604.86,2938.1],[2606.93,2931.86],
                     [2609.149,2925.159],[2610.,2922.67],[2610.,2920.]]
    d["detours"]["bains"]=[[2610.,2781.],[2610.,2772.],[2568.39,2772.],
            [2528.,2772.],[2519.,2767.],[2519.,2735.],[2519.,2709.614],
            [2519.,2706.37],[2526.06,2706.37],[2526.06,2690.17],[2514.28,2690.17]]
    d["detours"]["citrons"]=[[1050.19,-3025.29],[1047.693,-3025.29],[1047.692,-3018.48],[1047.153,-3017.194]]
    # Altitude de départ du rayon vertical, pour distinguer une passerelle
    # de la nappe d'eau en dessous et un escalier d'une voûte au-dessus.
    d["sondes"]={"14":3.456,"bains":12.413,"citrons":3.528}
    if len(set(t[4] for t in d["stations"]))!=len(d["stations"]): raise ValueError("Identifiant en double")


if __name__=="__main__":
    fichier=Path(__file__).resolve().parents[2]/"jeu/monde/rovia.json"
    d=json.loads(fichier.read_text(encoding="utf-8"))
    completer(d)
    fichier.write_text(json.dumps(d,separators=(",",":"),ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")
    print(len(d["stations"]),"départs et",len(d["detours"]),"détours du jeu")
