"""Fabrication originale des métiers d'Aincrad, catalogue sémantique versionné.
Primitives, meubles, compositions et appuis déterministes. Aucune adresse réservée ici.
"""
from pathlib import Path
import sys, os, json
from interieurs_001_batch_tronc import *
import interieurs_001_batch_tronc as T
"""Catalogue d'atelier : profils originaux, paramètres sémantiques non canoniques.
Ce fichier est un fragment de source pour fusion textuelle dans chaque recette.
Aucune instance ni adresse ici. Les styles structurent formes, usages et procédés.
"""
from profils import tour
from maillage import FRUIT
from random import Random

# nom, forme de poste, produits dédiés, couleurs (bois, clair, accent, matière, mur, sol), variantes
CATALOGUE=(
 ("Poterie des anses","wheel","vase",("63442f","bf8c58","72846b","b87b4e","d6c6ab","9d9480")),
 ("Verrerie du matin","glass","flask",("464d49","c4ae80","497e82","94bbb0","d3d9ce","8f9b9a")),
 ("Parfums du seuil","perfume","bottle",("624337","d4b68c","895876","bcaa7f","e3d3cc","aa9283")),
 ("Métier aux fils d'orage","loom","cloth",("423c4d","b8a483","52738a","7f9cad","d6d4df","9d929c")),
 ("Teintures des bruyères","dye","roll",("624832","b9a07c","795776","9a727e","dfd2c4","b19b7d")),
 ("Broderies des feuilles","embroidery","hoop",("775c42","dfc6a2","6b866c","c9a96f","e2dcc8","b2a793")),
 ("Menuiserie du chêne","joinery","box",("4f3e2e","bf9467","8a7c44","9d7351","e0d0b1","a29173")),
 ("Lutherie des sources","lute","lute",("643e37","c9a376","485e65","917157","ddcabe","a89b81")),
 ("Tonnellerie des cercles","cooper","barrel",("524332","bb9361","536c5a","a38559","d9d3bc","8f8c70")),
 ("Lettres du crépuscule","press","paper",("504039","b8a27b","6a745c","d2c6a7","dedacd","9c9284")),
 ("Reliures des marées","book","book",("4b3b38","ccad82","466d75","8e715a","d6d8d1","969583")),
 ("Cartes des collines","map","scroll",("4f4b39","d1b680","5d7b6c","d2c8a9","dbe4c8","a7a48b")),
 ("Fournil des épis dorés","oven","bread",("694533","c28f56","9c6852","c18b48","e4d3b0","b0987a")),
 ("Tourtes des journées","pastry","pie",("765042","e0b890","8c655b","c39f68","f0deca","c2a997")),
 ("Affinage des vallons","cheese","cheese",("5b5140","d0b68a","78875e","e3ca83","e1dcc1","a4a78c")),
 ("Dinanderie des chaudrons","smith","pan",("3f3d37","a88d6f","a65f3f","bd783f","c5b6a2","7a7970")),
 ("Étamage des gobelets","tin","cup",("505651","c0a885","607982","a4b3b2","d5dbd2","969c96")),
 ("Orfèvrerie des astres","jewel","ring",("443d49","ad9070","76618b","c6b577","d4cbd7","9c8b9b")),
 ("Vannerie des saules","basket","basket",("655239","c6ab79","6a7d56","b69557","dfdbc2","a5a58a")),
 ("Cordages du levant","rope","coil",("554b37","b5a078","7e6651","bdad79","ded8bf","9f997c")),
 ("Brosserie des sentiers","brush","brush",("5e4836","c5ab82","60767a","bfa176","d8dcd3","9eaaa2")),
 ("Rouages du clocher","clock","clock",("3c4647","b9a179","546875","bb985d","cbd2d0","8c9898")),
 ("Jouets des lucioles","toy","toy",("72423b","d1a26d","527d77","cb8350","e4dac6","ac9a84")),
 ("Cadres du vieux port","frame","frame",("514135","c4a372","49756e","ac8459","e0d9c7","a79b83")),
 ("Fleurs de la rosée","flower","flowers",("624e3b","bda987","6e8e78","b98b9c","d9e3ce","98ab91")),
 ("Herbes de la colline","herb","herbs",("554736","bc9f74","56795d","9caa72","d9ddc9","9f9e84")),
 ("Épices des voyages","spice","spice",("604236","d3ab6d","a27344","b66a40","ebd8b7","b5a083")),
 ("Sellerie des longs chemins","saddle","saddle",("4b3e31","ab855b","725e48","8a5c43","d7c8b2","9c917b")),
 ("Souliers des chemins","shoe","shoe",("4c403a","c39e72","647b83","8d6048","d0d6d0","9da7a1")),
 ("Sacs des quatre vents","bag","bag",("5a443a","c8a77c","926b5a","aa8053","e2d4bf","ac9b80")),
 ("Vergers des clochers","fruit","fruit",("58432d","c09a67","75864d","b7a05f","e3d8b8","a8a78a")),
 ("Fruits secs du passage","preserve","fruitdry",("5d4031","d1aa79","937149","b46e48","e4ccb0","b0987c")),
 ("Grès des petits feux","glaze","vase",("423f3b","b3a78a","627d75","9cb6a4","d6dfd0","939c87")),
 ("Épices des vergers","spice","spice",("604b35","cfb88c","697b4f","ca9f52","dfd8bf","a3a088")),
)

def local_anneau(m,y,ro,ri,h,col,mat=LAITON,n=24):
    """Anneau réellement creux, jamais couronne bouchée."""
    tour(m,(0,0,0),[(y,ro),(y+h,ro),(y+h,ri),(y,ri),(y,ro)],col,mat,n,boucher=False)

def boite(m,x,y,z,w,h,p,col,mat=BOIS,c=.023):
    m.taille_douce((x,y+h/2,z),(w,h,p),col,mat,coupe=min(c,w/4,h/4,p/4))

def traverse(m,a,b,s,col,mat=BOIS):
    m.poutre(a,b,s,col,mat)

def shell_vase(m,r,h,col,mat=ÉMAIL,style=0):
    """Base posée, ventre, col, retour intérieur, fond bouché."""
    b=.63*r; lip=r*(.48+.055*(style%4))
    prof=[(0,b),(.045*h,.78*r),(.35*h,r),(.69*h,.86*r),(.91*h,lip),(h,lip*.98),
          (h,lip*.82),(.91*h,lip*.78),(.68*h,.77*r),(.36*h,.86*r),(.09*h,.57*r)]
    tour(m,(0,0,0),prof,col,mat,20+4*(style%3),boucher=True,nuance=.025)
    if style%3==0:
        local_anneau(m,.29*h,r*1.005,r*.95,.018,ACC,mat,24)
    if style%2:
        m.courbe([(lip*.95,.96*h,0),(r*1.20,.85*h,0),(r*1.24,.66*h,0),(r*.85,.48*h,0)],.045*r+0.006,col,mat,7)

