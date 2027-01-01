"""Cotes des vestiges de Karluin, conçus à partir des lectures L001 et L016.

Le pied du grand escalier, les deux fenêtres du sous-sol et les axes
de passage s'expriment tous dans le repère du disque de 005-v1.
"""
from profil_volees import points,profil

COUR=49.
CLEFS=37.928
CLOCHE=28.408
LOGE=75.64
OUEST=1174.
EST=1346.
NORD=3436.
SUD=3604.
TOURNE=1208.
RUE=3469.
ARCS=((TOURNE,SUD,1.,0.),(EST,RUE,0.,-1.),(OUEST,3530.,0.,1.))
GRANDE=profil((1228.,COUR,3535.),(1228.,LOGE,3475.),(37,37,37,37),9.62,2.184)
DESCENTE=profil((1285.,COUR,3525.),(1285.,CLEFS,3503.),64,4.877)
ROTONDE=profil((1257.,CLEFS,3496.),(1257.,CLOCHE,3517.),(28,28),5.87,1.56)
VUES=[
    ("herse","La herse brisée",(1201.65,COUR,3613.94,1209.,3601.,.317),
     "La route passe sous la herse. Le cadran de la cour reste immobile au-dessus des piliers."),
    ("loge_haute","La loge du couchant",(1228.,LOGE,3474.178,1243.91,3554.,-.329),
     "Au nord de la cour du vieux château, les longues volées mènent au balcon de la loge."),
    ("escalier_est","L’escalier de l’aile est",(1285.,COUR,3528.61,1285.,3516.,-.421),
     "La chaussée franchit l’ouverture d’un premier escalier. Les lampes de laiton descendent vers les clefs de voûte."),
    ("clefs","La galerie des clefs",(1285.,CLEFS,3489.77,1257.,3489.77,.146),
     "Les clefs ornées conduisent derrière la porte des archives, dans les fondations du château."),
    ("cloche","La cloche engloutie",(1257.,CLOCHE,3520.55,1257.,3538.,.298),
     "Le second escalier descend vers une ancienne fonderie. Un étroit canal suit le pied des arches."),
    ("aula","La salle de l’éclipse",(1267.,COUR,3468.619,1267.,3437.,.268),
     "Sous la trouée du toit, un croissant de cuivre incrusté dans le dallage répond aux verrières."),
]


def parcours_haut():
    return {
        "loge_haute":[(1260.,COUR,3520.),(1245.,COUR,3539.),(1228.,COUR,3539.),
                      *points(GRANDE),(1228.,LOGE,3466.62),(1211.57,LOGE,3466.62)],
        "aula":[(1260.,COUR,3520.),(1267.,COUR,3485.),(1267.,COUR,3468.619),
                (1267.,COUR,3448.),(1255.,COUR,3448.),(1255.,COUR,3471.)],
        "est_ouest":[(1155.,COUR,3530.),(1174.,COUR,3530.),(1201.,COUR,3530.),
                      (1218.,COUR,3542.),(1239.,COUR,3542.),(1260.,COUR,3520.),
                      (1285.,COUR,3504.32),(1324.,COUR,3480.56),(1346.,COUR,RUE),(1365.,COUR,3459.)],
        "herse":[(1201.65,COUR,3613.94),(1208.,COUR,SUD),(1216.73,COUR,3591.14),
                 (1228.,COUR,3570.),(1247.,COUR,3537.),(1260.,COUR,3537.),(1260.,COUR,3585.),
                 (1260.,COUR,3520.)],
        "carillon":[(1216.,COUR,3530.),(1198.,COUR,3530.),(1198.,COUR,3493.58),
                    (1198.,COUR,3485.),(1206.,COUR,3485.),(1206.,COUR,3499.),
                    (1198.,COUR,3503.),(1198.,COUR,3530.)],
        "miroirs":[(1285.,COUR,3531.),(1285.,COUR,3543.441),(1295.363,COUR,3543.441),
                   (1304.309,COUR,3541.316),(1312.,COUR,3541.316),
                   (1319.691,COUR,3541.316),(1319.691,COUR,3556.684),
                   (1304.309,COUR,3556.684),(1304.309,COUR,3541.316),(1304.309,COUR,3525.7)],
    }


def parcours_bas():
    return {
        "clefs":[(1260.,COUR,3520.),(1278.,COUR,3531.),(1285.,COUR,3531.),
                 *points(DESCENTE),(1285.,CLEFS,3489.77),(1257.,CLEFS,3489.77),
                 *points(ROTONDE),(1257.,CLOCHE,3526.16)],
        "cloche":[(1257.,CLOCHE,3526.16),(1264.,CLOCHE,3526.16),
                  (1267.775,CLOCHE,3528.583),(1267.775,CLOCHE,3545.77),
                  (1263.,CLOCHE,3547.84),(1251.,CLOCHE,3547.84),
                  (1246.225,CLOCHE,3545.77),(1246.225,CLOCHE,3528.583),
                  (1250.88,CLOCHE,3526.16),(1257.,CLOCHE,3526.16)],
    }


def decrire(ajouter):
    for trajets in (parcours_haut(),parcours_bas()):
        for nom,pts in trajets.items():
            ajouter(nom,pts[0][1]+.738,[(x,z) for x,_,z in pts])
