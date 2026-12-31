"""Relief de la V1 du 004, sillons de navigation et rives praticables.

L'altimétrie de l'atlas décrit la surface de l'eau. Tailler le lit sous
cette cote, puis ajouter les quais, les tabliers et la galerie séparément.
La même abscisse curviligne sert aux rampes, aux obstacles et aux essais.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from math import hypot, sin, cos, pi, tau
from pathlib import Path
import struct
import tempfile

import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter
from rovia_lieux import completer
from rovia_normales import lisser
from secteurs_plan import Atlas, Courbe, ROOT, Tuile, lisse, meler, verifier_joint

RAYON = 4850
DEMI = 4900
COTE = 200
NB = 2*DEMI//COTE
EAU = 1.
VILLE = (1040,-2920)
BUTTE = (-1080,-4140)
TOUR = (-180,4510)
YOFEL = (2610,2690)
COURS = (1,2,4,6,7,8,11,16)
SENTIERS = (12,13,14,15,17)
HAMEAUX = [(-3390,-1820,144,20.5),(-850,4160,104,19.86)]
# Les cotes sont des choix de raccord. Les largeurs sont celles de la V1.
# Dans les zones de portage, les cheminements remontent depuis le fil de l'eau.
PROFILS = {
    12: [(0,1.14),(31,1.14),(100,8.),(300,8.)],
    13: [(0,1.14),(44,1.14),(141,19.86),(550,19.86)],
    14: [(0,3.),(90,3.),(255,24.),(470,32.),(900,60.),(1250,47.),(2000,47.)],
    15: [(0,1.14),(68,1.14),(220,20.5),(710,20.5),(1250,30.),(2200,19.),
         (2600,18.62),(2970,18.62),(3560,43.),(4100,19.),(5000,19.)],
    17: [(0,1.14),(72,1.14),(290,21.),(463,27.),(722,33.46),(1000,33.46)],
}


def anse(x,z,centre,demi):
    """Plage à bords doux, indépendante de la subdivision des secteurs."""
    dx=(x-centre[0])/demi[0]
    dz=(z-centre[1])/demi[1]
    return 1.-lisse(.58,1.,np.hypot(dx,dz))


def houle_rive(x,z):
    return np.sin(.046*x+.021*z)*np.cos(.081*z-.036*x)


def cretes(x,z,rive,plateau,voie):
    """Corniches successives, plus ou moins recoupées par d'anciens bras."""
    n=np.sin(.0067*x+.0081*z+.48*np.cos(.017*z-.019*x))
    ondulation=np.sin(.0131*x-.0162*z)+.273*np.sin(.028*x+.051*z)
    lignes=1.-np.minimum(1.,np.abs(n+.275*ondulation))
    P=np.sin(.037*x+.018*z+ondulation)*np.cos(.026*z-.033*x)
    lignes=np.clip(.76*lignes+.197*P+.087*houle_rive(x,z),0.,1.)
    hauteur=plateau+(9.2+20.1*lignes)*lisse(13.,123.,rive)
    hauteur+=5.84*lignes*lisse(65.,131.,rive)
    lamelles=hauteur/9.81
    arrondi=np.floor(lamelles)+lisse(.238,.762,lamelles%1.)
    hauteur=meler(hauteur,arrondi*9.81,lisse(.23,.89,ondulation)*.84)
    force=lisse(111.,460.,np.hypot(x+1080,z+4140))*lisse(9.,42.,voie)
    return meler(plateau,np.minimum(67.5,hauteur),force)


def pays(x,z):
    # Des pentes alluviales qui redonnent un horizon et des endroits où
    # accoster. La caldeira et le défilé basaltique gardent leurs aplombs.
    ouvert=np.zeros_like(x)
    for a,b,w,d in [(-2056,-3370,476,343),(-32,-3622,549,245),(980,-3310,391,243),
                    (1053,-2525,485,384),(230,-1930,648,462),(-1570,-2310,583,432),
                    (-3000,-1680,638,565),(-2440,-865,598,337),(-1295,-887,343,333),
                    (-931,798,303,432),(-1073,1667,471,490),(-468,2460,441,408),
                    (-507,3239,658,696),(-770,4050,616,416),(2420,2854,1050,965),
                    (2540,955,638,379),(3180,-312,523,511),(3425,-1068,698,712),
                    (-2742,2816,671,562)]:
        if np.max(x)<a-w or np.min(x)>a+w or np.max(z)<b-d or np.min(z)>b+d: continue
        ouvert=np.maximum(ouvert,anse(x,z,(a,b),(w,d)))
    return ouvert


def rives_basses(x,z,rive,largeur,houle,gres,plateau):
    # Une petite grève sablonneuse, une zone humide et, selon l'exposition,
    # une rive en pente douce ou des tables de travertin.
    seuil=1.6+.7*np.sin(.023*z+.073*x)+.36*houle
    distance=np.maximum(.0,rive-seuil+.37*gres)
    ratio=np.clip(distance/largeur,.0,1.)
    haut=1.19+.23*gres+.083*distance+(.67*houle+.27*gres)*lisse(2.,11.,distance)
    haut=np.maximum(1.115,haut)
    banquette=np.sin(x*.006+z*.014)*np.cos(z*.0042-x*.008)
    talus=haut+np.maximum(4.,plateau-haut)*(.78*lisse(.33,1.,ratio)+.22*lisse(.02,.84,ratio))
    marches=(lisse(.28,.35,ratio)*.226+lisse(.53,.61,ratio)*.316+lisse(.81,.914,ratio)*.458)
    return meler(talus,haut+(plateau-haut)*marches,lisse(.06,.68,banquette))


