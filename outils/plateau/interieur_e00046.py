"""E00046 - Tonnellerie des sources. Invention non canonique.
Futs, cuves, cercles, douelles et mobilier original; lots instancies en local.
Rejouer Blender -- <racine sortie>. Geometrie et plan editables.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE,ÉMAIL
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
CLE="e00046";SCENE="E00046";ID=100046
H=3.947462627;U=3.206218013;B=7.49;F=-10.13;R=-.19
SEUIL=(2420.854799500,1222.519454651);DEHORS=(-.570570249,.821248800)
CHENE="a98152";CLAIR="c2a073";BRUN="745b3e";FERNOIR="4e534b";LAIT="b5a16d";LIN="d3c4a4";VERT="698b7e";BLEU="526e79";TERRE="b28a68";CRAIE="ccd0bc"
DOUELLES=("ad875c","b18d61","a47f53","bb986b","9d7951")
def fut(m,r=.46,h=.91,kind=0,allonge=False,ouvert=False):
    n=16
    # Profil propre avec galbe, fonds et bords de douelles visibles.
    rings=[(.01,r*.77),(.17*h,r*.90),(.46*h,r),(.69*h,r*.97),(.89*h,r*.86),(h,r*.78)]
    if ouvert:rings=[(.01,r*.77),(.23*h,r*.84),(.55*h,r*.91),(h,r)]
    def p(i,y,t,offset=0):
        a=(i+offset)*tau/n;x=t*cos(a);z=t*sin(a)
        return (x,r+z,y-h/2) if allonge else (x,y,z)
    for i in range(n):
        col=DOUELLES[(i+kind)%len(DOUELLES)]
        for (y,r0),(yy,r1) in zip(rings,rings[1:]):
            m.face([p(i,y,r0,.012),p(i+1,y,r0,-.012),p(i+1,yy,r1,-.012),p(i,yy,r1,.012)],col,BOIS)
            if ouvert:m.face([p(i,yy,r1-.045,.012),p(i+1,yy,r1-.045,-.012),p(i+1,y,r0-.045,-.012),p(i,y,r0-.045,.012)],BRUN,BOIS)
        if ouvert:
            y,rt=rings[-1];m.face([p(i,y,rt,.012),p(i+1,y,rt,-.012),p(i+1,y,rt-.045,-.012),p(i,y,rt-.045,.012)],CLAIR,BOIS)
    for y,rt in ((.09*h,r*.83),(.25*h,r*.93),(.76*h,r*.92),(.96*h,r*.80)) if not ouvert else ((.12*h,r*.80),(.55*h,r*.91),(.94*h,r*.985)):
        if allonge:cercle(m,(0,r,y-h/2),(1,0,0),(0,1,0),rt,.024,FERNOIR,FER,24)
        else:cercle(m,(0,y,0),(1,0,0),(0,0,1),rt,.024,FERNOIR,FER,24)
    # Fonds en planches et bouchon non fonctionnel.
    for which in (0,1):
        if which and ouvert:continue
        y=.018 if which==0 else h-.014;rt=rings[0 if which==0 else -1][1]-.02
        if allonge:
            cercle(m,(0,r,y-h/2),(1,0,0),(0,1,0),rt,.021,BRUN,BOIS,24)
            m.face([p(i,y,rt) for i in range(n)],CLAIR,BOIS)
            for k in range(-2,3):
                x=k*rt*.32;zz=(rt*rt-x*x)**.5;m.poutre((x,r-zz,y-h/2+.009),(x,r+zz,y-h/2+.009),.010,BRUN,BOIS)
        else:
            cercle(m,(0,y,0),(1,0,0),(0,0,1),rt,.021,BRUN,BOIS,24)
            m.face([p(i,y,rt) for i in range(n)],CLAIR,BOIS)
            for k in range(-2,3):
                x=k*rt*.32;zz=(rt*rt-x*x)**.5;m.poutre((x,y+.009,-zz),(x,y+.009,zz),.010,BRUN,BOIS)
    if allonge:m.fut((0,r,h/2-.012),(0,r,h/2+.018),.052,.052,LAIT,BOIS,14)
    elif not ouvert:m.fut((0,h,0),(0,h+.033,0),.052,.042,BRUN,BOIS,14)
def fut_marche(m):fut(m,.42,.90,0)
def fut_cellier(m):fut(m,.30,.68,2)
def fut_couche(m):fut(m,.47,.86,1,True)
def cuve(m):fut(m,.60,.59,3,False,True)
def rayons_douelles(m):
    w=2.86;h=2.47
    for x in (-1.30,1.30):m.taille_douce((x,h*.5,0),(.18,h,.75),BRUN,BOIS,coupe=.03)
    m.bloc((0,h*.53,-.34),(2.65,2.24,.06),VERT,BOIS)
    for y in (.22,.96,1.68,2.39):m.taille_douce((0,y,0),(w,.10,.78),CLAIR,BOIS,coupe=.027)
    for row,y in enumerate((.268,1.008)):
        for j in range(4):
            x=(j-1.5)*.64
            with m.repere(x,y,.045,.11*j):fut(m,.19,.47+.10*(j%2),j+row)
    for j in range(7):
        x=(j-3)*.33
        m.courbe([(x+.036*sin(i*pi/9),1.75+i*.062,.03+.035*sin(i*pi/9)) for i in range(10)],.049,DOUELLES[j%5],BOIS,6)
        m.bloc((x,1.75,.035),(.11,.04,.16),CLAIR,BOIS)
def rack_couches(m):
    # Berceaux ajoures et deux niveaux; les futs sont des lots independants ailleurs.
    for x in (-1.25,1.25):
        for z in (-.39,.39):m.poutre((x,-.001,z),(x,1.65,z),.14,BRUN,BOIS)
    for y in (.16,.94,1.65):
        m.poutre((-1.37,y,-.44),(1.37,y,-.44),.13,CLAIR,BOIS)
        m.poutre((-1.37,y,.44),(1.37,y,.44),.13,CLAIR,BOIS)
        for x in (-.81,0,.81):m.poutre((x-.19,y,-.44),(x+.19,y,.44),.13,BRUN,BOIS)
    for y in (.25,1.03):
        for j in range(3):
            with m.repere((j-1)*.86,y-(.025,.026,.028)[j],0,.10*(j-1)):fut(m,.31,.64,j,True)
def etabli_douelles(m):
    for x in (-1.16,1.16):
        for z in (-.39,.39):m.poutre((x,.025,z),(x,.83,z),.16,BRUN,BOIS)
        m.poutre((x,.26,-.46),(x,.26,.46),.10,FERNOIR,BOIS)
    m.taille_douce((0,.87,0),(2.96,.17,1.20),CLAIR,BOIS,coupe=.035)
    # Echantillons courbes sur la table, outil decoratif et anneaux.
    for j in range(6):
        x=-.93+j*.19
        m.courbe([(x+.040*sin(i*pi/12),.972+.058*sin(i*pi/12),-.39+i*.065) for i in range(13)],.042,DOUELLES[j%5],BOIS,6)
    # V3: deplacer les sommets des seules pieces libres apres leur construction,
    # dans le repere Blender (jeu x,y,z -> x,-z,y), sans recalcul des UV/couleurs.
    def translater_depuis(debut,dx,dz):
        for i in range(debut,len(m.sommets)):
            x,y,z=m.sommets[i];m.sommets[i]=(x+dx,y-dz,z)
    for j,(dx,dz) in enumerate(((-.20,-.18),(.33,-.18),(-.40,.38))):
        debut=len(m.sommets);x=.63+j*.10
        cercle(m,(x,.96775,-.07),(1,0,0),(0,0,1),.29-j*.032,.017,FERNOIR,FER,24)
        translater_depuis(debut,dx,dz)
    for j,dx in enumerate((.47,.415,.36)):
        debut=len(m.sommets);x=.37+j*.20
        m.poutre((x,.965,.36),(x+.08,.983,.14),.023,FERNOIR,FER);m.poutre((x+.08,.983,.14),(x+.17,.993,-.05),.040,BRUN,BOIS)
        translater_depuis(debut,dx,.12)
    m.bloc((0,.32,0),(2.61,.12,.87),BRUN,BOIS)
    for j in range(4):m.taille_douce(((j-1.5)*.61,.514,0),(.54,.27,.68),DOUELLES[j%5],BOIS,coupe=.03)
def panneau_cercles(m):
    # Cadres de gabarits concentriques et fan de douelles sur support mural.
    for x in (-1.02,1.02):
        m.poutre((x,.025,-.18),(x,.42,0),.14,BRUN,BOIS)
        m.poutre((x,.025,.18),(x,.42,0),.14,BRUN,BOIS)
    m.taille_douce((0,1.38,0),(2.43,2.17,.14),BRUN,BOIS,coupe=.045)
    m.bloc((0,1.38,.086),(2.24,2.00,.035),VERT,BOIS)
    for r in (.19,.32,.46,.59):cercle(m,(-.49,1.41,.1179),(1,0,0),(0,1,0),r,.019,LAIT if r<.4 else FERNOIR,FER,28)
    for j in range(7):
        a=-.5+j*.16;x=.53+.36*sin(a);z=.142
        m.courbe([(x+.11*sin(i*pi/12+a),.53+i*.124,z) for i in range(13)],.038,DOUELLES[j%5],BOIS,6)
def comptoir(m):
    for x in (-.76,.76):
        for z in (-.32,.32):m.poutre((x,-.001,z),(x,.76,z),.14,BRUN,BOIS)
    m.taille_douce((0,.77,0),(1.91,.16,.91),CLAIR,BOIS,coupe=.055)
    m.bloc((0,.34,-.39),(1.8,.60,.08),VERT,BOIS)
    for j in range(3):
        with m.repere((j-1)*.55,.848,.05,.13*j):fut(m,.19,.41+.04*j,j)
    for j in range(4):
        x=-.65+j*.43;m.taille_douce((x,.8715,.34),(.31,.045,.14),LIN,BOIS,coupe=.014)
def lit_cellier(m):
    for x in (-.65,.65):
        for z in (-1.00,1.00):m.taille_douce((x,.39,z),(.14,.78,.14),BRUN,BOIS,coupe=.027)
    m.taille_douce((0,.35,0),(1.52,.20,2.17),BRUN,BOIS,coupe=.039)
    m.taille_douce((0,.53,0),(1.46,.20,2.11),LIN,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.67,.26),(1.48,.16,1.48),BLEU,ÉTOFFE,coupe=.056)
    for j in range(7):
        z=-.34+j*.20
        for i in range(3):
            x=(i-1)*.34;m.face([(x-.12,.755,z),(x,.755,z-.075),(x+.12,.755,z),(x,.755,z+.075)],TERRE,ÉTOFFE)
    for x in (-.30,.30):m.taille_douce((x,.66,-.59),(.55,.18,.40),CRAIE,ÉTOFFE,coupe=.067)
    m.taille_douce((0,.94,-1.03),(1.42,.64,.12),CLAIR,BOIS,coupe=.04)
    for j in range(5):m.taille_douce(((j-2)*.24,.98,-.958),(.17,.37,.025),BRUN,BOIS,coupe=.021)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.017,z),(w,.033,l),VERT,ÉTOFFE,coupe=.025)
    for s in (-1,1):m.bloc((x+s*(w*.5-.07),y+.037,z),(.042,.008,l-.09),LIN,ÉTOFFE)
    for i in range(8):
        zz=z+(i-3.5)*l*.10
        for j in range(4):
            xx=x+(j-1.5)*w*.19
            m.face([(xx-.11,y+.041,zz),(xx,y+.041,zz+.08),(xx+.11,y+.041,zz),(xx,y+.041,zz-.08)],TERRE if i%2 else LIN,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c8d4c5",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b6c3b0",VITRE)
class BaieSources(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Tonnellerie des sources","Porte du tonnelier",SEUIL,DEHORS,ambiance="boutique",recul=1.60)
    d.plan.update(superpose=True,court="Tonnellerie",largeur_entree=1.38,largeur_sortie=1.38,portee=3.14,accueil=1.32,eclairage={"fond":"adbdb4","ambiant":"d3d5c1","energie":.28,"brume":"aeb8aa","densite":.002,"lueur":.31})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"ced0b8",.86),(1,H,U-.19,"d7cdb5",.76)):
        sx=2.183411063/2.26;sz=10.884413804/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.183411063,2.826832730,ferme=True,couleur="a13d39",modele="PorteSources"));continue
                typ="clos" if (i+4*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieSources(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Sources{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,16.076088538,sx),ton=col,lambris=lambris,bois=BRUN)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,16.076088538,sx),ton=col,lambris=lambris,bois=BRUN)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,10.884413804,sz),ton=col,lambris=lambris,bois=BRUN)
    # Separate finish cap: no collision or historical wall panel change.
    m=d.lot("Pans");low=H+U-.192;high=H+U-.147;ep=.244
    for z in (F,R):m.bloc((0,(low+high)*.5,z),(2*B+ep,high-low,ep),"d7cdb5",CHAUX)
    for x in (-B,B):m.bloc((x,(low+high)*.5,(F+R)*.5),(ep,high-low,R-F-ep),"d7cdb5",CHAUX)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("aeb6a4","c0beaa","b8b2a1","a1ad9e"),module=(.76,.58),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.78,3.78,-8.19,1.53),teinte=BRUN,lames=("a6a18c","b5a68b","908c78","a79c86"))
    # Sconces moved to solid pilasters; their original lights follow.
    for i,(dx,dy,z) in enumerate(((-.75,-.125,-9.943),(-.625,0,-9.943))):
        pose=d.plan["series"]["SerieAppliqueEscalier_0"][i];dz=z-pose[2]
        pose[:3]=[pose[0]+dx,pose[1]+dy,z]
        light=d.plan["lumieres"][i];light[:3]=[light[0]+dx,light[1]+dy,light[2]+dz]
    def meuble(n,xyz,a,f,dim,station=None):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));
        if station:d.repere(station[0],station[1],station[2],y)
    meuble("RayonsDouelles",(-6.40,0,-3.14),-pi/2,rayons_douelles,(2.88,2.49,.81),("Douelles",-4.97,-3.14))
    meuble("RackCouches",(6.34,0,-3.14),pi/2,rack_couches,(2.81,1.81,1.02),("Futs couches",4.92,-3.14))
    meuble("Comptoir",(0,0,-3.18),0,comptoir,(1.95,1.42,.95),("Echantillons",0,-2.05))
    # Trois banques reutilisees sans dupliquer la geometrie de chaque tonneau.
    for i,(x,z) in enumerate(((-4.4,-5.70),(-5.56,-5.70),(-6.67,-5.70),(4.30,-5.70),(5.48,-5.70),(6.63,-5.70))):
        meuble("FutMarche",(x,0,z),.41*i,fut_marche,(.90,.96,.90))
    d.repere("Futs de marche",-4.45,-4.76);d.repere("Rang de futs",4.45,-4.76)
    for i,x in enumerate((-1.08,1.08)):
        meuble("Cuve",(x,0,-6.10),.3*i,cuve,(1.27,.64,1.27))
    d.repere("Cuves",0,-4.99)
    meuble("EtabliDouelles",(-4.39,H,-3.55),0,etabli_douelles,(3.0,1.07,1.24),("Assemblage",-4.39,-2.31))
    meuble("RayonsDouelles",(-6.37,H,-5.73),-pi/2,rayons_douelles,(2.88,2.49,.81),("Bois",-4.98,-5.73))
    meuble("PanneauCercles",(0,H,-5.82),0,panneau_cercles,(2.47,2.47,.51),("Gabarits",0,-4.55))
    meuble("LitCellier",(5.65,H,-3.20),0,lit_cellier,(1.56,1.29,2.19),("Logis",4.20,-3.20))
    for i,(x,z) in enumerate(((2.9,-6.23),(3.8,-6.23),(4.7,-6.23),(5.6,-6.23),(6.5,-6.23))):meuble("FutCellier",(x,H,z),.23*i,fut_cellier,(.66,.74,.66))
    d.repere("Cellier",4.70,-5.30,H)
    for i,(x,z) in enumerate(((-2.37,-6.65),(-1.18,-6.65))):meuble("FutCouche",(x,H,z),.13*i,fut_couche,(1.0,1.0,.95))
    d.repere("Futs en attente",-1.8,-5.43,H)
    m=d.lot("TapisVente");tapis(m,0,0,-1.4,2.16,1.78);tapis(m,-4.40,0,-3.38,1.38,2.83);tapis(m,4.40,0,-3.38,1.38,2.83)
    m=d.lot("TapisHaut");tapis(m,-4.39,H,-3.55,3.26,2.49);tapis(m,4.2,H,-3.2,1.16,2.73)
    for y,ceil,poses in ((0,H-.27,((-5.1,-3.20,1.46),(0,-3.18,1.52),(5.1,-3.16,1.49),(-4.5,-5.7,1.37),(4.5,-5.7,1.37),(0,-6.0,1.24))), (H,H+U-.25,((-4.39,-3.55,1.47),(-5.7,-5.73,1.23),(0,-5.05,1.2),(4.7,-3.2,1.10),(4.7,-6.23,1.24)))):
        for x,z,e in poses:
            if y==H and x==-5.7:x+=.20
            suspension(d,x,z,ceil-.47,ceil+(.098 if y==H else 0),taille=.38,teinte="f7e4bf",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.43),(-4.3,1.2,-3.28),69,0),("douelles",(-4.97,1.67,-3.14),(-6.40,1.30,-3.14),61,0),("rack",(4.92,1.67,-3.14),(6.34,1.12,-3.14),62,0),("comptoir",(0,1.67,-2.05),(0,.95,-3.18),61,0),("futs",(-4.45,1.67,-4.76),(-5.56,.60,-5.7),62,0),("rang",(4.45,1.67,-4.76),(5.48,.60,-5.7),62,0),("cuves",(0,1.67,-4.99),(0,.40,-6.10),64,0),("assemblage",(-4.39,H+1.67,-2.31),(-4.39,H+1.0,-3.55),62,1),("bois",(-4.98,H+1.67,-5.73),(-6.37,H+1.33,-5.73),61,1),("gabarits",(0,H+1.67,-4.55),(0,H+1.38,-5.82),62,1),("logis",(4.20,H+1.67,-3.20),(5.65,H+.82,-3.20),62,1),("cellier",(4.70,H+1.67,-5.30),(4.70,H+.46,-6.23),60,1),("attente",(-1.8,H+1.67,-5.43),(-1.8,H+.57,-6.65),61,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["vues"]["montee"][0]=-4.716;d.plan["vues"]["descente"][0]=4.746
    d.plan["parcours"]=[[0,-2.05],[-3.4,-2.05],[-4.97,-2.05],[-4.97,-3.14],[-4.45,-4.76],[-3.35,-4.76],[-3.35,-6.9],[-4.716,-6.9],[-4.716,-8.19],[-3.78,-8.19],[3.78,-8.19,H],[4.746,-8.19,H],[4.746,-7.05,H],[2.2,-7.05,H],[2.2,-5.30,H],[4.70,-5.30,H],[4.2,-4.70,H],[4.2,-3.2,H],[4.2,-2.30,H],[0,-2.30,H],[-4.39,-2.31,H],[-2.15,-2.31,H],[-2.15,-4.55,H],[-1.80,-5.43,H],[-3.7,-5.43,H],[-4.98,-5.73,H],[-3.7,-5.43,H],[-3.7,-4.55,H],[0,-4.55,H],[2.2,-4.55,H],[2.2,-7.05,H],[4.746,-7.05,H],[4.746,-8.19,H],[3.78,-8.19,H],[-3.78,-8.19],[-4.716,-8.19],[-4.716,-6.90],[-3.35,-6.90],[-3.35,-4.76],[0,-4.99],[3.35,-4.76],[4.45,-4.76],[4.92,-3.14],[4.92,-2.05],[3.4,-2.05],[0,-1.32]]
    return d
def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.1,5.8),12.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
    print("Instancing",[(n,len(ts)) for n,ts in piece.plan["series"].items() if len(ts)>1],flush=True)
if __name__=="__main__":main()
