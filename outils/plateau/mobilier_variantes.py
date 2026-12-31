"""Bibliothèque paramétrique de mobilier métrique pour les recettes d'intérieur.
Les familles sont des objets neutres, sans adresse ou géométrie d'un lieu.
Les couleurs n'entrent jamais dans la signature structurale. Pas d'asset externe.
Le module importe les primitives Blender/Aincrad seulement lors de la fabrication.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict, replace
from hashlib import sha256
import json
from math import cos, sin, tau, pi, isfinite
import re


VARIANTES={
    "rangement":("etagere","commode","coffre"),
    "table":("treteaux","pied_central","etabli"),
    "banc":("dossier","coffre_siege","treteaux_banc"),
    "lit":("montants","alcove","baldaquin"),
}

# Largeur, profondeur et hauteur hors tout, limites métriques pour ne pas générer
# un meuble miniature ou irréaliste simplement parce que la graine le permet.
LIMITES={
    "etagere":((.78,3.8),(.32,1.15),(1.2,2.95)),
    "commode":((.76,3.3),(.37,1.13),(.67,1.80)),
    "coffre":((.68,2.6),(.37,1.12),(.42,1.12)),
    "treteaux":((.81,4.2),(.48,2.0),(.62,1.12)),
    "pied_central":((.65,2.3),(.58,2.1),(.62,1.12)),
    "etabli":((1.10,4.0),(.55,1.75),(.72,1.18)),
    "dossier":((.85,3.3),(.43,1.05),(.86,1.42)),
    "coffre_siege":((.78,2.8),(.40,.98),(.42,.72)),
    "treteaux_banc":((.85,3.3),(.35,.82),(.42,.68)),
    "montants":((.88,2.35),(1.83,2.68),(.88,1.75)),
    "alcove":((.88,2.35),(1.83,2.68),(1.02,1.72)),
    "baldaquin":((.88,2.35),(1.83,2.68),(1.98,2.92)),
}


@dataclass(frozen=True)
class Palette:
    ossature:str="91684a"
    panneau:str="bd976d"
    sombre:str="5b4030"
    metal:str="b79456"
    tissu:str="756a83"
    contraste:str="e0cba6"

    def __post_init__(self):
        for valeur in asdict(self).values():
            if not isinstance(valeur,str) or not re.fullmatch(r"[a-fA-F0-9]{6}",valeur):
                raise ValueError("Teinte sRGB hex de six caractères attendue")


@dataclass(frozen=True)
class Meuble:
    famille:str
    variante:str
    largeur:float
    profondeur:float
    hauteur:float
    graine:int
    palette:Palette=Palette()

    def __post_init__(self):
        if self.famille not in VARIANTES or self.variante not in VARIANTES[self.famille]:
            raise ValueError("Famille/structure de meuble inconnue")
        if type(self.graine) is not int or not isinstance(self.palette,Palette):
            raise ValueError("Graine entière et Palette requises")
        for nom,v,lim in zip(("largeur","profondeur","hauteur"),(self.largeur,self.profondeur,self.hauteur),LIMITES[self.variante]):
            if type(v) not in (int,float) or not isfinite(v) or not lim[0]<=v<=lim[1]:
                raise ValueError(f"{nom} en dehors du gabarit métrique {lim}")
        if self.variante=="pied_central" and min(self.largeur,self.profondeur)/max(self.largeur,self.profondeur)<.50:
            raise ValueError("Plateau à pied central trop allongé")


def choisir(famille,largeur,profondeur,hauteur,graine,palette=Palette()):
    """Sélection déterministe parmi les structures compatibles avec les cotes.
    La même demande reproduit la même variante ; les choix sont traçables."""
    admissibles=[]
    if famille not in VARIANTES:raise ValueError("Famille inconnue")
    for v in VARIANTES[famille]:
        try:admissibles.append(Meuble(famille,v,largeur,profondeur,hauteur,graine,palette))
        except ValueError:pass
    if not admissibles:raise ValueError("Aucune structure admissible pour ces cotes")
    b=sha256(f"{famille}:{graine}:choix".encode()).digest()
    return admissibles[int.from_bytes(b[:4],"big")%len(admissibles)]


def structure(s):
    """Paramètres adimensionnels utiles à la silhouette ou aux assemblages, pas à la patine.
    Les rapports changent aussi entre deux graines d'une même structure."""
    b=sha256(f"{s.famille}:{s.variante}:{s.graine}".encode()).digest()
    q=lambda i: int.from_bytes(b[i:i+2],"big")/65535.
    return dict(famille=s.famille,variante=s.variante,
                n=3+b[0]%4, colonnes=2+b[1]%3,
                raidisseur=round(.25+.21*q(2),5),
                biais=round(.022+.065*q(4),5),
                section=round(.034+.028*q(6),5),
                pan=2+b[8]%3,
                rapport=round(.31+.21*q(11),5))


