"""E00063 : laverie de quartier et logis, invention non canonique."""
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
CLE="e00063";SCENE="E00063";ID=100063
H=4.414502053;U=3.405879778;B=6.21;F=-12.0;R=-.19
SEUIL=(2928.189244232,1225.098229980);DEHORS=(.296208192,-.955123399)
OAK="846348";PINE="c8aa79";SLATE="627b83";SEA="729f99";TEAL="426d72";LIN="e4d7b8";WHITE="e1dfd3";ROSE="ac786d";IRON="50565c";COP="ba7950";STONE="767d77"
def wash_tub(m):
    # Faceted stave tub with actual hollow upper volume and blue water, decorative only.
    for i in range(24):
        a=i*tau/24;b=(i+1)*tau/24; r=.83; r2=.66
        m.face([(r2*cos(a),.12,r2*sin(a)),(r2*cos(b),.12,r2*sin(b)),(r*cos(b),.90,r*sin(b)),(r*cos(a),.90,r*sin(a))],PINE if i%3 else OAK,BOIS)
        m.face([(.72*cos(a),.90,.72*sin(a)),(.72*cos(b),.90,.72*sin(b)),(.57*cos(b),.23,.57*sin(b)),(.57*cos(a),.23,.57*sin(a))],OAK,BOIS)
        m.face([(r*cos(a),.90,r*sin(a)),(r*cos(b),.90,r*sin(b)),(.72*cos(b),.90,.72*sin(b)),(.72*cos(a),.90,.72*sin(a))],PINE,BOIS)
    for y,r in ((.22,.69),(.70,.788),(.91,.817)):cercle(m,(0,y,0),(1,0,0),(0,0,1),r,.036,IRON,FER,28)
    for i in range(28):
        a=i*tau/28;b=(i+1)*tau/28;m.face([(0,.68,0),(.66*cos(a),.68,.66*sin(a)),(.66*cos(b),.68,.66*sin(b))],SEA,VITRE)
    for i in range(6):
        a=i*tau/6;cercle(m,(.27*cos(a),.683,.27*sin(a)),(1,0,0),(0,0,1),.115,.012,WHITE,VITRE,12)
    m.taille_douce((.25,.78,.26),(.50,.21,.34),LIN,ÉTOFFE,coupe=.07)
    m.poutre((-.48,.23,.46),(-.48,.96,.46),.052,COP,LAITON)
def rinsing_board(m):
    for x in (-.68,.68):
        for z in (-.38,.38):m.taille_douce((x,.39,z),(.15,.78,.15),PINE,BOIS,coupe=.028)
    m.taille_douce((0,.80,0),(1.60,.14,.94),OAK,BOIS,coupe=.045)
    for i in range(13):
        z=(i-6)*.059;m.poutre((-.66,.89,z),(.66,.89,z),.023,PINE,BOIS)
    m.taille_douce((-.30,.99,-.10),(.63,.18,.55),WHITE,ÉTOFFE,coupe=.06)
    m.taille_douce((.49,.95,.25),(.23,.084,.13),LIN,ÉMAIL,coupe=.025)
def baskets(m):
    # Nested oval woven containers, handles and folded linen.
    for x,z,k in ((-.48,0,0),(.51,.13,1)):
        for y in range(7):
            r=.34+y*.014
            cercle(m,(x,.08+y*.076,z),(1,0,0),(0,0,1),r,.027,OAK if y%2 else PINE,BOIS,20)
        for i in range(16):
            a=i*tau/16;m.poutre((x+.32*cos(a),.06,z+.32*sin(a)),(x+.43*cos(a+.07),.61,z+.43*sin(a+.07)),.018,PINE,BOIS)
        for i in range(2):
            s=(-1)**i;m.courbe([(x+s*.2,.58,z-.32),(x+s*.24,.80,z),(x+s*.20,.58,z+.32)],.027,OAK,BOIS,8)
        m.taille_douce((x,.41,z),(.56,.29,.47),LIN if k else ROSE,ÉTOFFE,coupe=.075)
