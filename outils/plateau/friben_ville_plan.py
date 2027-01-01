"""Coupe de Friben. Le numéro intérieur ne désigne jamais un plateau du château."""
from math import cos,sin,radians,ceil

X0,Z0=-1920.,3900.
PIED=7.
HAUT=PIED+50.
CENTRE=(X0,Z0)
NOM="Friben008"
BOUTIQUES="friben_enseignes"
ORNEMENTS="friben_ferrures"
TAVERNE=(X0-6.,51.,Z0+7.)
PORTAIL=(X0,HAUT+.426,Z0+5.73)
RUE=10.496
R_CENTRE=4.96
R_LIEN=7.696
R_HAUT=12.83
ENTREES=(0.,180.,270.)


def niveau(n):
    return PIED+4.*(n-1)


def point(r,a,h):
    t=radians(a)
    return X0+r*cos(t),h,Z0+r*sin(t)


def arc(r,a,b,h):
    n=max(1,ceil(abs(b-a)/4.))
    return [point(r,a+(b-a)*i/n,h) for i in range(n+1)]


def vis(r,a,b,y,h,n):
    """Découpe commune à la pose, aux contacts et aux essais."""
    return [point(r,a+(b-a)*i/n,y+(h-y)*i/n) for i in range(n+1)]


def helices():
    yield "accès",vis(6.552,68.,180.,PIED,niveau(2),30),2.174
    for etage in range(2,12):
        a=30. if etage%2 else 210.
        yield f"noyau {etage}",vis(R_CENTRE,a,a+150.,niveau(etage),niveau(etage+1),32),2.26
    for nom,a,b,d,f in (("haute",222.,492.,7,10),("basse",30.,210.,7,9),
                        ("gauche",-24.,-112.,12,11),("retour",-11.,77.,11,12)):
        yield nom,vis(R_LIEN,a,b,niveau(d),niveau(f),abs(f-d)*28),2.196
    for a in ENTREES:
        yield f"terrasse {a}",vis(R_HAUT,a+6.5,a+62.,HAUT-1.38,niveau(12),34),2.376


def galerie(n):
    """Ouvertures de la paroi des échoppes par niveau."""
    bornes={2:((183.,207.),),3:((4.,26.),),4:((184.,206.),),5:((4.,26.),),
            6:((184.,206.),),7:((4.,26.),(203.,221.)),8:((185.,205.),),
            9:((211.,230.),),10:((135.,153.),(184.,206.)),
            11:((225.,247.),(336.,349.)),12:((184.,206.),(336.,354.))}
    return bornes[n]


def terrasse(a):
    return [point(r,a,h) for r,h in ((0.,HAUT),(7.63,HAUT),(11.64,HAUT-1.38),(R_HAUT,HAUT-1.38))]+arc(R_HAUT,a,a+6.5,HAUT-1.38)[1:]


def marches():
    """Contrôles des liaisons et des paliers, dans le sens montant ou descendant."""
    lignes={}
    lignes["seuil"]=[(X0,HAUT,Z0),(X0,HAUT,Z0+2.041),(X0,HAUT+.426,Z0+3.841),PORTAIL]
    for a in ENTREES:
        lignes[f"sommet {a}"]=terrasse(a)
        lignes[f"sortie {a}"]=arc(R_HAUT,a+62.,a+73.,51.)+[point(RUE,a+73.,51.)]
    lignes["approche"]=[point(0.,57.,PIED)]+arc(6.552,57.,68.,PIED)
    lignes["entrée du noyau"]=arc(6.552,180.,195.,11.)+[point(R_CENTRE,195.,11.)]
    for n in range(2,13):
        a=0. if n%2 else 180.
        y=niveau(n)
        lignes[f"palier {n}"]=arc(R_CENTRE,a,a+30.,y)
        if n not in (9,11):
            lignes[f"sortie {n}"]=[point(R_CENTRE,a+15.,y),point(RUE,a+15.,y)]
    lignes["aller 10"]=arc(R_LIEN,132.,144.,43.)+[point(RUE,144.,43.)]
    lignes["entre 7"]=arc(R_LIEN,222.,212.,31.)+[point(RUE,212.,31.)]
    lignes["bifurcation"]=arc(RUE,212.,375.,31.)
    lignes["entre 9"]=[point(RUE,15.,31.)]+arc(R_LIEN,15.,30.,31.)
    lignes["sortie 9"]=arc(R_LIEN,210.,220.,39.)+[point(RUE,220.,39.)]
    lignes["à droite"]=arc(RUE,73.,-15.,51.)+arc(R_LIEN,-15.,-24.,51.)
    lignes["couloir"]=arc(R_LIEN,-112.,-123.,47.)+arc(RUE,-123.,-17.5,47.)+arc(R_LIEN,-17.5,-11.,47.)
    lignes["porte"]=arc(R_LIEN,77.,89.,51.)+[(X0,51.,Z0+8.218),(X0-3.3,51.,Z0+8.218),
                                           (X0-6.,51.,Z0+8.218),(X0-6.,51.,Z0+7.)]
    lignes["prairie"]=[point(0.,40.,HAUT),point(11.03,40.,HAUT)]
    for n in range(2,12):
        lignes[f"rue {n}"]=arc(RUE,0.,360.,niveau(n))
    lignes["rue haute"]=arc(RUE,164.,454.,51.)
    return lignes