def rayon_lac(q, lac):
    style,x,z,a,b,angle = lac
    u,v = (q-(x,z)).T
    t = angle*pi/180
    i,j = (u*cos(t)+v*sin(t))/a,(-u*sin(t)+v*cos(t))/b
    d = (np.hypot(i,j)-1)*min(a,b)
    if style in ("lac","ile"):
        r = np.arctan2(j,i)
        d += np.minimum(17.,a*.065)*(np.sin(5*r+.3)*.65 + np.sin(9*r)*.31 + np.cos(14*r)*.26)
    return d


class Rives:
    def __init__(self):
        a = self.atlas = Atlas(4)
        assert a.rayon==RAYON and a.raccord("entree",3)==BUTTE and a.raccord("sortie",5)==TOUR
        assert len(a.voies)==21 and len(a.lieux)==35
        self.courbes = {i:Courbe(a.voies[i]["trace"],.45 if i==1 else 1.65)
                        for i in COURS+SENTIERS}
        # La grille originale vaut -64 hors disque. Prolonger la dernière
        # cote existante jusqu'à la découpe circulaire évite une lèvre noire.
        indices = distance_transform_edt(a.h<=-63.,return_distances=False,return_indices=True)
        a.h = a.h[tuple(indices)]
        self.distances = {}
        for i,c in self.courbes.items():
            ds = np.linalg.norm(np.diff(c.p,axis=0),axis=1)
            self.distances[i] = np.r_[0.,np.cumsum(ds)]
        # Deux tranchées de raccord, puis galerie distincte sous le relief.
        # Aucune coupure à l'aplomb du lac en croissant et de ses passerelles.
        canal=a.voies[11]["trace"]
        self.bouches=[Courbe(canal[:26]),Courbe(canal[215:245])]
        self.lacs = a.traces["lacs"]
        # Les ouvertures supplémentaires restent dans le jeu. Elles n'ajoutent
        # aucun renseignement géographique au dossier de l'œuvre.
        self.lacs.extend([
            ["lac",-2532,-3254,84,58,-33],["lac",-1870,-3510,69,53,42],
            ["lac",-303,-3574,82,61,24],["lac",540,-3783,82,53,-15],
            ["lac",964,-2147,105,117,15],["lac",271,-1916,154,83,4],
            ["lac",-734,-2196,101,77,5],["lac",-1814,-2340,112,87,54],
            ["lac",-2587,-2381,83,81,12],["lac",-2846,-2071,129,84,45],
            ["lac",-2886,-1063,127,99,48],["lac",-2083,-707,92,111,12],
            ["lac",-1122,-987,142,89,-20],["lac",-435,-905,71,82,-10],
            ["lac",-874,823,68,146,22],["lac",-982,1664,122,104,35],
            ["lac",-738,2165,66,103,7],["lac",-396,2987,143,117,-2],
            ["lac",-598,3713,112,138,4],["lac",297,2201,107,48,3],
            ["lac",1819,1516,95,137,29],["lac",2647,942,114,103,-24],
            ["lac",3086,313,107,104,-43],["lac",3125,-460,103,121,13],
            # Deux bras épousent le front de la forêt, devant les crêtes
            # nord puis est. Le passage par l'ouest reste à sa cote.
            ["lac",2350,-1943,262,77,-9],["lac",2409,-1627,76,363,9],
            ["lac",2548,-1181,69,223,-36],["lac",2806,-924,328,95,22],
            # Hors du grand circuit, les vasques où se déversent les pluies
            # et la découpe des aiguilles de la corniche.
            ["lac",-3861,-85,118,100,24],["lac",-3972,80,54,211,12],
            ["lac",-3724,148,94,58,-26],["lac",-3881,1913,263,104,-24],
            ["lac",-4066,1787,116,188,-3],["lac",-3618,1972,245,114,-28],
            ["lac",-759,-3707,47,37,11],["lac",36,-3612,85,69,28],
            ["lac",-2022,-3469,127,83,-24],["lac",-395,-941,197,67,48],
            # Un bras latéral depuis la fourche (2960,850). Sans ce dégagement
            # la colline du premier plan masque jusqu'à la lanterne du fanal.
            ["lac",3053,898,131,53,7],["lac",3204,894,174,88,-3],
            ["lac",3358,859,129,109,23],["lac",3524,852,176,132,-7],
            ["lac",3671,887,95,84,29],["lac",3799,932,129,111,-24]])

    def eau(self,q):
        """Écart signé à la rive. Signe négatif dans le chenal."""
        x,z=q.T
        bas,haut = q.min(axis=0),q.max(axis=0)
        bord = np.maximum(abs(x-1040)-327.,abs(z+2920)-336.)
        for i in COURS:
            c=self.courbes[i]
            if c.ecartee(bas,haut,249.): continue
            d,k=c.distance(q)
            largeur=self.atlas.voies[i]["largeur"]*.5
            if i==2:
                largeur = meler(3.6,largeur,lisse(35.,160.,np.hypot(x+1080,z+4140)))
            if i==11:
                d = np.minimum(*(b.distance(q)[0] for b in self.bouches))
            if i not in (1,11):
                largeur += np.minimum(2.15,largeur*.077)*(np.sin(x*.066+z*.051)+.42*np.sin(z*.191-x*.129))
            if i in (2,4,6,16):
                reserve = (lisse(159.,723.,np.hypot(x+1080,z+4140)) *
                           lisse(338.,396.,np.maximum(abs(x-1040.),abs(z+2920.))))
                largeur += reserve*(1.9+1.84*np.cos(x*.023+z*.016)+
                                    3.78*(.5+.5*np.sin(x*.006+z*.018))**3)
            if i in (2,4,6,7,8,16):
                # De larges échancrures latérales laissent l'axe du passage
                # où le place l'atlas. En tournant, un cap cache le suivant.
                retrait=lisse(123.,361.,np.hypot(x+1080.,z+4140.))
                retrait*=lisse(371.,456.,np.maximum(abs(x-1040.),abs(z+2920.)))
                for a,b in [(-580,3850),(-240,4310),(-3160,-1460),(2960,850),
                            (-2035,1604),(-520,450),(-2760,-3220)]:
                    retrait*=lisse(64.,155.,np.hypot(x-a,z-b))
                basses=np.sin(.0121*x+.0087*z+.65*np.cos(.023*z))
                medium=np.cos(.057*x-.039*z+.73*houle_rive(x,z))
                fissures=np.sin(.213*x-.129*z)+np.cos(.081*z+.187*x)
                forme=.5+.284*basses+.161*medium+.068*fissures
                largeur+=retrait*(.42+.723*lisse(26.,44.,largeur*2.))*(
                    1.65*medium+1.24*fissures+19.2*np.maximum(.0,forme)**2.4)
            bord=np.minimum(bord,d-largeur)
        for lac in self.lacs:
            genre,cx,cz,a,b,_=lac
            # rayon_lac donne la distance sur le petit axe. Sur le grand
            # axe la bande d'influence de la même isocote est plus large.
            enveloppe=max(a,b)*(1.+180./min(a,b))
            if np.any(bas>[cx+enveloppe,cz+enveloppe]) or np.any(haut<[cx-enveloppe,cz-enveloppe]):
                continue
            d=rayon_lac(q,lac)
            if genre.startswith("ile"):
                bord=np.maximum(bord,-d)
            else:
                bord=np.minimum(bord,d)
        return bord

    def sentier(self,q):
        bas,haut=q.min(axis=0),q.max(axis=0)
        d=np.full(len(q),200.)
        h=np.zeros(len(q))
        for i in SENTIERS:
            c=self.courbes[i]
            if c.ecartee(bas,haut,130.): continue
            largeur=self.atlas.voies[i]["largeur"]*.5
            delta,k=c.distance(q)
            profil=np.asarray(PROFILS[i])
            h=np.where(delta-largeur<d,np.interp(self.distances[i][k],*profil.T),h)
            d=np.minimum(d,delta-largeur)
        return d,h

    def choix(self,q,pas):
        x,z=q.T
        rive=self.eau(q)
        chemin,_=self.sentier(q)
        approche=(x+1080)**2 + (z+4140)**2
        if pas==5:
            return (abs(rive)<58.) | (chemin<23.) | (approche<110**2)
        if pas==2.5:
            return (abs(rive)<21.) | (chemin<9.) | (approche<74**2)
        if pas==1.25:
            return (abs(rive)<5.2) | (chemin<3.) | (approche<64**2)
        passe=(x>-1120)&(x< -817)&(z< -3665)
        if pas==.625:
            return (passe & (abs(rive)<6.)) | (approche<56**2)
        return (passe & (abs(rive)<1.9)) | (approche<18**2)

    def hauteurs(self,q):
        x,z = q.T
        rive = self.eau(q)
        voie,cote = self.sentier(q)
        sommet=self.atlas.hauteur(q)
        ilot=np.hypot(x+1080,z+4140)
        ville=np.maximum(abs(x-1040),abs(z+2920))
        houle=np.sin(x*.038+z*.017)*np.cos(z*.041-x*.007)
        gres=np.sin(x*.092+z*.29)*np.cos(z*.191-x*.132)
        # Rebord supérieur des canyons. Une succession de strates expose la
        # texture de la falaise, même à hauteur d'embarcation.
        plateau=np.maximum(15.,sommet)+(.74*houle+.23*gres)
        plateau=cretes(x,z,rive,plateau,voie)
        ligne=34.+7.*np.sin(.014*x+.019*z)+5.42*houle+1.6*gres
        # Le cours septentrional dessine des vires de plus en plus larges
        # au débouché du goulet et l'horizon remonte derrière elles.
        nord=anse(x,z,(-625.,-3647.),(344.,296.))
        ligne=meler(ligne,21.6+6.6*houle+3.*gres,nord)
        h=meler(plateau,np.maximum(plateau,ligne),1.-lisse(24.,117.,rive))
        h=meler(h,42.+4.7*np.sin(.087*x+.06*z)+2.36*gres,1.-lisse(51.,88.,ilot))
        gorge=1.-lisse(540.,1090.,ilot)
        pied=1.28+1.25*np.sin(.079*x+.21*z)+.44*gres
        taille=meler(11.4+3.46*houle,2.38+.85*gres,gorge)
        # Les falaises gardent leur ampleur, avec des becs et des pieds
        # en retrait. La largeur initiale de 3 m est réservée à la barque.
        eperon=.5+.334*np.sin(.028*x+.031*z)+.244*houle+.135*gres
        recul=lisse(114.,216.,ilot)*lisse(.07,.82,eperon)
        taille+=recul*(4.4+16.8*nord+6.1*lisse(580.,1050.,ilot))
        face=(rive-(.3+.67*pied)*(1.-gorge))/taille
        facette=np.clip(face,0.,1.)
        mur=.55*facette+.26*lisse(.03,.38,face)+.19*lisse(.52,.96,face)
        h=meler(1.48,h,mur)
        # Contourner un promontoire doit révéler le prochain territoire.
        exposition=np.sin(.023*x+.021*z)*.41+.36*np.cos(.017*z-.019*x)+.23*houle
        ouvert=pays(x,z)
        if np.any(ouvert>0.):
            largeur=61.+29.*exposition+4.8*gres
            bas=rives_basses(x,z,rive,largeur,houle,gres,plateau)
            h=meler(h,bas,ouvert*(1.-lisse(86.,115.,rive)))
        # La caldeira est plus haute que le lit voisin, avec des pâtures
        # accrochées en couronne et deux brèches autour du passage.
        r=np.hypot(x,z+170)
        couronne=anse(x,z,(0,-170),(319.,354.))
        h+=couronne*(11.2+4.47*houle+2.6*gres)*lisse(1.4,11.9,rive)
        # Longues volées de roche sombre à l'entrée de la brume.
        h+=anse(x,z,(1270.,2030.),(897.,719.))*(11.+4.71*houle)*lisse(.73,7.,rive)
        # Entre les îlots d'Usco, étager la corniche sans creuser de goulet.
        h+=anse(x,z,(-2230.,1610.),(734.,617.))*(12.+5.9*houle)*lisse(.94,9.,rive)
        # La forêt garde le sommet à 46 m au-dessus des eaux. Les gorges
        # de l'Ours la flanquent au nord et à l'est.
        ours=anse(x,z,(2243.,-1718.),(271.,257.))
        foret=47.+(1.71*houle+.57*gres)*lisse(16.,62.,rive)
        h=meler(h,meler(1.26,foret,lisse(-.08,7.36+1.08*gres,rive)),ours)
        # Au sud de Rovia la ligne d'eau passe sous l'ancienne adduction.
        # Des terrasses calcaires relaient les piles au-dessus de la ville.
        adduction=anse(x,z,(1030.,-2442.),(515.,266.))
        terrasse=3.+6.2*lisse(1.8,14.,rive)+10.6*lisse(15.,29.,rive)
        terrasse+=(16.4+1.11*houle)*lisse(34.,56.,rive)
        terrasse+=(12.9+2.67*houle)*lisse(62.,89.,rive)
        terrasse+=(6.5+3.46*houle+3.17*gres)*lisse(96.,148.,rive)
        h=meler(h,terrasse,adduction*lisse(-.2,.95,rive))
        h=meler(-2.28+.47*gres+.58*houle,h,lisse(-1.32,.68,rive))
        # Dans la passe d'environ 3 m, la cote 1 traverse exactement la paroi.
        h=meler(h,meler(-1.68,np.maximum(1.26,h),lisse(-.55,.09,rive)),gorge)
        # Le pavillon ouvert et la sente humide se partagent la butte.
        pente=1.-lisse(0.9,3.8,abs(x+1080-.11*np.maximum(0,z+4140)))
        haut=3.38-2.27*lisse(4.1,14.8,ilot)
        haut+=.52*(1.-pente)*lisse(4.3,9.,ilot)*(1.-lisse(10.5,15.,ilot))*(.69+.33*gres)
        h=meler(h,meler(-1.66+.11*houle,haut,1.-lisse(14.98,17.24,ilot)),1.-lisse(18.,24.,ilot))
        # Au port, ouvrir des lignes de fuite jusqu'aux montagnes étagées.
        h=meler(h,-1.92,lisse(374.,332.,ville))
        # Les plages et l'île de Yofel ont des rives basses. La banquette
        # vers le château se trouve au-dessus du ponton de la lanterne.
        r=rayon_lac(q,self.lacs[9])
        jardin=2.24+7.76*lisse(4.,76.,-r)
        jardin=meler(jardin,10.,1.-lisse(103.,142.,np.maximum(abs(x-2610),abs(z-2690))))
        h=meler(h,meler(-1.45,jardin,lisse(5.,-2.,r)),1.-lisse(10.,20.,r))
        # Creuser les deux bras d'eau qui passent sous les terrasses.
        # L'escalier central reste au sec. La base du ponton garde sa cote.
        lateral=abs(x-2610.)
        porche=lisse(11.45,17.1,lateral)*(1.-lisse(56.85,66.1,lateral))
        au_pied=lisse(126.,136.,z-2690.)*(1.-lisse(155.,164.,z-2690.))
        h=meler(h,-1.47+.173*gres,porche*au_pied)
        plage=np.hypot((x-1900)*1.6,z-2730)
        sable=1.+.063*(1896.-x)+.069*gres
        h=meler(h,np.maximum(-1.2,sable),1.-lisse(98.,156.,plage))
        # Près des bains la forêt se termine par une falaise au-delà
        # d'une langue de sable orientée nord/sud, coudée à ses extrémités.
        ouest=anse(x,z,(1815.,2730.),(144.,212.))
        trait=1896.+1.04*np.sin(z*.067)+.308*gres-x
        clair=1.+.061*trait+.074*gres
        a_pic=lisse(48.+2.171*houle,57.+2.03*gres,trait)
        dent=56.+2.72*gres+4.61*houle+3.16*np.sin(.127*x-.05*z)
        bois=2.27+.66*gres+.38*houle+1.27*lisse(9.,47.,trait)
        lisiere=meler(clair,bois,lisse(2.4+1.23*houle,7.36+3.19*gres,trait))
        h=meler(h,meler(lisiere,dent,a_pic),ouest*lisse(-2.2,.2,trait))
        fort=rayon_lac(q,self.lacs[7])
        h=meler(h,meler(-2.,21.36,lisse(.0,42.,-fort)),1.-lisse(8.,18.,fort))
        # Rampe d'abordage du fort. Les premières lattes se prolongent sur
        # l'eau et les dernières atteignent la terrasse, 20,22 m plus haut.
        rampe=1.14+20.22*np.clip((z-2810.)/76.,0.,1.)
        h=meler(h,rampe,(1.-lisse(3.2,12.,abs(x+2900)))*lisse(2808.,2816.,z)*(1.-lisse(2888.,2897.,z)))
        # Araser les dessertes de l'atlas. Ne pas faire remonter le chenal
        # sous l'amorce d'une jetée. Les pontons sont dans le lot Blender.
        h=meler(h,cote,(1.-lisse(.64,22.5,voie))*lisse(-.28,1.24,rive))
        for cx,cz,radius,y in HAMEAUX+[(-180,4510,116.,8.),(3790,790,38.,33.46),
                                      (-3870,70,43.,18.62),(2230,-1760,28.,47.)]:
            h=meler(h,y,1.-lisse(radius,radius+24.,np.hypot(x-cx,z-cz)))
        # Le promontoire du fanal s'abaisse sur une grève. L'escalier en
        # saillie est maçonné entre la grève et le socle de la tour.
        socle=(1.-lisse(38.,102.,abs(x-3790.)))*lisse(799.,821.,z)*(1.-lisse(858.,877.,z))
        seuil=839.+2.61*np.cos((x-3790.)*.108)+.776*gres
        h=meler(h,meler(33.46,-2.16,lisse(seuil-5.62,seuil+2.331,z)),socle)
        # Bande de raccord au quai de la tour et au départ vers les ours.
        h=meler(h,3.,(1.-lisse(13.,38.,abs(z+2920)))*lisse(1356.,1364.,x)*(1.-lisse(1390.,1435.,x)))
        voie=np.minimum(voie,np.maximum(abs(x+1080-.11*(z+4140))-1.02,abs(z+4132)-7.2))
        return h,rive,voie

    def tuile(self,i,j):
        bas = [i*COTE-DEMI,j*COTE-DEMI]
        tuile=Tuile(bas,COTE,[10.,5.,2.5,1.25,.625,.3125],self.choix)
        h,rive,voie=self.hauteurs(tuile.q)
        tuile.xyz[:,1]=h
        tuile.masques=np.column_stack((rive.clip(-32.,100.),voie.clip(-5.,20.)))
        if not np.all(np.isfinite(h)) or np.max(h)>91 or np.min(h)<-5:
            raise ValueError(f"Cote en défaut · {bas} · {h.min()}..{h.max()}")
        return tuile