def drying_frame(m):
    for x in (-1.20,1.20):
        m.taille_douce((x,1.09,0),(.13,2.18,.13),OAK,BOIS,coupe=.024)
        m.poutre((x,.09,-.46),(x,.09,.46),.09,OAK,BOIS)
        m.poutre((x,.12,-.36),(x,1.01,0),.052,PINE,BOIS)
    for y in (.95,2.04):m.poutre((-1.20,y,0),(1.20,y,0),.05,PINE,BOIS)
    for j,(w,h,col) in enumerate(((.70,.96,WHITE),(.62,.65,SEA),(.47,.80,ROSE))):
        x=-.77+j*.79
        for i in range(8):
            xa=x-w/2+i*w/8;xb=xa+w/8;za=.06*sin(i*pi/2);zb=.06*sin((i+1)*pi/2)
            m.face([(xa,2.02,0),(xb,2.02,0),(xb,2.02-h,zb),(xa,2.02-h,za)],col,ÉTOFFE)
            m.face([(xa,2.02-h+.09,za+.004),(xb,2.02-h+.09,zb+.004),(xb,2.02-h+.13,zb+.004),(xa,2.02-h+.13,za+.004)],LIN,ÉTOFFE)
        for s in (-1,1):m.taille_douce((x+s*w*.33,2.03,.024),(.046,.13,.06),COP,BOIS,coupe=.009)
def folding_counter(m):
    for x in (-1,1):
        for z in (-.39,.39):m.poutre((x,.04,z),(x,.87,z),.14,OAK,BOIS)
    m.taille_douce((0,.89,0),(2.36,.16,1.05),PINE,BOIS,coupe=.048)
    m.bloc((0,.27,0),(2.14,.11,.86),OAK,BOIS)
    for x,z,col,n in ((-.65,.10,LIN,4),(.02,-.20,SEA,3),(.72,.16,ROSE,2)):
        for j in range(n):m.taille_douce((x,.98+j*.09,z),(.51,.085,.38),col if j%2 else WHITE,ÉTOFFE,coupe=.035)
        m.courbe([(x-.22,.940+n*.09,z-.12),(x,.940+n*.09,z-.13),(x+.22,.940+n*.09,z-.12)],.009,TEAL,ÉTOFFE,6)
    # Deux petits paniers sur le rayon bas, sans traverser le plateau de pliage.
    debut=len(m.sommets)
    with m.repere(.28,.34,0):baskets(m)
    base=min(v[2] for v in m.sommets[debut:])
    for i in range(debut,len(m.sommets)):
        v=m.sommets[i]
        m.sommets[i]=(.52*(v[0]-.28),.52*v[1],.324+.52*(v[2]-base))
def linen_hutch(m):
    for x in (-1.10,1.10):m.taille_douce((x,1.23,0),(.14,2.46,.76),TEAL,BOIS,coupe=.029)
    m.bloc((0,1.23,-.33),(2.1,2.42,.09),OAK,BOIS)
    for k,y in enumerate((.17,.73,1.30,1.89,2.41)):
        m.taille_douce((0,y,0),(2.32,.11,.83),PINE,BOIS,coupe=.022)
        if k<4:
            for i,x in enumerate((-.68,0,.68)):
                n=2+(i+k)%3
                for j in range(n):m.taille_douce((x,y+.10+j*.084,.05),(.56,.08,.51),(LIN,WHITE,ROSE,SEA)[(i+k)%4],ÉTOFFE,coupe=.028)
    for i in range(8):m.disque((i-3.5)*.24,2.39,.43,.035,COP,LAITON,10,.014)
def chair(m):
    for x in (-.32,.32):
        for z in (-.29,.29):m.poutre((x,.04,z),(x,.45,z),.09,OAK,BOIS)
        m.poutre((x,.44,-.29),(x,.97,-.31),.075,PINE,BOIS)
    m.taille_douce((0,.49,0),(.76,.14,.70),SEA,ÉTOFFE,coupe=.06)
    for i in range(4):m.poutre((-.30,.62+i*.102,-.31),(.30,.62+i*.102,-.31),.048,OAK,BOIS)
def logis_bed(m):
    for x in (-.67,.67):
        for z in (-.98,.98):m.taille_douce((x,.40,z),(.14,.80,.14),TEAL,BOIS,coupe=.028)
    m.taille_douce((0,.39,0),(1.53,.20,2.19),OAK,BOIS,coupe=.045)
    m.taille_douce((0,.58,0),(1.48,.20,2.13),LIN,ÉTOFFE,coupe=.060)
    m.taille_douce((0,.73,.27),(1.47,.15,1.51),SEA,ÉTOFFE,coupe=.067)
    for j in range(8):m.bloc((0,.81,-.33+j*.18),(1.36,.012,.037),WHITE,ÉTOFFE)
    for x in (-.38,.38):m.taille_douce((x,.73,-.60),(.58,.17,.42),WHITE,ÉTOFFE,coupe=.059)
    m.taille_douce((0,1.00,-1.03),(1.44,.69,.13),TEAL,BOIS,coupe=.047)
    for i in range(5):m.taille_douce(((i-2)*.23,1.02,-.953),(.16,.42,.025),PINE,BOIS,coupe=.019)