def livre(m,w,p,h,col,variant=0):
    # Couvertures et tranche en retrait, dos arrondi ; aucun texte protégé.
    boite(m,0,0,0,w,.018,p,col,BOIS,.005)
    boite(m,0,.017,0,w*.96,h-.034,p*.92,CL,ÉTOFFE,.007)
    boite(m,0,h-.018,0,w,.018,p,col,BOIS,.005)
    m.fut((-w*.48,.018,-p*.43),(-w*.48,.018,p*.43),.013,.013,DK,ÉTOFFE,10)
    if variant%2:
        for zz in (-p*.26,p*.26):
            boite(m,0,h-.002,zz,w*.90,.006,.012,ACC,LAITON,.002)

def ouvrage(m,kind,i=0,mode=0):
    """Produits d'étal (0 <= y, tailles variations locales et géométrie distincte par métier)."""
    t=(i+mode*3)%5; col=(ACC,MAT,CL)[(i+mode)%3]
    if kind in ("vase","flask","bottle","cup"):
        r=(.115+.014*t) if kind in ("flask","bottle","cup") else .15+.018*t
        h=(.19+.04*t if kind=="cup" else .25+.06*t)
        if kind=="cup":shell_vase(m,r,h,col,ÉMAIL,2+i)
        elif kind=="flask":shell_vase(m,r,h,col,ÉMAIL,1+i)
        elif kind=="bottle":
            tour(m,(0,0,0),[(0,r*.85),(.025,r),(.59*h,r),(.72*h,r*.51),(h,r*.42),(h,r*.32),(.68*h,r*.42),(.05*h,r*.74)],col,ÉMAIL,20,boucher=True)
            m.fut((0,h-.001,0),(0,h+.033,0),r*.42,r*.37,DK,BOIS,14)
        else:shell_vase(m,r,h,col,GRÈS,i)
    elif kind in ("cloth","roll","paper"):
        if kind=="roll":
            r=.055+t*.009; p=.40+t*.03
            m.fut((-p/2,r,0),(p/2,r,0),r,r,col,ÉTOFFE,18)
            m.fut((-p/2-.009,r,0),(p/2+.009,r,0),r*.29,r*.29,CL,BOIS,12)
        else:
            for j in range(3+(t%3)):
                boite(m,0,j*.025,0,.31+.025*t,.025,.32-t*.017,(col,CL)[j%2],ÉTOFFE,.008)
    elif kind=="hoop":
        boite(m,0,0,0,.30,.018,.30,CL,ÉTOFFE,.008)
        local_anneau(m,.016,.155,.135,.024,col,BOIS,24)
        for k in range(5):boite(m,(k-2)*.036,.018,0,.008,.006,.12,ACC,ÉTOFFE,.002)
    elif kind=="box":
        boite(m,0,0,0,.35+.025*t,.14,.25,DK,BOIS,.024)
        boite(m,0,.138,0,.38+.025*t,.045,.27,col,BOIS,.016)
        boite(m,0,.095,.126,.055,.048,.009,ACC,LAITON,.005)
        for x in (-.11,.11):boite(m,x,.181,0,.012,.005,.20,CL,BOIS,.002)
    elif kind=="book":
        livre(m,.23+.015*t,.32+t*.022,.06+.017*t,col,i)
    elif kind=="scroll":
        rr=.055+.009*t;w=.33+.02*t
        m.fut((-w/2,rr,0),(w/2,rr,0),rr,rr,CL,ÉTOFFE,24)
        m.courbe([(-.02,rr+.053,0),(.01,rr+.050,.026),(.035,rr+.030,.043)],.007,ACC,ÉTOFFE,6)
    elif kind in ("bread","pie","cheese"):
        if kind=="bread":
            m.boule((0,.10,0),(.18+t*.014,.10,.10+t*.01),col,GRÈS,18,10)
            for x in (-.06,0,.06):
                m.courbe([(x,.177,-.054),(x+.018,.196,0),(x+.028,.173,.054)],.006,CL,GRÈS,6)
        elif kind=="pie":
            m.fut((0,0,0),(0,.068,0),.15+.01*t,.17+.01*t,col,GRÈS,24)
            for x in (-.09,0,.09): m.poutre((x,.065,-.10),(x,.073,.10),.018,CL,GRÈS)
            for z in (-.08,.08): m.poutre((-.12,.067,z),(.12,.075,z),.018,MAT,GRÈS)
        else:
            m.fut((0,0,0),(0,.10+.01*t,0),.16+t*.01,.16+t*.01,col,GRÈS,16)
            m.courbe([(-.10,.10+.01*t,-.04),(0,.101+.01*t,-.08),(.10,.10+.01*t,-.04)],.005,CL,GRÈS,6)
    elif kind=="pan":
        tour(m,(0,0,0),[(0,.13),(.035,.18),(.095,.20),(.10,.18),(.045,.15)],col,FER,24,boucher=True)
        m.poutre((.18,.065,0),(.33,.085,0),.028,DK,BOIS)
    elif kind=="ring":
        # jewelry on its soft support, not a floating ring
        boite(m,0,0,0,.19,.042,.18,DK,ÉTOFFE,.015)
        local_anneau(m,.040,.07+.007*t,.047+.007*t,.022,MAT,LAITON,20)
        m.boule((.055,.065,0),(.034,.028,.034),col,ÉMAIL,12,6)
    elif kind=="barrel":
        r=.125+t*.010;h=.31+.025*t
        tour(m,(0,0,0),[(0,r*.83),(.2*h,r),(.8*h,r),(h,r*.83)],col,BOIS,18,boucher=True)
        for y in (.05,h-.065):local_anneau(m,y,r*1.01,r*.86,.020,DK,FER,20)
    elif kind=="basket":
        r=.16+.012*t;h=.18+.035*t
        tour(m,(0,0,0),[(0,r*.63),(.06*h,r*.75),(h,r),(h,r*.87),(.04*h,r*.58)],col,BOIS,24,boucher=True)
        for j in range(3):local_anneau(m,(j+1)*h/5,r*(.75+.06*j),r*(.72+.06*j),.014,CL,BOIS,24)
        m.courbe([(-r*.94,h-.01,0),(-r*.7,h+.13,0),(0,h+.18,0),(r*.7,h+.13,0),(r*.94,h-.01,0)],.019,col,BOIS,7)
    elif kind=="coil":
        r=.13+t*.015
        for j in range(3):
            local_anneau(m,j*.043,r,.045,.043,col,ÉTOFFE,24)
        m.courbe([(r*.7,.127,0),(r*.9,.12,.08),(r*.82,.055,.16)],.016,CL,ÉTOFFE,8)
    elif kind=="brush":
        boite(m,0,0,0,.19,.09,.11,DK,BOIS,.014)
        for i in range(7):
            for j in range(3):
                m.fut(((i-3)*.023,.085,(j-1)*.025),((i-3)*.023,.18+.015*t,(j-1)*.025),.012,.011,col,BOIS,6)
        m.poutre((0,.046,-.06),(0,.046,-.23),.042,CL,BOIS)
    elif kind=="clock":
        r=.12+t*.015
        boite(m,0,0,0,r*2.1,.035,.16,DK,BOIS,.013)
        m.fut((0,r+.030,-.035),(0,r+.030,.052),r,r,DK,BOIS,24)
        m.fut((0,r+.030,.052),(0,r+.030,.058),r*.82,r*.82,CL,ÉMAIL,24)
        for k in range(12):
            ang=tau*k/12; x=.70*r*cos(ang);y=r+.03+.7*r*sin(ang)
            boite(m,x,y-.009,.061,.009,.018,.009,ACC,LAITON,.002)
        m.poutre((0,r+.030,.061),(.03,r+.030+r*.60,.061),.009,DK,FER)
        m.poutre((0,r+.030,.065),(-r*.48,r+.030-.02,.065),.011,DK,FER)
    elif kind=="toy":
        boite(m,0,0,0,.27,.040,.17,DK,BOIS,.014)
        m.boule((0,.11,0),(.112,.075,.062),col,BOIS,16,8)
        m.boule((.075,.18,0),(.052,.060,.052),CL,BOIS,14,7)
        m.fut((-.09,.13,0),(-.17,.18,0),.036,.012,MAT,BOIS,10)
        for x in (-.065,.065):m.poutre((x,.035,0),(x,.095,0),.027,DK,BOIS)
    elif kind=="frame":
        # four distinct moulded strips around raised image, on a foot.
        w=.31+.02*t;h=.3+.025*t;p=.055
        boite(m,0,0,0,w*.92,.038,.16,DK,BOIS,.010)
        for x in (-w/2,w/2):boite(m,x,.035,0,.046,h,p,col,BOIS,.009)
        for y in (.035,.035+h-.046):
            boite(m,0,y,0,w-.046,.046,p,col,BOIS,.009)
        boite(m,0,.08,-.028,w-.046,h-.085,.013,CL,BOIS,.005)
        m.face([(-w*.37,.12,-.019),(0,.25,-.019),(w*.36,.12,-.019)],ACC,ÉTOFFE)
    elif kind in ("flowers","herbs","spice"):
        if kind=="spice":
            shell_vase(m,.117+t*.009,.16,CL,GRÈS,2)
            m.fut((0,.085,0),(0,.09,0),.055,.055,col,GRÈS,18)
        else:
            shell_vase(m,.10,.16,col,GRÈS,2)
            for k in range(5):
                ang=tau*k/5; xx=.08*cos(ang);zz=.08*sin(ang);hh=.34+.02*((k+t)%4)
                m.poutre((0,.09,0),(xx,hh,zz),.012,ACC,BOIS)
                if kind=="flowers":
                    for j in range(5):
                        a=tau*j/5;m.boule((xx+.025*cos(a),hh,zz+.025*sin(a)),(.021,.017,.021),MAT,ÉTOFFE,8,6)
                else:
                    m.boule((xx,hh-.03,zz),(.029,.05,.024),MAT,ÉTOFFE,10,6)
    elif kind in ("fruit","fruitdry"):
        # Caisse ajourée avec fruits distincts : pomme, poire, prune.
        boite(m,0,0,0,.37,.036,.34,CL,BOIS,.010)
        for x in (-.166,.166):boite(m,x,.035,0,.038,.105,.34,DK,BOIS,.009)
        for z in (-.15,.15):boite(m,0,.035,z,.30,.105,.04,DK,BOIS,.009)
        if kind=="fruitdry":
            for ix in range(3):
                for iz in range(3):m.boule(((ix-1)*.082,.054,(iz-1)*.076),(.037,.019,.034),MAT,FRUIT,10,6)
        else:
            for ix,iz in ((0,0),(-1,1),(1,1),(-1,-1),(1,-1)):
                x=ix*.083;z=iz*.083;r=.04+(t%3)*.008
                m.boule((x,.035+r,z),(r,.99*r,r),("d08459","9ba75c","875b77")[(t+ix+iz)%3],FRUIT,14,7)
                m.poutre((x,.035+1.9*r,z),(x+.008,.035+2.25*r,z),.009,DK,BOIS)
    elif kind=="saddle":
        boite(m,0,0,0,.28,.05,.30,DK,BOIS,.014)
        for x in (-.10,.10):
            m.taille_douce((x,.14,0),(.13,.21,.23),col,ÉTOFFE,coupe=.035)
        boite(m,0,.22,0,.25,.06,.24,MAT,ÉTOFFE,.022)
        for x in (-.12,.12):m.courbe([(x,.24,0),(x*1.2,.12,0),(x,.075,.07)],.013,CL,ÉTOFFE,6)
    elif kind=="shoe":
        m.boule((0,.055,.035),(.084,.055,.17+t*.008),DK,ÉTOFFE,16,9)
        m.boule((0,.11,-.04),(.083,.11,.08),col,ÉTOFFE,16,8)
        for z in (-.05,0,.05):m.courbe([(-.047,.133,z),(0,.148,z+.018),(.047,.133,z)],.006,CL,ÉTOFFE,6)
    elif kind=="bag":
        boite(m,0,0,0,.24+.02*t,.20+.025*t,.14,col,ÉTOFFE,.042)
        boite(m,0,.16,.075,.23,.09,.025,MAT,ÉTOFFE,.016)
        m.courbe([(-.09,.18,0),(-.09,.29,0),(.09,.29,0),(.09,.18,0)],.017,DK,ÉTOFFE,8)
        boite(m,0,.145,.09,.045,.038,.012,CL,LAITON,.006)
    elif kind=="lute":
        boite(m,0,0,0,.34,.035,.19,DK,BOIS,.016)
        m.boule((0,.078,.04),(.12,.055,.15),col,BOIS,22,10)
        m.poutre((0,.083,-.03),(0,.083,-.22),.044,CL,BOIS)
        for x in (-.018,0,.018):m.poutre((x,.135,.06),(x,.104,-.22),.005,DK,BOIS)
    else: raise ValueError(kind)