# (x,z, hauteur réelle ou sol local, cible x,z, inclinaison verticale).
# Les points sur l'eau commencent à hauteur de barque. Un même nom est
# associé à la carte, à la mini-carte, à la visite et à la pose témoin.
POSES = {
    "seuil":(-1080,-4138.38,3.54,-1079.7,-4115,-.106),
    "arbre":(-1078.91,-4126.77,None,-1080,-4141,.258),
    "entree":(-1101,-4129,EAU,-1120,-4113,.097),
    "goulet":(-1030,-4080,EAU,-1007,-4050,.034),
    "canal-n":(-830,-3680,EAU,-715,-3663,.08),
    "quai-n":(1026,-3220,3.,1043,-3141,.04),
    "rovia":(1040,-2905,3.,1040,-2920,.122),
    "logis":(809,-3143,3.,809,-3161,.07),
    "theatre":(1271,-3147,3.,1271,-3164,.05),
    "marche":(1271,-2691,3.,1258,-2704,.056),
    "auberge":(811,-2684.25,3.,812,-2698,.19),
    "chantier":(959.1,-2696.95,1.48,963.45,-2691.97,-.21),
    "porte":(1040,-2628,EAU,1040,-2600,.089),
    "ours":(2230,-1760,None,2200,-1785,.061),
    "ouest":(-3390,-1806,None,-3390,-1820,.052),
    "virage":(-3160,-1460,EAU,-3150,-1380,.113),
    "caldeira":(0,-283,EAU,16,-180,.09),
    "embranchement":(-1180,1220,EAU,-1260,1210,.044),
    "usco":(-2035,1604,1.58,-2061,1595,.049),
    "conduit":(-520,450,EAU,-584,496,.083),
    "fort":(-2900,2897,None,-2900,2970,.164),
    "fourche":(-740,2360,EAU,-180,4510,.037),
    "basalte":(920,2040,EAU,1060,2000,.108),
    "brume":(2190,2440,EAU,2610,2690,.048),
    "plage":(1891,2730,None,2610,2670,.02),
    "yofel":(2610,2744,10.,2610,2656,.134),
    "jetee":(2610,2920,1.43,2610,2670,.042),
    "village":(-850,4145,None,-850,4160,.024),
    "port":(-236.34,4313.,1.14,-180,4402,.26),
    "tour":(-180,4398.,8.,-180,4510,.087),
    "source":(-2760,-3220,EAU,-2828,-3304,.135),
    "ermitage":(-3870,96,None,-3870,70,.087),
    "poisson":(3510,-1120,1.36,3530,-1120,.054),
    "phare":(3762,790,None,3790,790,.37),
    "pins":(-3830,1750,None,-3850,1802,.044),
}