def table_meal(m):
    for x in (-.66,.66):
        for z in (-.35,.35):m.poutre((x,0.02,z),(x,.73,z),.12,OAK,BOIS)
    m.taille_douce((0,.78,0),(1.60,.15,.96),PINE,BOIS,coupe=.060)
    m.taille_douce((0,.866,0),(.78,.026,.87),ROSE,ÉTOFFE,coupe=.021)
    for x in (-.43,.43):
        m.fut((x,.856,.10),(x,.885,.10),.17,.20,WHITE,ÉMAIL,16)
        m.fut((x,.856,-.24),(x,.985,-.24),.060,.073,TEAL,ÉMAIL,12)
    m.fut((0,.86,0),(0,1.09,0),.11,.075,COP,ÉMAIL,18)
def panneau_linge(m):
    m.taille_douce((0,1.24,0),(2.55,1.93,.12),TEAL,BOIS,coupe=.042)
    m.bloc((0,1.24,.071),(2.36,1.76,.04),PINE,BOIS)
    for i in range(5):
        x=(i-2)*.44;m.taille_douce((x,1.57,.108),(.31,.50,.045),(LIN,WHITE,SEA,ROSE,TEAL)[i],ÉTOFFE,coupe=.027)
        m.boule((x,1.91,.132),(.032,.032,.029),IRON,FER,10,5)
    for i in range(4):
        x=(i-1.5)*.52;m.poutre((x,.52,.11),(x,.77,.23),.022,COP,LAITON)
