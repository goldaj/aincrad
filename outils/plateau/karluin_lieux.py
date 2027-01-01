"""Ancrages de la carte, au pied de la capsule et à hauteur de joueur.

L'identité documentaire ne dépend pas du point de prise de vue. Les
coordonnées du lieu subsistent même quand un passage impose du recul.
"""
import json
from math import dist, hypot
from pathlib import Path
from karluin_tunnel import bifurcations, relier
from karluin_fosse import fosse, vue, PALIER, GALERIE, QUAI
from karluin_cable import acces
from karluin_enclos import renseigner
from karluin_degres import marche as marche_des_toiles
import karluin_vieux_plan as vieux
import karluin_citerne_plan as citerne
import karluin_bains_plan as bains
import karluin_meridien_plan as meridien
import karluin_shiyaya_plan as hameau
import karluin_parvis_plan as parvis

# Est, hauteur, sud, est et sud visés, inclinaison en radians.
POSES = {
    "seuil": (-181.37,58.,4511.3,640.,3730.,-.039),
    "karluin": (640.,19.,3750.,640.,3730.,.231),
    "auvents": (752.,19.,3739.,781.,3740.,.098),
    "blink": (321.69,38.89,3800.,300.,3800.,-.083),
    "parvis": (378.16,19.,3552.37,351.76,3561.43,-.039),
    "catacombes": (560.,19.,3444.,560.,3423.,.223),
    "chapelle": (285.,5.,3165.,285.,3154.,.058),
    "vieux": (1260.,49.,3573.,1267.,3476.,.208),
    "remontee": (-243.87,32.,360.48,-240.,340.,.179),
    "mananarena": (.38,53.4,271.061,0.,0.,-.213),
    "mine": (0.,9.,33.2,0.,0.,.244),
    "cafe": (150.86,21.6,-97.16,145.952,-89.1,.138),
    "shiyaya": (-700.,26.,-2616.,-700.,-2650.,.134),
    "bains": bains.VUE_EST,
    "mort": (1960.,33.,-1630.,2110.,-1740.,.031),
    "mur": (3585.5,17.,-3207.5,3585.21,-3215.55,.238),
    "dedale": (2803.79,17.27494,-3144.98,2848.5,-3186.5,.201),
    "bas": (3138.75,17.,-3485.,3150.,-3500.,.371),
    "balcon": (3365.23,35.4,-3369.39,3464.,-3393.791,-.157),
    "haut": (3165.,35.4,-3488.75,3150.,-3500.,.148),
    "tour": (3154.,17.,-3424.8,3150.,-3500.,.427),
    "arches": (-3330.,31.,-1475.,-3330.,-1490.,.233),
    "forum": (-2680.,39.,1430.,-2680.,1405.,.077),
    "verriere": (3460.,32.,861.,3460.,820.,.147),
    "fouilles": (2040.,29.,2499.,2040.,2480.,.044),
    "citerne": (-1626.36,31.,-3845.62,-1630.,-3871.48,.278),
    "four": (-3933.,43.,120.,-3950.,120.,.083),
}
AUTRES = [
    ("battants","Relief de la forteresse",(-176.53,58.,4506.69,-183.48,4513.31,.13),
     "La porte du colimaçon porte un château en relief. Les tours en bronze font face aux quartiers du sud."),
    ("heures","Bastion des heures",(192.,19.,4221.,188.,4181.,.398),
     "Deux hautes façades protègent cette ancienne entrée de la ville. Au fond de la cour, deux volées de pierre remontent vers le ciel ouvert."),
    ("courtine","La courtine",(190.,31.6,4182.7,190.,4153.,.442),
     "Un astrolabe de cuivre domine le chemin du pavillon. Les deux escaliers de la cour se rejoignent sous ses anneaux."),
    ("vestibule","Sous les gardiennes",(560.,6.4,3399.,560.,3429.,.248),
     "Au bas de l’escalier, les feux de la place ne sont plus visibles. Les ailes des deux gardiennes sont taillées en creux sur les parois."),
    ("ex_voto","Niche des offrandes",(2.17,2.77,-.32,-1.89,-.06),
     "Sous la première rangée de maisons, des coupelles en terre cuite occupent les tablettes d’un petit caveau."),
    ("faille","La fente bleue",(-1.3,1.97,.0,-.38,.031),
     "Au fond du caveau, un mince rayon bleu filtre entre les blocs tombés sur la veine de cristal."),
    ("trappe","La trappe de bronze",(-2.01,2.09,.24,-2.36,-.093),
     "Au deuxième niveau, les maillons d’une chaîne se perdent dans l’ouverture d’un ancien monte-charge."),
    ("lanternes","Chambre des lanternes",(-2.61,1.69,1.,-2.,.147),
     "Dans la salle basse, des lampes de verre pendent aux anneaux des anciens porteurs."),
    ("pontons","Le chenal tari",(1.6,1.64,.15,-1.7,-.044),
     "Des consoles de pierre marquent l’ancienne ligne d’eau. Le bois a séché entre les piles de la grande salle."),
    ("geodes","Cristal fendu",(-1.74,2.47,.37,-2.,.053),
     "Les tailleurs ont buté sur un banc de roche violette. Les pointes les plus fines se serrent au pied de la cassure."),
    ("cadrans","Les cadrans muets",(1.82,1.41,.03,-.74,.058),
     "Des disques de laiton sans aiguilles gardent les phases de la lune et le souvenir d’une horloge."),
    ("atelier","Tailleurs de stèles",(-1.21,3.54,.6,-1.711,-.042),
     "Les dernières stèles n’ont reçu qu’une bordure. Les traces de gradine sont encore visibles dans la pierre."),
    ("sanctuaire","Les deux couronnes",(.0,1.02,.0,-2.88,.124),
     "Deux couronnes de lumière marquent la salle reculée où les anciens piliers retiennent la montagne."),
    ("vigie","Le guet souterrain",(-1.95,2.73,.17,-1.02,.087),
     "À l’approche du puits, une dernière salle conserve les signaux de couleur de la mine."),
    ("jour","Le jour du puits",(-240.,-10.6,343.23,-240.,340.,1.204),
     "L’escalier tourne autour du vide. Un peu moins de quatre tours séparent les dernières mousses de la lumière du jour."),
    ("maison","Logis des tabletiers",(285.,32.,3181.4,285.,3167.,.201),
     "Au bout du chemin du nord, la maison aux tablettes de buis recouvre la chapelle. L’escalier intérieur descend sous les caves."),
    ("devers","La pierre fendue",(285.,5.,3187.52,285.,3180.,-.084),
     "Entre les deux dalles, avance de profil vers la bande de lumière. Le dernier boyau se franchit à genoux. L’allée principale de la chapelle arrive de l’autre côté."),
    ("boyau","Le passage bas",(285.,5.,3175.09,285.,3171.,-.029),
     "La dalle basse s’arrête près de la chapelle. Le regard se relève progressivement quand le passage s’élargit."),
    ("traverse","L’escalier des mineurs",vue(0,9.,20.46,(0.,7.),-.397),
     "Au sud-est du puits de mine, un escalier de bois passe sous la place. Au second palier, les rails traversent la roche."),
    ("treuil","Sous les treuils",vue(.27,PALIER,8.52,(-8.,1.),.084),
     "Le chevalement repose sur des poteaux cerclés de fer. Les câbles des bennes disparaissent dans la cheminée."),
    ("roulage","La voie de roulage",vue(.12,GALERIE,-12.46,(.0,-29.),.058),
     "Les rails de la mine restent visibles sous la poussière de pierre. La descente principale passe entre les deux berlines."),
    ("filons","Le lac des filons",vue(.18,QUAI,-77.76,(1.,-106.),.102),
     "Au bout de la galerie de roulage, une jetée coupe le lac. Le filon vert se dédouble au-dessus de l’eau. Les deux passerelles en font le tour."),
    ("geants","Le guet des géants",vue(16.71,-6.76,-109.11,(-2.54,-104.948),.159),
     "Les aiguilles les plus hautes touchent presque la voûte. Une ancienne vis d’exhaure remonte entre les deux veines."),
    ("lac","La rive basse",vue(-13.745,-10.51,-104.753,(3.37,-107.38),.193),
     "L’eau remue à quelques doigts des traverses. Des coulées de cuivre se perdent sous la jetée, en direction du puits de mine."),
    ("verrier","Le balcon du verrier",vue(.051,-.16,-117.74,(-.09,-106.14),-.251),
     "Au-dessus de la rive, les anciens essais de verre occupent encore la table de taille. Le petit escalier passe derrière la vis de cuivre."),
    ("bascule","La bascule",(-40.216,30.,273.79,-13.6,275.83,.354),
     "Sur le rebord de Mananarena, les galeries de pesage accueillent les charges de la carrière. Le grand escalier monte à la terrasse au-dessus du bourg."),
    ("pesons","Le grenier des pesons",(-3.283,53.4,275.243,1.51,279.74,.073),
     "À l’abri des larges débords de cuivre, les poids et la balance de l’atelier sont restés sur le dernier plancher. La vue s’ouvre sur le bourg minier au nord."),
    ("tartes","Le comptoir du café",(145.73,21.78,-86.377,142.566,-85.35,-.087),
     "Au revers de la vitrine, les pâtisseries sèchent près de l’âtre. La seconde porte ouvre sur les tables à l’ombre de la galerie."),
    ("veranda","La galerie du café",(144.438,21.78,-77.177,142.036,-76.02,-.331),
     "Sous les rayures des bannes, les dernières tables dominent la pente. La sortie à l’est rejoint les maisons du gradin supérieur."),
    ("retour_cable","Le tambour de la mine",(-12.931,9.,48.361,-5.923,36.768,.648),
     "Le câble plonge entre les maisons, au bord du puits de mine. Les bennes vides tournent sous le grand tambour de fonte."),
    ("quai","Le quai du minerai",(-31.997,53.4,278.012,-5.923,36.768,-.13),
     "Près de la galerie de pesage, un pont rejoint la gare haute. Le long des deux câbles, les bennes montent depuis le carreau et repartent vers le puits."),
    ("poulie","La poulie de renvoi",(-36.71,53.4,282.13,-31.626,285.57,.412),
     "Les bennes basculent à la hauteur du réservoir de cuivre. Au-delà des poulies, les poids du grenier attendent la prochaine pesée."),
    ("degres","La ruelle des lanternes",(439.,21.12,3800.,410.,3800.,.228),
     "La ligne de marches monte par les échoppes jusqu’à la porte de bois. Deux rues se croisent sous les paliers."),
    ("enseigne","Les deux lanternes",(353.84,38.163,3800.,347.,3800.,.126),
     "La porte entre les lanternes s’ouvre sur le restaurant. À droite, l’escalier intérieur dessert la chambre au-dessus de la salle."),
    ("hotes","La salle du restaurant",(340.62,38.89,3801.216,332.,3803.8,-.028),
     "Entre l’âtre et les larges arcades de la terrasse, le comptoir suit la salle. La ruelle redescend à l’est vers le marché."),
    ("aube","La chambre à l’étage",(332.1,43.731,3797.183,325.4,3801.8,-.063),
     "Au-dessus du restaurant, le dernier palier ouvre sur une grande chambre de voyage. Les nuages glissent par-delà les deux piliers."),
    ("ciel_rouge","La table du couchant",(315.12,38.89,3802.1,313.296,3802.788,-.279),
     "Le soleil baisse à gauche des deux piles. Plus loin le ciel se teinte d’indigo et les étoiles apparaissent au-dessus des nuages."),
    ("lunette","La longue-vue",(324.279,43.731,3796.578,322.613,3794.843,-.083),
     "Une lunette sur trépied et des anneaux de laiton occupent un coin de la chambre. Les trois baies ouvrent sur le ciel du soir."),
    ("gradins","Les marches du guet",(677.977,48.754,3741.202,650.,3741.202,-.463),
     "La dernière volée longe le toit du marché. Au-dessus du muret, les lanternes dessinent le tour de la place."),
    ("oranges","La terrasse aux oranges",(675.751,48.754,3748.166,671.041,3753.62,-.109),
     "Les corbeilles de fruits jouxtent le banc de guet. Par temps clair, la vue porte jusqu’aux grandes colonnes de l’auberge."),
    *vieux.VUES,
    *citerne.VUES,
    *bains.VUES,
    ("puits_simples","Le puits aux simples",(-699.53,27.687,-2642.627,-700.,-2650.,.333),
     "La grille en fonte se trouve au sommet du pré. Au nord-ouest, le sentier des bains quitte le bouquet de maisons."),
    ("grenier_vent","Le grenier à vent",(-591.83,26.,-2675.04,-596.878,-2676.44,.604),
     "Une girouette signale les réserves d’herbes. Le passage entre les treilles rejoint les deux autres greniers."),
    *meridien.VUES,
]