def _digest(obj):
    return sha256(json.dumps(obj,sort_keys=True,ensure_ascii=True,separators=(",",":")).encode()).hexdigest()


ACTIFS={
    "etagere":("n","biais","section"), "commode":("n","colonnes","section","rapport"),
    "coffre":("colonnes","raidisseur","section"),
    "treteaux":("raidisseur","biais","section"), "pied_central":("pan","biais","section"),
    "etabli":("raidisseur","colonnes","section"), "dossier":("rapport","raidisseur","n","section"),
    "coffre_siege":("colonnes","raidisseur","section"), "treteaux_banc":("raidisseur","biais","section"),
    "montants":("n","section","rapport"), "alcove":("n","section","rapport"),
    "baldaquin":("n","section","rapport"),
}


def structure_active(s):
    q=structure(s)
    return {k:q[k] for k in ("famille","variante",*ACTIFS[s.variante])}


def signature_structure(s):
    """Témoin indépendant de la couleur et de l'échelle absolue : paramètres géométriques actifs.
    Ce n'est pas une preuve de différence visuelle ; comparer aussi les triangles réels."""
    return _digest(structure_active(s))

def signature_modele(s):
    """Inclure les dimensions et couleurs pour le nom de série réellement instancié."""
    return _digest({"dimensions":[float(s.largeur),float(s.profondeur),float(s.hauteur)],"palette":{k:v.lower() for k,v in asdict(s.palette).items()},"structure":structure_active(s)})


def emprise(s,x,z,angle=0.,marge=0.):
    """Rectangle englobant orthogonal, conservateur pour les poses obliques."""
    if any(not isfinite(v) for v in (x,z,angle,marge)) or marge<0:
        raise ValueError("Pose métrique finie attendue")
    c,a=abs(cos(angle)),abs(sin(angle))
    return (x,z,s.largeur*c+s.profondeur*a+2*marge,s.largeur*a+s.profondeur*c+2*marge)


def separe(a,b):
    """Pas de recouvrement des boîtes, comparaison conservatrice en plan."""
    return abs(a[0]-b[0])>=(a[2]+b[2])/2 or abs(a[1]-b[1])>=(a[3]+b[3])/2


def placer(d,s,x,z,y=0.,angle=0.):
    """Pose un modèle de série natif Interieur et son appui conservateur.
    Les modèles exacts identiques partagent les données ; deux signatures différentes
    ne peuvent pas se faire passer pour le même maillage. Le nom est ASCII stable."""
    if not isfinite(y):raise ValueError("Altitude invalide")
    sig=signature_modele(s)
    nom="MV"+sig[:20]
    registre=getattr(d,"_variantes_mobilier",{})
    if nom in registre and registre[nom]!=sig:raise ValueError("Collision de nom de série")
    d.serie(nom,(x,y,z),angle,fabriquer,s)
    registre[nom]=sig
    d._variantes_mobilier=registre
    xx,zz,w,p=emprise(s,x,z,angle)
    d.bloc((xx,y+s.hauteur*.5,zz),(w,s.hauteur,p))
    return "Serie"+nom+"_0",emprise(s,x,z,angle)