def tapis(m,x,y,z,w,l,col):
    m.taille_douce((x,y+.014,z),(w,.026,l),col,ÉTOFFE,coupe=.019)
    for i in range(5):
        zz=z+(i-2)*l*.18;m.bloc((x,y+.030,zz),(w*.92,.012,.066),LIN,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d6d5",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"a8c3c4",VITRE)
class BaieLinge(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Laverie des mouettes","Porte de la laverie",SEUIL,DEHORS,ambiance="boutique",recul=1.43)
    d.plan.update(superpose=True,court="Laverie",largeur_entree=1.11,largeur_sortie=1.11,portee=2.65,accueil=1.26,eclairage={"fond":"a4bbc0","ambiant":"bfd3ce","energie":.30,"brume":"b8ced2","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"c1d1cb",1.14),(1,H,U-.19,"dfd4ba",.74)):
        sx=1.835622229/2.26;sz=12.755862553/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.835622229,3.002868923,ferme=True,couleur=TEAL,modele="PorteLinge"));continue
                typ="clos" if (i+2*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieLinge(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Linge{niveau}{int(j%2)}"+typ.title(),TEAL))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,13.515377828,sx),ton=col,lambris=lambris,bois=TEAL if not niveau else OAK)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,13.515377828,sx),ton=col,lambris=lambris,bois=TEAL if not niveau else OAK)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,12.755862553,sz),ton=col,lambris=lambris,bois=TEAL if not niveau else OAK)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("889e9e","8ca6a6","9fb2af","819a91"),module=(.67,.67),joindre=.013)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.90,3.90,-10.08,1.62),teinte=TEAL,lames=("b2a488","bcaf92","a59477","bda58b"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("LinenHutch",(-4.90,0,-2.62),-pi/2,linen_hutch,(2.38,2.49,.86),("Linge propre",-3.63,-2.62))
    meuble("FoldingCounter",(0,0,-3.04),0,folding_counter,(2.42,1.39,1.08),("Pliage",0,-1.98))
    meuble("Baskets",(4.41,0,-2.44),0,baskets,(1.92,.83,1.07),("Dépôt",3.01,-2.44))
    meuble("WashTub",(-4.45,0,-5.73),0,wash_tub,(1.76,1.05,1.76),("Lavage",-3.10,-5.73))
    meuble("WashTub",(-4.45,0,-7.81),0,wash_tub,(1.76,1.05,1.76),("Rinçage",-3.10,-7.81))
    meuble("RinsingBoard",(-.10,0,-6.18),0,rinsing_board,(1.66,1.14,.98),("Brosse",-.10,-5.14))
    meuble("DryingFrame",(3.98,0,-5.06),pi/2,drying_frame,(2.57,2.20,.98),("Séchage",2.80,-5.06))
    meuble("DryingFrame",(3.98,0,-7.82),pi/2,drying_frame,(2.57,2.20,.98),("Draps",2.80,-7.82))
    d.serie("PanneauLinge",(0,.25,-9.17),0,panneau_linge)
    m=d.lot("TapisAvant");tapis(m,0,0,-2.90,3.22,2.20,TEAL);tapis(m,0,0,-5.73,2.22,2.08,TEAL)
    meuble("LinenHutch",(-4.90,H,-2.95),-pi/2,linen_hutch,(2.38,2.49,.86),("Réserve",-3.63,-2.95))
    meuble("LogisBed",(4.33,H,-2.90),0,logis_bed,(1.57,1.35,2.23),("Couche",3.08,-2.90))
    meuble("TableMeal",(0,H,-3.50),0,table_meal,(1.65,1.12,1.0),("Repas",0,-2.36))
    meuble("Chair",(-1.39,H,-3.50),-pi/2,chair,(.78,1.01,.74),("Assise",-1.39,-2.36))
    meuble("Chair",(1.39,H,-3.50),pi/2,chair,(.78,1.01,.74),("Assise deux",1.39,-2.36))
    meuble("FoldingCounter",(-3.72,H,-6.43),0,folding_counter,(2.42,1.39,1.08),("Repassage",-3.72,-5.35))
    meuble("Baskets",(4.10,H,-6.56),0,baskets,(1.92,.83,1.07),("Linge réservé",4.10,-5.44))
    meuble("LinenHutch",(0,H,-8.07),0,linen_hutch,(2.38,2.49,.86),("Placard",0,-7.00))
    m=d.lot("TapisHaut");tapis(m,0,H,-3.50,3.40,2.60,ROSE);tapis(m,4.0,H,-2.90,1.90,3.0,SEA);tapis(m,0,H,-7.15,2.70,2.1,SEA)
    for y,ceil,poses in ((0,H-.27,((-4.1,-2.66,1.32),(0,-3.04,1.51),(3.44,-2.57,1.35),(-4.1,-7.02,1.35),(0,-6.48,1.33),(3.6,-7.09,1.43))), (H,H+U-.25,((-4,-2.95,1.35),(0,-3.50,1.42),(3.6,-2.90,1.10),(-3.72,-6.43,1.35),(4.10,-6.56,1.35),(0,-6.95,1.20)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="f1e7c9",niveau=e,rayon=4.9)
    views=[("entree",(0,1.67,-1.40),(-3.5,1.4,-3),68,0)]
    for st in d.plan["stations"]:
        n,x,z,y=st[:4]
        if n in ("Montée","Descente"):continue
        targets={"Linge propre":(-4.9,-2.62),"Pliage":(0,-3.04),"Dépôt":(4.41,-2.44),"Lavage":(-4.45,-6.1),"Rinçage":(-4.45,-7.81),"Brosse":(-.1,-6.18),"Séchage":(3.98,-5.06),"Draps":(3.98,-7.82),"Réserve":(-4.9,-2.95),"Couche":(4.33,-2.9),"Repas":(0,-3.5),"Assise":(-1.39,-3.5),"Assise deux":(1.39,-3.5),"Repassage":(-3.72,-6.43),"Linge réservé":(4.10,-6.56),"Placard":(0,-8.07)}
        if n in targets:
            tx,tz=targets[n];views.append((n,(x,y+1.67,z),(tx,y+1.05,tz),64,int(y>0)))
    # Alias des seuls reperes du banc natif non portables; stations et poses inchangees.
    aliases={'dépôt': 'depot', 'rinçage': 'rincage', 'séchage': 'sechage', 'réserve': 'reserve', 'linge_réservé': 'linge_reserve'}
    for n,pos,target,fov,level in views:
        nom=n.lower().replace(" ","_")
        d.vue(aliases.get(nom,nom),pos,target,fov,level)
    d.plan["vues"]["montee"][0]=-4.836;d.plan["vues"]["descente"][0]=4.866
    d.plan["parcours"]=[[0,-1.98],[-3.63,-1.98],[-3.63,-2.62],[-3.10,-4.95],[-3.10,-5.73],[-3.10,-7.81],[-3.10,-4.45],[-5.68,-4.45],[-5.68,-10.08],[-4.836,-10.08],[-3.90,-10.08],[3.90,-10.08,H],[4.866,-10.08,H],[4.866,-8.90,H],[2.5,-8.90,H],[2.5,-7.00,H],[0,-7.00,H],[0,-5.35,H],[-3.72,-5.35,H],[-3.63,-2.95,H],[-3.63,-2.36,H],[0,-2.36,H],[3.08,-2.36,H],[3.08,-2.90,H],[3.08,-5.44,H],[4.10,-5.44,H],[2.50,-5.44,H],[2.5,-8.90,H],[4.866,-8.90,H],[4.866,-10.08,H],[3.90,-10.08,H],[-3.90,-10.08],[-4.836,-10.08],[-5.68,-10.08],[-5.68,-4.45],[-3.10,-4.45],[-3.10,-5.14],[-.10,-5.14],[2.80,-5.14],[2.80,-7.82],[2.80,-5.06],[3.01,-2.44],[3.01,-1.98],[0,-1.26]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,4.9),10.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