# Modèles réellement communs avec la pépinière du premier plateau.
ARBRES = ("Hetre","Charme","Pin","Saule","Tilleul","Chene","Sapin","Peuplier","Erable","Aulne")
ROCHERS = ("Calcaire","Schiste","Galet","Granite")
FLEURS = ("Fougere","Iris","Genet","Anemone","Aster","Massettes","Fragon","Bruyere","Laiche","Pavot","Fetuque")
FLORE = ARBRES+ROCHERS+FLEURS
# Pose particulière (essence, x,z, échelle horizontale et verticale, angle, altitude).
# Le feuillu de l’îlot possède son propre tronc et ses propres ramures, dans Canopée.
ACCENTS = [
    ("Peuplier",1058.,-2941.,2.15,4.1,.41,3.),
    ("Tilleul",1020.,-2900.,3.1,3.21,2.38,3.),
    ("Tilleul",1261.,-3140.,3.65,3.5,1.6,3.),
    ("Tilleul",1297.,-3161.,4.7,4.2,2.3,3.),
    ("Saule",2590.,2745.,4.5,4.2,1.93,10.),
    ("Saule",2642.,2734.,4.6,4.2,2.57,10.),
]


def cle(x,z):
    return int((z+DEMI)//COTE)*NB+int((x+DEMI)//COTE)


def peuple(tuile, indice, accents):
    """Répartir en sous-groupes de 40 m, sur le triangle porteur exact."""
    r=np.random.default_rng(413507+indice*1783)
    q=r.uniform(0.,COTE,(401,2))+tuile.bas
    x,z=q.T
    i=tuile.tri.find_simplex(q-tuile.bas)
    sommets=tuile.faces[i]
    contact=tuile.masques[sommets]
    rive,voie=contact.min(axis=1).T
    h=tuile.appuis(q)
    dx=np.ptp(tuile.xyz[sommets,1],axis=1)
    b=np.hypot(x+1080,z+4140)
    dehors=(np.hypot(x,z)<RAYON-12)&(voie>1.82)&(h>4.)&(rive>1.24)&(b>45.)
    # Les parvis, volumes de ville et leurs accès ont leurs propres semis.
    for a,c,rayon in [(1040,-2920,457),(-180,4510,131),(-2900,2970,152),
                      (2610,2690,165),(-3870,70,43),(3790,790,56),(-3390,-1820,162),
                      (-850,4160,119),(2230,-1760,28),(-3830,1750,15)]:
        dehors &= (x-a)**2+(z-c)**2>rayon**2
    acc=dehors & (dx<10.)
    foret=(np.hypot(x-2210,z+1770)<858.)|(x<-3280.)
    # Une alternance de bois, de pelouses et de rocher nu, à deux échelles.
    bouquets=np.sin(.007*x-.009*z)+.61*np.cos(.029*z+.033*x)+.58*np.cos(.046*x-.019*z)
    densite=np.where(foret,.73,.208+.149*bouquets)+.211*(rive<26.)+.18*(voie<13.)
    semis=acc & (r.random(len(x))<densite)
    rang=np.where(foret,2+(x>0)*(-2),np.where(z>1300,2,1))
    poses=[]
    for k in np.flatnonzero(semis):
        typ=ARBRES[rang[k]] if r.random()<.58 else r.choice(("Pin","Charme","Hetre","Aulne"))
        e=r.uniform(1.87,4.91)*(1.23 if foret[k] else 1.)
        if rive[k]<33. and h[k]<9.: typ=r.choice(("Aulne","Saule","Peuplier"))
        elif bouquets[k]>.86 and z[k]>1500.: typ=r.choice(("Pin","Sapin","Chene"))
        if dx[k]>4.4: e*=.674
        poses.append((typ,x[k],z[k],e,e*r.uniform(.82,1.29),r.uniform(0,tau),h[k]-.22))
    for k in np.flatnonzero(dehors & (~semis) & (r.random(len(x))<.055+.23*(rive<32))):
        e=r.uniform(.67,2.93)
        typ="Schiste" if 1200<z[k]<2340 else "Calcaire"
        poses.append((typ,x[k],z[k],e,e*r.uniform(.52,1.84),r.uniform(0,tau),h[k]-.42*e))
    poses.extend(accents.get(indice,[]))
    if not poses:
        return [],[]
    lots={}
    libre=[(a,c) for _,a,c,_,_,_,y in poses if y is None]
    niveaux=iter(tuile.appuis(np.asarray(libre))) if libre else ()
    for typ,a,c,e,v,angle,y in poses:
        if y is None:
            y=float(next(niveaux))-(.15 if typ in ARBRES else .035)
            if y<1.035 and typ in FLEURS: continue
        ident=(int((a-tuile.bas[0])//40),int((c-tuile.bas[1])//40),FLORE.index(typ))
        co,si=cos(angle),sin(angle)
        lots.setdefault(ident,[]).append((co*e,0,-si*e,a,0,v,0,y,si*e,0,co*e,c,
                                        0.,0.,0.,v*(3.25 if typ in ARBRES else 1.)))
    donnees=[]
    adresses=[]
    for (a,c,espece),valeurs in sorted(lots.items()):
        donnees.append(np.asarray(valeurs,dtype="<f4"))
        adresses.extend([a+5*c,espece,len(valeurs)])
    return donnees,adresses


def jardins(atlas):
    """Les massifs qui rythment les accès sont indépendants du semis régional."""
    r=np.random.default_rng(40182)
    yield from ACCENTS
    for motif,x,z,w,d,a in atlas.bati:
        if motif=="arbre" and z< -2600 and x>0:
            yield r.choice(("Erable","Peuplier","Tilleul")),x,z,w*.32,d*.34,a,3.
    # La cour du château et ses quatre tours ont leurs plantations dédiées.
    r.uniform(0,tau,14)  # conserver le tirage initial du sous-bois
    # Le pied des grands arbres et les deux bords du sentier de l'île.
    for _ in range(817):
        a=r.uniform(0,tau)
        d=r.uniform(4.62,14.45)
        x,z=cos(a)*d,sin(a)*d
        if abs(x-.11*z)<1.24 and z>0: continue
        if abs(x)<4.4 and abs(z)<4.: continue
        e=r.uniform(.56,1.39)
        typ=r.choice(("Fougere","Anemone","Aster","Fragon","Fetuque","Laiche","Iris","Anemone"))
        yield typ,x-1080.,z-4140.,e,e*r.uniform(.72,1.1),a,None
    for j in range(118):
        a=r.uniform(0,tau)
        d=r.uniform(13.45,16.3)
        x,z=cos(a)*d,sin(a)*d
        if abs(x-.11*z)<2.78 and z>0: continue
        e=r.uniform(.19,1.17)
        # Au pied de la pente, le départ est oblique vers l'est. Le galet
        # et le rayon de la capsule ne doivent pas mordre sur cette ligne.
        if 1.28<x<11.396 and abs(z-15.+.091*(x-1.61))<.612+.56*e: continue
        yield "Galet",x-1080.,z-4140.,e,e*.61,a,None
    for j in range(104):
        a=r.uniform(0,tau)
        d=r.uniform(45.4,49.)
        x,z=cos(a)*d,sin(a)*d
        if z>0 and (x< -21 or 17<x<42): continue
        e=r.uniform(.83,2.61)
        yield r.choice(("Aulne","Tilleul","Charme")),x-1080.,z-4140.,e,e*.84,a,None

    # Le bois qui sépare la grève des aplombs. Les débris, les fleurs
    # et les pins sont enracinés sur les triangles finaux du terrain.
    rivage=np.random.default_rng(433590)
    for k in range(2452):
        z=rivage.uniform(2624.,2839.)
        d=rivage.uniform(4.37,47.38)
        x=1896.+1.04*sin(z*.067)-d
        if k<298 and d>6.36:
            typ=rivage.choice(("Pin","Charme","Aulne","Hetre","Sapin","Pin"))
            e=rivage.uniform(1.86,3.618)
        else:
            typ=rivage.choice(("Fougere","Aster","Fragon","Genet","Fetuque","Galet","Laiche"))
            e=rivage.uniform(.49,1.38)
        # Reculer les plus grosses pierres dans l'herbe avec leur contact.
        # Le sable offre un passage continu entre les racines et l'eau.
        if typ=="Galet":
            x=min(x,1892.25-1.189-.56*e)
        if hypot(x-1891.,z-2730.)<2.8: continue
        yield typ,x,z,e,e*rivage.uniform(.81,1.26),rivage.uniform(0,tau),None

    # Les accotements ne sont pas un ruban répété. Le pied sec, le replat
    # exposé et l'orée d'une futaie ont chacun des associations différentes.
    for i in SENTIERS:
        ligne=Courbe(atlas.voies[i]["trace"],.67).p
        normale=np.gradient(ligne,axis=0)[:,::-1]*(-1.,1.)
        normale/=np.linalg.norm(normale,axis=1)[:,None]
        for j,(p,v) in enumerate(zip(ligne,normale)):
            if np.linalg.norm(p-ligne[0])<43.: continue
            if (i==12 and p[1]>4383.) or (i==14 and p[0]<1373.): continue
            if any(np.linalg.norm(p-(x,z))<r0 for x,z,r0 in [
                    (-3390,-1820,143),(-850,4160,107),(3790,790,42),(-3870,70,42)]):
                continue
            for signe in (-1,1):
                strate=sin(j*.034+signe*3.1)+.52*cos(j*.17)+.36*cos(j*.042+signe*1.72)
                palette=(("Laiche","Anemone","Aster") if i==12 else
                         ("Fougere","Fragon","Fetuque") if i==14 else
                         ("Bruyere","Genet","Fetuque") if i==15 else
                         ("Pavot","Aster","Anemone") if i==13 else
                         ("Laiche","Iris","Genet"))
                if strate<-.34: palette=("Laiche","Fetuque")
                for k in range(2 if strate<.3 else 5):
                    a,b=p+signe*v*(atlas.voies[i]["largeur"]*.5+.17+r.exponential(1.63))+r.uniform(-.278,.278,2)
                    e=r.uniform(.48,1.52)
                    yield r.choice(palette),a,b,e,e*r.uniform(.65,1.17),r.uniform(0,tau),None
                if strate>.55 and r.random()<.14:
                    a,b=p+signe*v*r.uniform(4.1,10.6)
                    e=r.uniform(1.77,3.98)
                    yield r.choice(("Pin","Sapin") if i==15 else ("Charme","Aulne","Tilleul")),a,b,e,e*r.uniform(.83,1.21),r.uniform(0,tau),None


def carte_jeu(a,secteurs,effectifs,appuis):
    d=dict(format="aincrad.rovia/1",nom="004   ·   Les défilés de Rovia",
           centre=[0,0,0],rayon=RAYON,taille=COTE,cote=NB,secteurs=secteurs,
           stations=a.stations(POSES),poses=[],batiments=a.bati,pieces=[],lumieres=[],
           especes=FLORE,arbres=len(ARBRES),pierres=len(ROCHERS),semis=dict(effectifs),
           contour=[[round(RAYON*cos(i*tau/180),2),round(RAYON*sin(i*tau/180),2)] for i in range(180)])
    for nom in a.lieux:
        x,z,y,u,v,pente=POSES[nom]
        d["poses"].append([x,round(appuis[nom] if y is None else y,4),z,u,v,pente])
    # La place comporte quatre quais. Le passage est dévié le long du quai
    # ouest et rejoint le canal après avoir contourné le sol de transfert.
    voies=[v["trace"] for v in a.voies]
    voies[0]=[[-1080.,-4138.38],[-1079.22,-4133.4],[-1078.39,-4125.],*voies[0][2:]]
    voies[11]=[*voies[11][:264],[-2680.,2764.],[-2770.,2772.],[-2882.,2781.],
               [-2900.,2794.],[-2900.,2810.],[-2900.,2886.],[-2900.,2897.]]
    voies[12]=[*voies[12][:10],[-161.33,4385.],[-168.,4392.],[-180.,4398.]]
    voies[5]=[[1040,-3240],[1040,-2973],[1040,-2956],[1036,-2950],[1012,-2948],
              [1012,-2892],[1036,-2890],[1040,-2884],[1040,-2600]]
    voies[18]=[[732,-2920],[1004,-2920],[1012,-2928],[1012,-2948],
               [1068,-2948],[1068,-2928],[1076,-2920],[1348,-2920]]
    voies[19]=[[1040,-2948],*voies[19][3:-3],[1040,-2948]]
    d["voies"]=voies
    d["axe"]=sum((voies[k][:-1] for k in (0,1,4,5,6)),[])+voies[12]
    d["annexes"]=[v["trace"] for v in a.traces["rues"]]
    d["largeurs"]=[v["largeur"] for v in a.voies]
    d["modes"]=[v["mode"] for v in a.voies]
    d["pontons"]=[p["trace"] for p in a.traces["ponts"]]
    d["passerelles"]=[v["trace"] for v in a.traces["rues"] if v["mode"]=="passerelle"]
    d["canaux"]=[v[1] for v in a.traces["rivieres"]]
    d["lacs"]=a.traces["lacs"]
    d["longueur"]=round(np.linalg.norm(np.diff(d["axe"],axis=0),axis=1).sum(),2)
    completer(d)
    return d


def fabriquer(cible):
    rives=Rives()
    a=rives.atlas
    # Détecter un repère doublé ou un raccord manquant avant la construction
    # coûteuse des tuiles. Les appuis réels remplacent ces valeurs à la fin.
    carte_jeu(a,{},Counter(),dict.fromkeys(POSES,1.))
    secteurs={}
    effectifs=Counter()
    appuis={}
    accents={}
    for pose in jardins(a):
        accents.setdefault(cle(*pose[1:3]),[]).append(pose)
    bords={}
    with (cible/"rovia.bin").open("wb") as f:
        f.write(struct.pack("<4sIII",b"RV04",COTE,NB,RAYON))
        for j in range(NB):
            for i in range(NB):
                if hypot((i+.5)*COTE-DEMI,(j+.5)*COTE-DEMI)>RAYON+COTE*.708: continue
                indice=j*NB+i
                t=rives.tuile(i,j)
                verifier_joint(t,COTE,i,j,bords)
                for nom,(x,z,y,*_) in POSES.items():
                    if indice==cle(x,z):
                        appuis[nom]=float(t.appuis(np.array([[x,z]]))[0])
                donnees,poses=peuple(t,indice,accents)
                adresse=t.ecrire(f,t.masques,donnees)
                secteurs[str(indice)]=adresse+[bool(t.xyz[:,1].min()<EAU+.1),poses]
                for k in range(0,len(poses),3):
                    effectifs[FLORE[poses[k+1]]]+=poses[k+2]
            if j%5==4: print(j+1,"rangées",f.tell(),"octets",flush=True)
    sans_normales=cible/"terrain.tmp"
    (cible/"rovia.bin").replace(sans_normales)
    lisser(sans_normales,cible/"rovia.bin",secteurs)
    sans_normales.unlink()
    plan=carte_jeu(a,secteurs,effectifs,appuis)
    (cible/"rovia.json").write_text(json.dumps(plan,separators=(",",":"),ensure_ascii=False)+"\n",
                                    encoding="utf-8",newline="\n")
    print(len(secteurs),"secteurs",sum(effectifs.values()),"poses",plan["longueur"],"m")
    print("Sols", {k:round(v,2) for k,v in appuis.items()})


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifier",action="store_true")
    args=parser.parse_args()
    base=ROOT/"jeu/monde"
    with tempfile.TemporaryDirectory() as dossier:
        cible=Path(dossier)
        fabriquer(cible)
        for fichier in cible.iterdir():
            sortie=base/fichier.name
            if args.verifier:
                if sortie.read_bytes()!=fichier.read_bytes():
                    raise ValueError(f"{sortie.name} à régénérer")
            else:
                fichier.replace(sortie)


if __name__=="__main__":
    main()