def fabriquer(m,s):
    """Façonnage d'un meuble local, axe y vertical, sol y=0, avant vers +z.
    L'export et les vérifications de GLB sont ceux de la recette appelante."""
    from maillage import BOIS,LAITON,ÉTOFFE,FER,PLEIN,melange
    w,p,h=s.largeur,s.profondeur,s.hauteur
    a=s.palette;q=structure(s)
    t=min(w,p)*q["section"]
    t=max(.026,min(.105,t))
    bevel=max(.008,t*.28)
    def box(x,y,z,l,e,d,c,mat=BOIS):
        if min(l,e,d)<=.003:raise ValueError("Pièce trop fine")
        m.taille_douce((x,y,z),(l,e,d),c,mat,coupe=min(bevel,l*.19,e*.19,d*.19))
    def cadre_xy(x,y,z,L,H,c,ep=None):
        ep=ep or t*.65
        for sign in (-1,1):
            box(x+sign*(L-ep)*.5,y,z,ep,H,ep,c)
            box(x,y+sign*(H-ep)*.5,z,L-2*ep,ep,ep,c)
    def tenon(x,y,z,r=None):
        r=r or t*.22
        m.disque(x,y,z,r,a.metal,LAITON,8,min(t*.18,.015))
    def profil_pied(x,z,bas,haut,ray):
        # Pied tourné avec doucine et bague, appui exact à bas.
        m.fut((x,bas,z),(x,bas+(haut-bas)*.16,z),ray,ray*.91,a.sombre,BOIS,10)
        m.fut((x,bas+(haut-bas)*.16,z),(x,bas+(haut-bas)*.45,z),ray*.91,ray*.61,a.ossature,BOIS,10)
        m.fut((x,bas+(haut-bas)*.45,z),(x,bas+(haut-bas)*.83,z),ray*.61,ray*.43,a.panneau,BOIS,10)
        m.fut((x,bas+(haut-bas)*.83,z),(x,haut,z),ray*.43,ray*.78,a.ossature,BOIS,10)
    def dessus_polygonal(y,ep,pan):
        # Plateau elliptique à pans, réel changement du contour.
        n=8+4*pan
        ring=[(w*.5*cos(tau*i/n),p*.5*sin(tau*i/n)) for i in range(n)]
        haut=[(x,y,z) for x,z in ring];bas=[(x,y-ep,z) for x,z in ring]
        m.face(haut[::-1],a.panneau,BOIS);m.face(bas,a.sombre,BOIS)
        for i in range(n):
            j=(i+1)%n;m.face([bas[i],bas[j],haut[j],haut[i]],a.ossature,BOIS)
    def corps_coffre(haut,base=0.,siege=False):
        # Caisson à ossature, panneaux évidés, charnières et vrai séparateur.
        l=w-2*t;d=p-2*t
        ep=min(.10,haut*.12);foot=min(.083,haut*.13)
        for sgn in (-1,1):
            for dz in (-1,1):
                box(sgn*(w*.5-1.3*t),base+foot*.5,dz*(p*.5-1.3*t),2*t,foot,2*t,a.sombre)
        b0=base+foot;haut_corps=haut-foot-ep
        box(0,b0+haut_corps*.5,0,w-2*t,haut_corps,d,a.panneau)
        for sgn in (-1,1):
            box(sgn*(w*.5-t*.75),b0+haut_corps*.5,0,1.5*t,haut_corps,p-2*t,a.ossature)
        z=p*.5-1.12*t
        for i in range(q["colonnes"]):
            cw=w/q["colonnes"]-1.6*t;x=(i-(q["colonnes"]-1)/2)*w/q["colonnes"]
            cadre_xy(x,b0+haut_corps*.49,z,cw,haut_corps*.73,a.sombre)
            box(x,b0+haut_corps*.48,z+.18*t,cw*.61,haut_corps*.39,.56*t,a.panneau)
            tenon(x,b0+haut_corps*.48,z+.65*t)
        box(0,base+haut-ep*.5,0,w,ep,p,a.ossature)
        # Deux ferrures de face en vrai volume, rabattues sur le couvercle.
        for sgn in (-1,1):
            x=sgn*w*q["raidisseur"]
            box(x,base+haut-ep-1.1*t,p*.5-.38*t,.76*t,2.0*t,.55*t,a.metal,LAITON)
            tenon(x,base+haut-ep-t,p*.5-.24*t)
            if not siege:box(x,base+haut-.2*t,-p*.37,.85*t,.38*t,p*.18,a.metal,LAITON)

    if s.variante=="etagere":
        # Deux montants latéraux et séparateurs alternés ; suivant la graine, 3-6 rayons.
        feet=min(.10,h*.08)
        for sgn in (-1,1):
            for sz in (-1,1):
                profil_pied(sgn*(w*.5-t),sz*(p*.5-t),0,h*.93, t*.76)
            box(sgn*(w*.5-t*.5),h*.51,-p*.32,t,h*.91,t,a.ossature)
        for i in range(q["n"]-1):
            y=feet+(h-feet-t)*(i/(q["n"]-1))
            box(0,y+t*.5,0,w-2*t,t,p,a.panneau)
            box(0,y+t*.66,-p*.5+t*.5,w-2*t,t*.38,t,a.sombre)
            for x in (-w*.5+t,w*.5-t):tenon(x,y+t*.5,p*.5-t*.23)
            if i<q["n"]-1:
                k=1 if i%2 else -1
                x=k*w*q["biais"]*2.7
                intervalle=(h-feet-t)/(q["n"]-1)
                box(x,y+t+intervalle*.5-t*.5,-p*.32,t,intervalle-t,p*.20,a.ossature)
        box(0,h-t*.5,0,w,t,p,a.ossature)
        # Entretoise arrière diagonale, silhouettes ouvertes.
        for sgn in (-1,1):m.poutre((sgn*(w*.5-t),feet,-p*.5+t*.7),(-sgn*(w*.5-t),h-t,-p*.5+t*.7),t*.72,a.sombre,BOIS)
    elif s.variante=="commode":
        bas=h*.13
        for sgn in (-1,1):
            for sz in (-1,1):profil_pied(sgn*(w*.5-1.4*t),sz*(p*.5-1.4*t),0,bas,t*.94)
        box(0,bas+t*.5,0,w-2*t,t,p-2*t,a.panneau)
        box(0,h-t*.5,0,w,t,p,a.ossature)
        box(0,(bas+h)/2,-p*.5+t*.5,w-2*t,h-bas-2*t,t,a.sombre)
        for sgn in (-1,1):box(sgn*(w*.5-t), (bas+h)/2,0,2*t,h-bas-2*t,p-2*t,a.ossature)
        rangs=q["n"]-1;cells=q["colonnes"]
        hh=(h-bas-2*t)/rangs;ww=(w-4*t)/cells
        for j in range(rangs):
            for i in range(cells):
                x=(i-(cells-1)/2)*ww
                y=bas+t+(j+.5)*hh
                z=p*.5-1.05*t
                box(x,y,z,ww-.19*t,hh-.18*t,t*.76,a.panneau)
                cadre_xy(x,y,z+t*.30,ww*(.56+.29*q["rapport"]),hh*(.50+.32*q["rapport"]),a.ossature,t*.30)
                m.boule((x,y,z+.80*t),(.32*t,.25*t,.23*t),a.metal,LAITON,10,5)
    elif s.variante=="coffre":
        corps_coffre(h)
    elif s.variante in ("treteaux","treteaux_banc"):
        # A-tréteaux latéraux, traverses droites et appuis inclinés.
        ep=min(.14,h*.17);seat=h-ep
        for sgn in (-1,1):
            x=sgn*w*q["raidisseur"]
            for sz in (-1,1):
                z=sz*p*.39
                m.poutre((x,0.5*t,z),(x*(1-q["biais"]),seat-.4*t,sz*p*.21),t*1.25,a.ossature,BOIS)
                box(x,t*.5,z,1.48*t,t,1.55*t,a.sombre)
            box(x,seat*.36,0,t*1.25,t*.91,p*.7,a.panneau)
        box(0,seat*.36,0,2*w*q["raidisseur"],t*1.16,t*1.36,a.sombre)
        box(0,h-ep*.5,0,w,ep,p,a.panneau)
        # Petites chevilles de tenons à l'avant du plateau.
        for x in (-w*q["raidisseur"],w*q["raidisseur"]):tenon(x,h-ep*.5,p*.5-.015)
    elif s.variante=="pied_central":
        ep=min(.13,h*.16);seat=h-ep
        # Pied polygonal tourné, base à quatre ou trois rayons.
        rayon=min(p,w)*.16
        profil_pied(0,0,0,seat,rayon)
        for i in range(q["pan"]+1):
            ang=tau*i/(q["pan"]+1)
            end=(w*.35*cos(ang),t*.90,p*.35*sin(ang))
            m.poutre((0,h*q["biais"]*2,0),end,t*1.75,a.sombre,BOIS)
            box(end[0],t*.45,end[2],t*2,t*.9,t*1.7,a.ossature)
        dessus_polygonal(h,ep,q["pan"])
        # Encadrement sous plateau, chanfrein visible à hauteur de table.
        m.couronne(0,seat-t*.50,0,rayon*1.17,t,a.metal,LAITON,20)
    elif s.variante=="etabli":
        ep=min(.17,h*.21);base=h-ep
        for sx in (-1,1):
            for sz in (-1,1):
                x=sx*w*q["raidisseur"];z=sz*p*.35
                box(x,base*.5,z,t*1.65,base,t*1.65,a.ossature)
                tenon(x,base*.72,z+t*.84)
            box(sx*w*q["raidisseur"],base*.30,0,t*1.55,t,p*.7,a.sombre)
        box(0,base*.31,0,w*.71,t*1.2,p*.51,a.panneau)
        for j in range(q["colonnes"]):
            x=(j-(q["colonnes"]-1)/2)*w*.67/q["colonnes"]
            cw=w*.67/q["colonnes"]-.5*t
            box(x,base*.77,p*.5-1.42*t,cw,base*.18,t*1.14,a.sombre)
            m.boule((x,base*.77,p*.5-.70*t),(.30*t,.22*t,.24*t),a.metal,LAITON,10,5)
        box(0,h-ep*.5,0,w,ep,p,a.panneau)
    elif s.variante=="dossier":
        seat=max(.39,min(.50,h*q["rapport"]*1.2))
        ep=min(.13,seat*.25)
        for sx in (-1,1):
            for sz in (-1,1):
                profil_pied(sx*w*q["raidisseur"],sz*p*.34,0,seat-ep,t*.75)
            box(sx*w*q["raidisseur"],seat*.44,0,t*1.12,t*.70,p*.67,a.sombre)
        box(0,seat-ep*.5,p*.05,w,ep,p*.89,a.panneau)
        for sx in (-1,1):
            box(sx*(w*.5-t*.55),(h+seat)/2,-p*.5+t*.65,1.1*t,h-seat,t*1.25,a.ossature)
        for i in range(q["n"]+1):
            x=(i-q["n"]/2)*(w-3*t)/q["n"]
            z=-p*.5+t
            m.poutre((x,seat,z),(x,h-.04,z+.05*p),t*.70,a.panneau,BOIS)
        box(0,h-t*.5,-p*.5+t*.85,w,t,min(p*.13,1.5*t),a.sombre)
    elif s.variante=="coffre_siege":
        coussin=h*.13
        corps_coffre(h-coussin,siege=True)
        for j in range(q["colonnes"]):
            x=(j-(q["colonnes"]-1)/2)*(w-2*t)/q["colonnes"]
            box(x,h-coussin*.5,0,(w-2*t)/q["colonnes"]-.4*t,coussin,p-2*t,a.tissu,ÉTOFFE)
    elif s.famille=="lit":
        # Cadre de lit, matelas et couverture à coutures. Les lits se distinguent
        # ensuite par montants, alcôve latérale ou baldaquin à quatre poteaux.
        haut_lit=min(.51,h*.39);ep=min(.12,haut_lit*.23)
        for sx in (-1,1):
            for sz in (-1,1):
                x=sx*(w*.5-t);z=sz*(p*.5-t)
                if s.variante=="baldaquin":
                    box(x,(h-t)*.5,z,1.42*t,h-t,1.42*t,a.ossature)
                    for f in (.08,.26,.88):box(x,h*f,z,1.67*t,.74*t,1.67*t,a.sombre)
                else:profil_pied(x,z,0,haut_lit-ep,t*.85)
            box(sx*(w*.5-t*.65),haut_lit-ep*.65,0,1.3*t,ep,p-2*t,a.ossature)
        for sz in (-1,1):box(0,haut_lit-ep*.65,sz*(p*.5-t*.65),w,ep,1.3*t,a.sombre)
        mat_h=min(.21,h*.18)
        box(0,haut_lit+mat_h*.5,0,w-2*t,mat_h,p-2*t,a.contraste,ÉTOFFE)
        couvert=min(.11,h*.09)
        box(0,haut_lit+mat_h+couvert*.5,p*.12,w-1.8*t,couvert,p*(.50+.33*q["rapport"]),a.tissu,ÉTOFFE)
        for i in range(q["n"]+2):
            z=-p*.13+i*(p*.48)/(q["n"]+1)
            j=haut_lit+mat_h+couvert-.002
            m.courbe([(-w*.5+1.4*t,j,z),(-w*.24,j+.009,z+.012),(0,j+.013,z+.017),(w*.24,j+.009,z+.012),(w*.5-1.4*t,j,z)],.006,a.contraste,ÉTOFFE,5)
        pillow=min(.125,h*.09)
        n_p=1 if w<1.28 else 2
        for j in range(n_p):
            x=(j-(n_p-1)/2)*w*.43
            box(x,haut_lit+mat_h+pillow*.5,-p*.34,w*.78/n_p,pillow,p*.22,a.contraste,ÉTOFFE)
        if s.variante=="montants":
            z=-p*.5+t*.65
            for sx in (-1,1):box(sx*(w*.5-t*.72),(h+haut_lit-t)/2,z,1.4*t,h-haut_lit-t,1.4*t,a.ossature)
            box(0,h-t*.5,z,w,t,1.4*t,a.sombre)
            for j in range(q["n"]):
                x=(j-(q["n"]-1)/2)*(w-3*t)/q["n"]
                box(x,(h+haut_lit)/2,z,.79*t,h-haut_lit-t,t,a.panneau)
        elif s.variante=="alcove":
            # Panneaux pleins latéraux et dossier continu côté long, banquette-lit.
            z=-p*.5+.7*t
            box(0,(h+haut_lit)*.5,z,w,h-haut_lit,1.4*t,a.panneau)
            for z0,d0 in [(-p*.27+.7*t,p*.46-1.4*t)]:
                box(-w*.5+.7*t,(h+haut_lit)*.5,z0,1.4*t,h-haut_lit,d0,a.ossature)
            for j in range(q["n"]):
                x=(j-(q["n"]-1)/2)*(w-3*t)/q["n"]
                cadre_xy(x,(h+haut_lit)/2,z+t*.82,(w-3*t)/q["n"]-.5*t,h-haut_lit-1.4*t,a.sombre,t*.45)
        else:
            # Traverse haute, deux lambrequins et rideaux biseautés restant dans l'emprise.
            for sx in (-1,1):
                box(sx*(w*.5-t),h-t*.5,0,1.4*t,t,p,a.ossature)
                for sz in (-1,1):
                    x=sx*(w*.5-1.9*t);z=sz*(p*.5-1.9*t)
                    hrideau=h*q["rapport"]
                    for j in range(q["n"]):
                        zz=z-sz*j*p*.035
                        box(x,h-.16-hrideau*.5,zz,t*.80,hrideau,p*.031,a.tissu,ÉTOFFE)
            for sz in (-1,1):
                box(0,h-t*.5,sz*(p*.5-t),w-3.4*t,t,1.4*t,a.ossature)
                for j in range(q["n"]+1):
                    x=(j-q["n"]/2)*(w-3*t)/(q["n"]+1)
                    box(x,h-.13,sz*(p*.5-1.4*t),(w-3*t)/(q["n"]+1)*.92,.17,1.2*t,a.tissu,ÉTOFFE)
    else:
        raise ValueError("Structure non implémentée")
    return m