def parcours(d):
    """Les boucles de contrôle indiquent un sol puis des points de marche.

    La hauteur de la sonde distingue les sols superposés. On ne fixe pas
    la hauteur de la capsule le long du trajet.
    """
    d["sondes"]={"1":20., "2":20., "3":33., "4":20., "5":20.,
                 "6":11., "7":30., "8":30., "9":50., "10":60.}
    d["detours"]={}
    def ajouter(nom,y,points):
        if nom in d["detours"] or nom in d["sondes"]:
            raise ValueError(f"Nom de trajet réutilisé · {nom}")
        d["detours"][nom]=points
        d["sondes"][nom]=y
    ajouter("descente",59.5,d["voies"][0][:107])
    ajouter("dedale",31.21,d["voies"][0][828:])
    ajouter("ronde",17.972,d["voies"][10][146:])
    ajouter("prises",18.729,d["voies"][10][144:])
    ajouter("terrasse_du_ciel",36.284,[(3360.,-3360.),(3363.31,-3365.94),(3365.23,-3369.39)])
    for k,(u,v) in enumerate(((1,0),(0,1),(-1,0),(0,-1))):
        def place(x,z):
            return (640.+u*x-v*z,3730.+v*x+u*z)
        ajouter("arcade%d"%k,19.721,[place(x,33.731) for x in (9.17,25.9,42.89)])
        ajouter("toile%d"%k,19.729,[place(17.115,z) for z in (16.71,22.279,27.17)])
        if k:
            ajouter("retour%d"%k,19.774,[place(33.741,z) for z in (8.551,19.21,29.757)])
            ajouter("cuir%d"%k,19.739,[place(x,13.868) for x in (18.942,23.117,28.021)])
    ajouter("porte_des_heures",28.,d["sentiers"][3])
    ajouter("courtine",20.,[(190,4211),(190,4131.24),(180.85,4131.24),
                            (180.85,4181),(199.15,4181),(199.15,4131.24),
                            (190,4131.24),(190,4118)])
    ajouter("gardiennes",20.,[(560,3444),(560,3430),(560,3400),(560,3398)])
    bifurcations(d,ajouter)
    vieux.decrire(ajouter)
    citerne.decrire(ajouter)
    bains.decrire(ajouter)
    hameau.decrire(d,ajouter)
    meridien.decrire(ajouter)
    parvis.decrire(ajouter)
    marche_des_toiles(d,ajouter)
    fosse(d,ajouter)
    acces(d,ajouter)
    ajouter("auberge",39.842,[(351.,3800.),(348.,3800.),(345.,3800.),(339.45,3800.),(331.,3800.),
                             (324.,3800.),(318.,3800.),(311.,3800.),(305.21,3800.)])
    ajouter("corniche",39.771,[(319.614,3800.),(319.614,3797.131),(319.589,3795.17),
                              (316.846,3795.1),(315.016,3796.228),(315.016,3801.836),
                              (314.463,3801.641),(312.552,3801.147),(309.603,3801.352),
                              (306.223,3801.346),(305.613,3802.965),(305.613,3797.086)])
    ajouter("service",39.724,[(328.61,3800.),(328.61,3801.807),(335.56,3801.807),
                              (335.56,3805.149),(335.56,3806.091),(329.313,3806.091)])
    ajouter("paradis",39.793,[(345.837,3800.),(345.837,3797.),(345.837,3793.041),
                            (343.51,3793.041),(331.24,3793.041),(329.57,3793.041),
                            (329.57,3796.692),(332.1,3797.183)])
    ajouter("chambre",44.566,[(332.1,3797.183),(329.57,3796.692),(329.57,3800.),
                              (324.287,3798.313),(322.572,3799.86),(323.747,3801.993),
                              (323.747,3806.986),(327.26,3807.156),(330.739,3807.016),(330.929,3805.413),
                              (330.929,3801.056),(334.374,3800.),(338.16,3800.),
                              (338.135,3801.615),(339.813,3801.514),(339.813,3804.858),
                              (337.222,3804.849),(336.529,3804.818),(336.529,3801.046),
                              (339.416,3798.81),(344.214,3798.77),(344.094,3805.61)])
    ajouter("bascule",30.785,[(-43.,273.),(-29.,273.),(-12.,273.),(-7.,273.),
             (10.,273.),(14.3,273.),(14.3,276.),(14.3,284.8),(14.3,287.25),
             (10.,287.25),(-3.,287.25),(-7.3,287.25),(-7.3,271.061),(.38,271.061)])
    ajouter("cafe",22.342,[(151.24,-99.151),(150.,-92.),(148.4,-91.309),
            (148.4,-89.51),(148.4,-86.598),(145.524,-86.148),(145.,-84.),
            (145.,-78.42),(145.,-76.628),(153.,-76.628),(155.,-76.628),(164.04,-76.49)])
    ajouter("veranda",22.36,[(145.,-76.628),(145.,-77.82),(140.81,-77.82),(140.81,-75.1)])
    halles=[(x,z) for typ,x,z,w,e,a in d["batiments"] if typ=="kiosque" and hypot(x,z)<300.]
    for k,(x,z) in enumerate(halles):
        rho=hypot(x,z)
        bord=226. if rho<248.5 else 273.
        ajouter("halle%d"%k,31.126 if k==4 else 26.559,[(round(x*bord/rho,4),round(z*bord/rho,4)),(x,z)])