def table_support(m,w,p,h,style):
    # Pieds réels jusqu'au sol et plateau contact. Styles structurels et non couleur.
    t=.105+(style%3)*.02
    if style%3==0:
        for x in (-w*.40,w*.40):
            for z in (-p*.34,p*.34):traverse(m,(x,0,z),(x,h-.10,z),t,DK)
            traverse(m,(x,.17,-p*.34),(x,.17,p*.34),t*.72,MAT)
    elif style%3==1:
        for x in (-w*.39,w*.39):
            boite(m,x,0,0,t,h-.09,p*.81,DK,BOIS,.025)
            boite(m,x,0,0,p*.25,.09,p*.92,CL,BOIS,.022)
        traverse(m,(-w*.39,.25,0),(w*.39,.25,0),t,DK)
    else:
        for x in (-w*.39,w*.39):
            for z in (-p*.38,p*.38):traverse(m,(x,0,z),(x*.85,h-.09,z*.8),t,DK)
        traverse(m,(-w*.39,.38,0),(w*.39,.38,0),t,CL)
    boite(m,0,h-.13,0,w,.13,p,CL,BOIS,.035)

def heroes(m):
    """Le métier change réellement la silhouette et le poste de travail."""
    kind=ROLE[1]; product=ROLE[2]; k=ART_SEED
    if kind=="wheel":
        m.fut((0,0,0),(0,.12,0),.49,.49,DK,BOIS,16)
        m.fut((0,.12,0),(0,.79,0),.18,.22,MAT,BOIS,12)
        m.fut((0,.79,0),(0,.91,0),.56,.56,CL,BOIS,28)
        with m.repere(0,.909,0):ouvrage(m,product,4,k)
        boite(m,-.90,0,0,.43,.48,.42,DK)
    elif kind=="glaze":
        table_support(m,1.77,.91,.92,k)
        for i in range(3):
            with m.repere(-.55+i*.54,.919,0):ouvrage(m,product,4-i,k)
        # Shelf for small finished samples and glaze test tiles mounted in tray
        boite(m,0,.919,-.29,1.42,.16,.22,DK)
        for j in range(6):boite(m,-.55+j*.22,1.078,-.29,.17,.025,.17,(ACC,MAT,CL)[j%3],GRÈS,.01)
    elif kind=="glass":
        table_support(m,1.9,.85,.91,k)
        # anneaux/plaques de verre échantillons, outils purement décoratifs 
        for i in range(3):
            x=-.55+i*.52
            with m.repere(x,.909,.04):ouvrage(m,product,i+1,k)
        for x in (-.55,.55):traverse(m,(x,0,-.34),(x,1.52,-.34),.092,DK)
        traverse(m,(-.63,1.52,-.34),(.63,1.52,-.34),.10,CL)
        for x in (-.42,.0,.42):
            m.courbe([(x,1.52,-.34),(x,1.42,-.34),(x+.12,1.34,-.34)],.012,MAT,FER,7)
    elif kind=="perfume":
        table_support(m,1.65,.88,.97,k)
        # petits flacons et bol bouquet, rangement de tiroirs sous main
        for x in (-.56,.54):
            boite(m,x,.15,0,.32,.50,.65,DK,BOIS,.026)
            for q in range(3):boite(m,x,.19+q*.145,.34,.25,.105,.04,ACC,BOIS,.009)
        for i in range(4):
            with m.repere(-.60+i*.40,.969,0):ouvrage(m,product,i,k)
    elif kind=="loom":
        for x in (-.88,.88):
            boite(m,x,0,0,.19,.14,.8,DK)
            traverse(m,(x,.11,0),(x,2.1,0),.13,DK)
        for y in (.55,1.86,2.10):traverse(m,(-.92,y,0),(.92,y,0),.12,CL)
        for i in range(21):
            x=-.72+i*.072
            m.poutre((x,.55,.045),(x,1.85,.045),.009,(CL,ACC,MAT)[i%3],ÉTOFFE)
        for j in range(9):m.poutre((-.74,.66+j*.047,.049),(.74,.66+j*.047,.049),.030,MAT,ÉTOFFE)
        boite(m,0,0,.56,.67,.40,.45,DK)
    elif kind=="dye":
        for x,rr,h in [(-.62,.45,.75),(.61,.39,.62)]:
            with m.repere(x,0,0):
                tour(m,(0,0,0),[(0,rr*.75),(.12,rr*.9),(h,rr),(h,rr-.06),(.08,rr*.69)],DK,BOIS,22,boucher=True)
                m.fut((0,h-.11,0),(0,h-.10,0),rr-.067,rr-.067,ACC,ÉMAIL,24)
                for yy in (.12,h-.10):local_anneau(m,yy,rr,rr-.06,.032,CL,FER,22)
        for x in (-.9,.9):traverse(m,(x,0,-.42),(x,1.65,-.42),.095,DK)
        traverse(m,(-.92,1.65,-.42),(.92,1.65,-.42),.095,CL)
        for j in range(4):
            x=-.66+j*.43
            boite(m,x,1.03,-.40,.33,.62,.034,(ACC,MAT,CL)[j%3],ÉTOFFE,.009)
    elif kind=="embroidery":
        table_support(m,1.72,.88,.88,k)
        for x in (-.47,.47):
            boite(m,x,.878,0,.14,.038,.57,DK)
            traverse(m,(x,.90,-.23),(x,1.27,.20),.065,DK)
        # broad framed tilted fabric (side rests physically on support)
        m.face([(-.59,1.02,-.20),(.59,1.02,-.20),(.59,1.26,.20),(-.59,1.26,.20)],CL,ÉTOFFE)
        for zz,y in ((-.20,1.02),(.20,1.26)):traverse(m,(-.63,y,zz),(.63,y,zz),.054,ACC)
        for j in range(7):
            x=-.5+j*.16
            m.poutre((x,1.10,-.06),(x+.06,1.20,.10),.015,MAT,ÉTOFFE)
    elif kind in ("joinery","lute","cooper"):
        table_support(m,1.95,.88,.94,k)
        if kind=="joinery":
            for j in range(5):boite(m,-.29,.939+j*.047,0,1.08,.047,.30,CL)
            boite(m,.65,.939,.05,.24,.14,.38,DK)
            traverse(m,(.55,1.07,.05),(.78,1.07,.05),.09,ACC,FER)
        elif kind=="lute":
            with m.repere(-.34,.939,.08):ouvrage(m,"lute",4,k)
            for j in range(3):boite(m,.49,.939+j*.028,0,.64,.029,.31,MAT)
            m.courbe([(-.80,.96,-.24),(-.65,1.05,-.24),(-.49,.96,-.24)],.026,DK,BOIS,8)
        else:
            with m.repere(-.47,.939,0):ouvrage(m,"barrel",4,k)
            for j in range(7):
                a=tau*j/7;x=.54+.25*cos(a);z=.23*sin(a)
                traverse(m,(x,.939,z),(x*.99,1.40,z),.07,CL)
            local_anneau(m,.942,.23,.21,.032,DK,FER,24)
    elif kind in ("press","book","map"):
        table_support(m,1.88,.95,.90,k)
        if kind=="press":
            for x in (-.65,.65):traverse(m,(x,.899,0),(x,1.88,0),.18,DK)
            traverse(m,(-.77,1.88,0),(.77,1.88,0),.18,DK)
            m.fut((0,1.17,0),(0,1.91,0),.09,.09,MAT,BOIS,16)
            m.courbe([(.105*cos(i*tau/10),1.2+i*.013,.105*sin(i*tau/10))for i in range(46)],.019,DK,FER,6)
            for j in range(5):boite(m,0,.899+j*.021,0,.76,.022,.54,CL,ÉTOFFE,.008)
            boite(m,0,1.003,0,.89,.16,.66,ACC)
        elif kind=="book":
            with m.repere(-.36,.899,0):livre(m,.46,.60,.11,MAT,4)
            for i in range(4):
                boite(m,.43,.899+i*.035,0,.45,.036,.55,CL,ÉTOFFE,.007)
            for x in (-.72,.75):traverse(m,(x,.899,-.37),(x,1.32,-.37),.055,DK)
            traverse(m,(-.72,1.32,-.37),(.75,1.32,-.37),.062,DK)
        else:
            boite(m,0,.899,0,1.45,.026,.75,CL,ÉTOFFE,.010)
            for i in range(6):
                xx=-.55+.21*i
                m.courbe([(xx,.926,-.22),(xx+.03,.926,0),(xx-.04,.926,.24)],.008,MAT,ÉTOFFE,6)
            m.courbe([(-.55,.93,.12),(-.27,.93,-.10),(.1,.93,.03),(.51,.93,-.18)],.012,ACC,ÉTOFFE,6)
            for x,z in [(-.55,.12),(-.27,-.10),(.1,.03),(.51,-.18)]:
                boite(m,x,.928,z,.045,.04,.045,DK,BOIS,.006)
    elif kind in ("oven","pastry","cheese"):
        if kind=="oven":
            # decorative masonry oven; no real heating/functional instruction
            boite(m,0,0,0,1.85,.72,1.05,DK,GRÈS,.045)
            for i in range(11):
                aa=i*pi/11;bb=(i+1)*pi/11
                def p(a,r,z):return (r*cos(a),.72+r*sin(a),z)
                f=[p(aa,.46,.48),p(bb,.46,.48),p(bb,.69,.48),p(aa,.69,.48)]
                g=[(x,y,-.48) for x,y,z in f]
                m.face(f[::-1],MAT,GRÈS);m.face(g,MAT,GRÈS)
                for j in range(4):m.face([f[j],g[j],g[(j+1)%4],f[(j+1)%4]],MAT,GRÈS)
            boite(m,0,.68,.39,1.55,.13,.24,CL,GRÈS,.03)
            for x in (-.42,.42):
                with m.repere(x,.809,.39):ouvrage(m,product,2,k)
        else:
            table_support(m,1.72,.91,.89,k)
            for i in range(3):
                with m.repere(-.52+i*.51,.889,0):ouvrage(m,product,i+1,k)
            if kind=="pastry":
                m.fut((-.62,.908,-.30),(.62,.908,-.30),.028,.028,CL,BOIS,16)
            else:
                boite(m,0,.889,-.32,1.35,.04,.18,DK)
    elif kind in ("smith","tin","jewel"):
        table_support(m,1.74,.90,.93,k)
        if kind=="smith":
            # Household cookware on broad anvil-like shaping block; no weapons or mechanics.
            boite(m,-.37,.929,0,.64,.24,.49,DK,FER,.035)
            with m.repere(-.37,1.168,0):ouvrage(m,"pan",3,k)
            with m.repere(.47,.929,0):ouvrage(m,"pan",1,k)
        elif kind=="tin":
            for i in range(4):
                with m.repere(-.58+i*.37,.929,0):ouvrage(m,product,i,k)
            for x in (-.60,.60):traverse(m,(x,.929,-.36),(x,1.4,-.36),.065,DK)
            traverse(m,(-.62,1.40,-.36),(.62,1.40,-.36),.065,DK)
        else:
            boite(m,0,.929,0,1.20,.065,.63,DK,ÉTOFFE,.025)
            for i in range(5):
                with m.repere(-.47+i*.235,.993,0):ouvrage(m,"ring",i,k)
            boite(m,0,.929,-.35,.37,.25,.11,MAT,BOIS,.022)
    elif kind in ("basket","rope","brush"):
        table_support(m,1.74,.85,.89,k)
        if kind=="basket":
            for x in (-.48,.46):
                with m.repere(x,.889,0):ouvrage(m,product,3 if x<0 else 0,k)
            for j in range(6):traverse(m,(-.62,.89,-.29+j*.026),(.64,.89,-.25+j*.026),.012,CL)
        elif kind=="rope":
            for i in range(3):
                with m.repere(-.46+i*.46,.889,0):ouvrage(m,product,i+1,k)
            for x in (-.66,.66):traverse(m,(x,.889,-.31),(x,1.44,-.31),.09,DK)
            m.fut((-.67,1.44,-.31),(.67,1.44,-.31),.038,.038,MAT,BOIS,14)
        else:
            for i in range(4):
                with m.repere(-.59+i*.38,.889,0):ouvrage(m,product,i,k)
            for i in range(8):traverse(m,(-.64+.16*i,.89,-.20),(-.62+.16*i,1.23,-.24),.03,CL)
    elif kind in ("clock","toy","frame"):
        table_support(m,1.82,.90,.92,k)
        for i in range(3):
            with m.repere(-.53+i*.53,.919,0):ouvrage(m,product,i+2,k)
        if kind=="clock":
            for x in (-.70,.70):traverse(m,(x,0,-.40),(x,1.78,-.40),.1,DK)
            traverse(m,(-.72,1.78,-.40),(.72,1.78,-.40),.10,CL)
            for i in range(3):
                x=-.42+i*.42
                m.fut((x,1.31,-.40),(x,1.31,-.32),.15,.15,ACC,LAITON,20)
                for j in range(12):
                    a=tau*j/12;m.boule((x+.145*cos(a),1.31+.145*sin(a),-.32),(.026,.026,.026),MAT,LAITON,8,6)
        elif kind=="toy":
            for j in range(4):boite(m,-.5+j*.32,.919,-.30,.10,.10,.12,CL)
        else:
            for x in (-.65,.65):traverse(m,(x,.919,-.27),(x,1.78,-.27),.075,DK)
            traverse(m,(-.65,1.68,-.27),(.65,1.68,-.27),.071,DK)
            for k in range(4):traverse(m,(-.55+k*.33,1.10,-.27),(-.55+k*.33,1.68,-.27),.031,MAT)
    elif kind in ("fruit","preserve"):
        table_support(m,1.95,.90,.86,k)
        for i in range(4):
            with m.repere(-.72+i*.48,.859,.04):ouvrage(m,product,i,k)
        if kind=="fruit":
            for x in (-.66,.66):
                traverse(m,(x,.859,-.35),(x,1.50,-.35),.091,DK)
            traverse(m,(-.69,1.50,-.35),(.69,1.50,-.35),.10,CL)
            for x in (-.50,.50):
                with m.repere(x,1.44,-.35):
                    m.courbe([(0,.06,0),(-.12,-.05,0),(.12,-.15,0),(.12,.06,0)],.020,CL,BOIS,8)
        else:
            boite(m,0,.859,-.32,1.48,.21,.23,DK)
            for j in range(4):
                with m.repere(-.52+j*.35,1.068,-.32):shell_vase(m,.095,.24,(ACC,MAT,CL)[j%3],ÉMAIL,j)
    elif kind in ("flower","herb","spice"):
        table_support(m,1.82,.83,.88,k)
        for i in range(4):
            with m.repere(-.60+i*.40,.879,.04):ouvrage(m,product,i,k)
        if kind=="herb":
            for x in (-.66,.66):traverse(m,(x,.879,-.30),(x,1.78,-.30),.08,DK)
            traverse(m,(-.68,1.78,-.30),(.68,1.78,-.30),.08,DK)
            for i in range(4):
                x=-.48+i*.32
                for j in range(3):traverse(m,(x,1.78,-.30),(x+(j-1)*.06,1.37,-.30),.024,MAT)
        elif kind=="spice":
            boite(m,0,.879,-.30,1.59,.18,.20,DK)
            for i in range(5):m.fut((-.64+i*.32,1.057,-.30),(-.64+i*.32,1.13,-.30),.078,.12,(MAT,ACC,CL)[i%3],GRÈS,18)
        else:
            for x in (-.76,.76):boite(m,x,0,0,.15,.45,.68,DK)
    elif kind in ("saddle","shoe","bag"):
        table_support(m,1.74,.90,.90,k)
        for i in range(3):
            with m.repere(-.50+i*.50,.899,0):ouvrage(m,product,2+i,k)
        if kind=="saddle":
            for x in (-.62,.62):traverse(m,(x,0,-.40),(x,1.56,-.40),.09,DK)
            traverse(m,(-.66,1.56,-.40),(.66,1.56,-.40),.13,CL)
            for x in (-.40,.4):
                m.courbe([(x,1.56,-.35),(x,1.19,-.30),(x,1.10,-.24)],.026,MAT,ÉTOFFE,8)
        elif kind=="shoe":
            for x in (-.58,.58):boite(m,x,.899,-.30,.21,.14,.20,DK)
        else:
            for x in (-.72,.72):traverse(m,(x,.899,-.33),(x,1.55,-.33),.08,DK)
            traverse(m,(-.72,1.55,-.33),(.72,1.55,-.33),.069,CL)
            for i in range(3):
                x=-.49+i*.49
                with m.repere(x,1.25,-.33):ouvrage(m,product,i,k)
                traverse(m,(x,1.535,-.33),(x,1.55,-.33),.025,DK,FER)
    else:raise ValueError(kind)

def stock(m):
    # Étal distinct : architecture étagère ou vitrine à plateaux selon semence.
    k=ART_SEED; product=ROLE[2]; w=1.55+.10*(k%4); dep=.68+.04*(k%2); n=2+k%2
    step=.65
    top=.12+(n-1)*step+.64
    for x in (-w/2+.06,w/2-.06):
        for z in (-dep*.38,dep*.38):
            boite(m,x,0,z,.11,top+.10,.11,DK,BOIS,.017)
    if k%2:boite(m,0,0,-dep*.42,w,top+.10,.07,DK,BOIS,.022)
    for j in range(n):
        y=.12+j*step;boite(m,0,y,0,w,.095,dep,CL,BOIS,.025)
        # poses strictes sur la bande (garde l'empilage, pas même silhouette).
        for i in range(3):
            with m.repere((i-1)*w*.29,y+.094,(j%2-.5)*.045,(i-1)*(k%5)*.08):
                ouvrage(m,product,i+j*3,k)
    boite(m,0,top,0,w,.10,dep,DK,BOIS,.025)
    if k%3==0:
        for x in (-w*.38,w*.38): traverse(m,(x,top+.10,0),(0,top+.28,0),.065,ACC)

def counter(m):
    k=ART_SEED;w=1.45+(k%4)*.11;p=.71+(k%3)*.055
    table_support(m,w,p,.91,k+1)
    if k%2:
        boite(m,0,.15,0,w*.76,.56,p*.66,DK,BOIS,.026)
        for x in (-.29,.29):boite(m,x,.27,p*.34,.16,.20,.026,ACC,BOIS,.010)
    with m.repere(-.34,.909,0):livre(m,.28,.37,.072,ACC,k)
    with m.repere(.35,.909,0):ouvrage(m,ROLE[2],2,k)