def cadrage(salle,pose):
    """Les vues obliques sont cotées par rapport à la salle, pas au nord."""
    _,_,a,b,_,y=salle
    l=dist(a,b)
    vx,vz=(b[0]-a[0])/l,(b[1]-a[1])/l
    def point(u,v):
        return round(a[0]+u*vz+v*vx,4),round(a[1]-u*vx+v*vz,4)
    x,z=point(pose[0],pose[1])
    return (x,y,z,*point(pose[2],l+pose[3]),pose[4])


def completer(d):
    relier(d)
    d["stations"]=d["stations"][:len(POSES)]
    assert [s[4] for s in d["stations"]]==list(POSES)
    d["stations"][7][3]="La loge du couchant domine les bassins de la cour. À l’est, l’escalier sous la petite cloche descend à la fonderie."
    d["poses"]=list(POSES.values())
    for cle,nom,p,notice in AUTRES:
        if cle in d["caveaux"]: p=cadrage(d["caveaux"][cle],p)
        d["stations"].append([nom,p[0],p[2],notice,cle,"Extrapolation"])
        d["poses"].append(p)
    souterrains={"arc_souterrain","vasque","clefs","cloche","chapelle","vestibule","jour","devers","boyau","treuil","roulage",
                 "filons","geants","lac","verrier",*d["caveaux"]}
    d["sous_roche"]=[601+i for i,s in enumerate(d["stations"]) if s[4] in souterrains]
    parcours(d)
    renseigner(d)
    assert len(d["stations"])==len({s[4] for s in d["stations"]})==len(d["poses"])<100


if __name__=="__main__":
    fichier=Path(__file__).resolve().parents[2]/"jeu/monde/karluin.json"
    d=json.loads(fichier.read_text(encoding="utf-8"))
    completer(d)
    fichier.write_text(json.dumps(d,ensure_ascii=False,separators=(",",":"),allow_nan=False)+"\n",
                       encoding="utf-8",newline="\n")
    print("Départs",len(d["stations"]))