def lit_prive(m):
    k=ART_SEED;w=1.17+.08*(k%4);p=1.92+.04*(k%3)
    for x in (-w*.43,w*.43):
        for z in (-p*.43,p*.43):boite(m,x,0,z,.13,.39,.13,DK,BOIS,.022)
    boite(m,0,.34,0,w,.17,p,DK,BOIS,.03) # support continu
    boite(m,0,.509,0,w*.94,.20,p*.94,CL,ÉTOFFE,.045)
    # Couverture réellement surfacique: toutes faces intérieures au-dessus du matelas.
    xw=w*.48;za=-p*.44;zb=p*.21;rows=[];N=18;M=20
    for j in range(M+1):
        z=za+(zb-za)*j/M;q=[]
        for i in range(N+1):
            x=-xw+2*xw*i/N; edge=abs(x)/xw
            y=.721+.006*sin(i*.78+j*.57+k)+.005*cos(i*.43-j*.24)
            y=max(.713,y) if abs(x)<=w*.47 else y-.09*(edge-.979)/.021
            q.append((x,y,z))
        rows.append(q)
    for j in range(M):
        for i in range(N):m.face([rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]],(ACC,MAT)[((i//3+j//5+k)%5)==0],ÉTOFFE)
    # Dessous continu, contact intérieur matelas et bord drapé extérieur.
    lows=[[(x,.708 if abs(x)<=w*.47 else y-.009,z) for x,y,z in row] for row in rows]
    for j in range(M):
        for i in range(N):m.face([lows[j][i],lows[j][i+1],lows[j+1][i+1],lows[j+1][i]],ACC,ÉTOFFE)
    for j in range(M):
        m.face([lows[j][0],lows[j+1][0],rows[j+1][0],rows[j][0]],ACC,ÉTOFFE)
        m.face([lows[j][N],rows[j][N],rows[j+1][N],lows[j+1][N]],ACC,ÉTOFFE)
    for i in range(N):
        m.face([lows[0][i],rows[0][i],rows[0][i+1],lows[0][i+1]],ACC,ÉTOFFE)
        m.face([lows[M][i],lows[M][i+1],rows[M][i+1],rows[M][i]],ACC,ÉTOFFE)
    # oreillers doux à base appuyée sur matelas
    for x in (-w*.228,w*.228):
        m.boule((x,.763,p*.32),(w*.21,.055,.21),CL,ÉTOFFE,18,10)
    for x in (-w*.44,w*.44):traverse(m,(x,.38,p*.45),(x,.88+.04*(k%3),p*.45),.09,DK)
    boite(m,0,.76,p*.45,w,.11,.09,CL,BOIS,.024)
    if k%2:
        for x in (-w*.29,0,w*.29):traverse(m,(x,.39,p*.45),(x,.77,p*.45),.055,DK)
    else:boite(m,0,.43,p*.45,w*.88,.33,.055,ACC,BOIS,.024)

def repas_prive(m):
    k=ART_SEED;w=1.23+.055*(k%5);p=.74
    table_support(m,w,p,.77,k+2)
    for x,z,kind in [(-.32,.08,"cup"),(.25,-.08,"bread")]:
        with m.repere(x,.769,z):ouvrage(m,kind,2,k)
    with m.repere(.04,.769,-.22):livre(m,.23,.28,.054,ACC,k)

def coffre_prive(m):
    k=ART_SEED; w=1.1+.05*(k%4)
    for x in (-w*.43,w*.43):boite(m,x,0,0,.13,.11,.54,DK)
    boite(m,0,.109,0,w,.54,.56,DK,BOIS,.032)
    boite(m,0,.648,0,w*1.03,.095,.58,CL,BOIS,.025)
    for x in (-w*.29,w*.29):boite(m,x,.51,.28,.09,.19,.035,ACC,LAITON,.008)
    with m.repere(.27,.742,0):ouvrage(m,"bag",k%5,k)
    with m.repere(-.30,.742,-.03):ouvrage(m,ROLE[2],1,k)

# Placement mesuré des lots, palette/usage locaux, tronc capsule-exact partagé.
# Les fonctions de façade et de circulation viennent du tronc épinglé.
from math import atan2, hypot


def placement_mesure(d,nom,fn,lev,preferred,rotation,protected,required=True):
    y=LEVELS[lev]; tag='Serie'+nom;key=tag+'_0'
    d.serie(nom,(0.,0.,0.),0.,fn)
    vertices=d.lots[tag].sommets
    xyz=[(u,yb,-zb) for u,zb,yb in vertices]
    if not xyz:raise ValueError('lot vide '+nom)
    # Search candidate cells by distance to intended composition, not random collisions.
    px,pz=preferred
    grid=[(px,pz)]+[(XL+.55+(XR-XL-1.10)*(i+.5)/15,ZL+.55+(ZR-ZL-1.10)*(j+.5)/12) for i in range(15) for j in range(12)]
    grid.sort(key=lambda t:(hypot(t[0]-px,t[1]-pz),t[0],t[1]))
    options=[]
    for a in (rotation,rotation+pi,rotation+pi/2,rotation-pi/2):
        c,s=cos(a),sin(a); v=[(c*u-s*w,vv,s*u+c*w)for u,vv,w in xyz]
        lo=[min(t[i]for t in v)for i in range(3)];hi=[max(t[i]for t in v)for i in range(3)]
        if abs(lo[1])>.04:raise ValueError('appui hors gabarit '+nom+str(lo))
        wx=hi[0]-lo[0]+.036; dz=hi[2]-lo[2]+.036; height=hi[1]-min(0.,lo[1]);cx0=(hi[0]+lo[0])/2;cz0=(hi[2]+lo[2])/2
        for x,z in grid:
            cx=x+cx0;cz=z+cz0
            # Entire footprint and protected previous stations including arrival point.
            if not emprise_libre(d,cx,cz,y,wx,dz,height,.12,protected):continue
            # Preserve main axis from entry to the back until the first branch.
            if lev==0 and z>ZR-3.1 and abs(cx)<wx/2+.63:continue
            # Earlier floor bound margin, plus side aisle.
            pts=[]
            for k in range(8):
                ang=a + (k+2)*pi/4
                ux,vz=cos(ang),sin(ang)
                for offset in (.92,1.18,1.42,1.65):
                    # exact clearance from box; non-oblique target preferred.
                    sx=cx+ux*(wx/2+offset);sz=cz+vz*(dz/2+offset)
                    gap=hypot(max(abs(sx-cx)-wx/2,0),max(abs(sz-cz)-dz/2,0))
                    if gap<.54 or not libre_station(d,sx,sz,y):continue
                    pts.append((sx,sz,k,offset));break
            if pts:
                # Forward side of asset, closest to intended location, yaw preferred first.
                sx,sz,kk,oo=pts[0];score=hypot(x-px,z-pz)+.17*options.count(None)+.03*kk
                options.append((score,a,x,z,cx,cz,wx,dz,height,lo,hi,sx,sz));break
        if options and options[-1][0]<.35:break
    if not options:
        d.plan['series'].pop(key);d.lots.pop(tag)
        if required:raise ValueError('aucune pose mesurée '+nom+' level'+str(lev))
        print('SKIP option',nom,lev,flush=True);return None
    _,a,x,z,cx,cz,wx,dz,height,lo,hi,sx,sz=min(options,key=lambda o:o[0]);d.plan['series'][key][0]=[x,y,z,a]
    mini=min(lo[1],0.);d.bloc((cx,y+(hi[1]+mini)/2,cz),(wx,hi[1]-mini,dz))
    if not libre_station(d,sx,sz,y):raise ValueError('station déplacée par emprise réelle '+nom)
    protected.append((sx,sz,y))
    tgt=(cx,y+min(1.33,max(.72,hi[1]*.70)),cz)
    print('POSE',nom,lev,[round(x,3),round(z,3),round(y,3)],'variation',ART_SEED,flush=True)
    return (sx,sz,y,tgt,cx,cz)


def planifier(d):
    protected=[(0.,-1.72,0.)];entries=[];placed=[]
    # Other levels have independent stations, not copy positions.
    left=XL+(XR-XL)*.22;right=XR-(XR-XL)*.22
    side=1 if (ART_SEED%2)==0 else -1;hero_x=right if side>0 else left
    stock_x=left if side>0 else right
    mode=ART_SEED%5
    hero_pref=(hero_x, ZR-2.74-(mode==1)*.52);stock_pref=(stock_x,ZR-1.65-(mode==2)*.73)
    if mode==3 and W>14:hero_pref=(hero_x*.72,ZR-3.40)
    if mode==4:stock_pref=(stock_x,ZR-4.1)
    def add(lev,fn,name,title,key,preferred,a=0,required=True):
        pose=placement_mesure(d,name,fn,lev,preferred,a,protected,required)
        if pose is None:return None
        sx,sz,y,target,cx,cz=pose;entries.append((title,key,sx,sz,y,target));placed.append((lev,cx,cz,name));return pose
    h=add(0,heroes,'PosteMetier','Poste de fabrication','metier',hero_pref,pi if mode%2 else 0)
    add(0,stock,'PiecesEtal','Pièces et stock','stock',stock_pref,pi if mode==2 else 0)
    add(0,counter,'Commande','Comptoir et commande','commande',(hero_x,ZR-5.0),side*pi/2,required=True)
    # Optional second stock is a separate geometry recipe built with an altered seed.
    # One extra table in wider rooms, preserving clear stair path.
    if W>17 and D>9:
        add(0,repas_prive,'ClientPause','Coin de discussion','pause_client',(stock_x,ZR-4.6),pi,required=False)
    # Upper floor is dwelling if last, work/storage if intermediate. Always real use.
    for lev,y in enumerate(LEVELS[1:],1):
        last=lev==len(LEVELS)-1; s2=-side if lev%2 else side
        ax=right if s2>0 else left; bx=left if s2>0 else right
        if last:
            add(lev,lit_prive,'LitGardien','Couchage du foyer','logis'+str(lev),(ax,ZR-1.8),pi/2 if ART_SEED%2 else 0)
            add(lev,coffre_prive,'CoffreEffets','Linge et effets personnels','effets'+str(lev),(bx,ZR-1.20),pi if ART_SEED%3==0 else 0)
            add(lev,repas_prive,'TablePrivative','Repas privé','repas'+str(lev),(bx,ZR-3.5),pi/2,required=True)
            if W>14 and D>9:
                add(lev,counter,'LecturePrivee','Lecture et compte du foyer','lecture'+str(lev),(ax,ZR-5.7),pi,required=False)
        else:
            add(lev,counter,'TravailSecondaire','Finition et registre','finition'+str(lev),(ax,ZR-1.65),0)
            add(lev,stock,'StockReserve','Réserve de matières','reserve'+str(lev),(bx,ZR-1.3),pi if mode%2 else 0)
            add(lev,coffre_prive,'MateriauxReserve','Lots préparés','preparation'+str(lev),(bx,ZR-3.9),side*pi/2)
    tx,ty,tz=h[3];dx=tx;dz=tz+1.72
    yaw=atan2(-dx,-dz)
    # Preserve the entry no-return indicator; if side pose would glance outward, aim farther inward at the hero's back edge.
    if -cos(yaw)>.08:
        tz=min(tz,-2.62);dz=tz+1.72;yaw=atan2(-dx,-dz)
    pitch=max(-.34,min(.08,atan2(ty-1.67,hypot(dx,dz))))
    if -cos(yaw)*cos(pitch)>=.10:raise ValueError('orientation entree trop proche sortie')
    d.plan.update(orientation_accueil=yaw,regard=pitch)
    entries.insert(0,('Entrée et métier','entree',0.,-1.72,0.,(tx,ty,tz)))
    chemin(d,entries,VOLS)
    return placed


def eclairer(d,placed):
    # Fixture caps are deliberately attached to true floor underside or closed top roof.
    for lev,y in enumerate(LEVELS):
        plafond=LEVELS[lev+1]-.306+0.002 if lev+1<len(LEVELS) else y+U-.152+.002
        used=[]
        picks=[(x,z)for l,x,z,n in placed if l==lev]
        picks+=[(XL*.42+CX*.58,-2.5),(XR*.42+CX*.58,-2.5),(CX,ZL+3.0)]
        for x,z in picks:
            if any(hypot(x-a,z-b)<2.35 for a,b in used):continue
            if lev+1<len(LEVELS):
                h=LEVELS[lev+1]
                if not all(any(abs(yy-h)<.02 and abs(xx-cx)<w/2-.17 and abs(zz-cz)<de/2-.17 for cx,cz,w,de,yy in d.plan['pieces']) for xx in (x-.10,x+.10) for zz in (z-.10,z+.10)):continue
            if any(abs(y-py)<.02 and min(px,qx)-.4<x<max(px,qx)+.4 and abs(z-pz)<vw/2+.35 for px,py,pz,qx,qy,qz,vw in d.plan['volees']):continue
            size=.38+.026*((ART_SEED+len(used))%3)
            haut=plafond-.49-.02*(ART_SEED%4)
            suspension(d,x,z,haut,plafond,taille=size,teinte=('f0d9b0','e8d9c4','e7e4c5','f5cda9')[ART_SEED%4],niveau=1.5,rayon=5.1,mouvement=.18)
            used.append((x,z))
            if len(used)>=5:break
        if not used:raise ValueError('aucune lampe fixee '+str(lev))


def configurer(row,role_index,seed):
    global ROW, ROLE, ART_SEED, DK, CL, ACC, MAT, WALL, FLOOR
    ROW=row;ROLE=CATALOGUE[role_index];ART_SEED=seed
    DK,CL,ACC,MAT,WALL,FLOOR=ROLE[3]
    T.configurer_coque(MaisonSpec.from_row(ROW),ART_SEED,(WALL,CL),ACC,layout=('galerie','comptoir','enfilade','ilot','reserve')[ART_SEED%5])
    for key in ('CLE','SCENE','ID','SEUIL','DEHORS','W','D','H','U','SX','SY','SZ','DW','DH','X','FRONT','BACK','XL','XR','ZL','ZR','LEVELS','VOLS','CX'):
        globals()[key]=getattr(T,key)

def construire_candidat(row,role_index,seed):
    configurer(row,role_index,seed)
    # ROLE and exact ROW embedded by driver after reservation, not dynamic runtime allocation.
    d=Interieur(ID,ROLE[0],'Porte '+ROLE[0],SEUIL,DEHORS,ambiance='boutique',recul=2.3)
    d.plan.update(superpose=True,court=ROLE[0][:26],largeur_entree=max(.48,min(1.32,DW*.43)),largeur_sortie=max(.48,min(1.32,DW*.43)),portee=3.45,accueil=1.72,
        eclairage={'fond':WALL,'ambiant':'d9d5c7','energie':.32,'brume':WALL,'densite':.0019,'lueur':.34})
    floor=(FLOOR,melange(FLOOR,.91),melange(FLOOR,1.06));upper=(CL,melange(CL,.87),melange(CL,.93))
    coque_batch(d,(WALL,melange(WALL,.95),melange(WALL,.99)),ACC,floor,upper,lambris=.72+.08*(ART_SEED%4),mat=GRÈS if ART_SEED%3 else BOIS)
    # Ceiling members only in safe bands away from opening (floor underside supplies ceiling).
    for i,levy in enumerate(LEVELS[:-1]):
        vol=VOLS[i];a,b=sorted(vol[:2]);zz=vol[2];ww=vol[3];z0,z1=zz-ww/2-.10,zz+ww/2+.10
        h=LEVELS[i+1]-.306
        for xa,xb,za,zb in [(XL,XR,ZL,z0),(XL,XR,z1,ZR),(XL,a,z0,z1),(b,XR,z0,z1)]:
            if xb-xa>.20 and zb-za>.20:poutres(d,xa,xb,za,zb,h,fermer=False,ton=DK,portee=1.7+.09*(ART_SEED%4),aisseliers=False)
    placed=planifier(d);eclairer(d,placed)
    return d

def run(row,role_index,seed):
    from ensembles_blender import preparer, livrer
    from interieurs_001_blender import exemplaires
    from surfaces import verifier_surfaces
    from tremies import verifier as verify_stairs
    sortie=Path(sys.argv[sys.argv.index('--')+1]);mats=preparer();d=construire_candidat(row,role_index,seed);SCENES[SCENE]='interieurs_001';d.verifier();objs=[o.finir(mats)for o in d.lots.values()]
    exemplaires(objs,d.plan);rays=verify_stairs(d.plan['volees']);print(CLE,'rays',rays,'lots',len(objs),flush=True)
    livrer(SCENE,'interieurs_001',{CLE:objs},(CX,D/2,4.0),max(W,D)*1.01,masques=('Appuis',))
    verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb')
    f=sortie/'jeu/monde/interieurs_001_additions'/f'{CLE}.json';f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')

