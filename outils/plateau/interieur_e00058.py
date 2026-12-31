"""E00058 - Cabinet des saisons. Erudit prive invente, pas commerce ni cartographe.
Volumes anonymes, motifs botaniques originaux, mobilier de lecture et logis.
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
CLE="e00058";SCENE="E00058";ID=100058
H=4.073525186;U=3.308608861;B=5.45;F=-7.42;R=-.19
SEUIL=(2497.058928986,1225.138287659);DEHORS=(.535532055,-.844514901)
NOIX="765f50";PIN="b19e83";BLEU="526c83";BLEUFONCE="46576f";CREME="dbd7c6";LIN="c6bda8";SAUGE="879f92";VERT="537970";ROUGE="b17b76";OR="b8a270";NOIR="4e575a";PAPIER="e0d7b6"
TONS=(BLEU,VERT,ROUGE,NOIX,SAUGE,OR)
def livre(m,w=.09,h=.32,d=.23,k=0):
    col=TONS[k%6]
    m.taille_douce((0,h*.5,0),(w,h,d),col,BOIS,coupe=min(.012,w*.14))
    m.bloc((0,h*.5,-.016),(w*.76,h*.89,d*.93),PAPIER,ÉTOFFE)
    m.taille_douce((0,h*.5,d*.48),(w*1.01,h,.049),col,BOIS,coupe=.008)
    for y in (.16*h,.77*h):m.bloc((0,y,d*.51),(w*.87,.018,.012),OR,LAITON)
    m.bloc((0,h*.46,d*.513),(w*.67,h*.15,.009),LIN,BOIS)
    for j in range(2):m.bloc((0,h*.43+j*h*.055,d*.52),(w*.44,.008,.006),NOIR,BOIS)
def livre_ouvert(m,w=.52,d=.36):
    m.taille_douce((0,.027,0),(w,.054,d),BLEUFONCE,BOIS,coupe=.017)
    for s in (-1,1):
        x=s*w*.25
        for i in range(3):m.taille_douce((x,.054+i*.008,0),(w*.47,.019,d*.94),PAPIER,ÉTOFFE,coupe=.008)
        for j in range(5):
            zz=(j-2)*d*.14;m.bloc((x,.085,zz),(w*.31,.005,.009),NOIX,BOIS)
    m.courbe([(0,.087,-d*.42),(0,.087,0),(0,.086,d*.46)],.007,ROUGE,ÉTOFFE,5)
def feuille_planche(m,x,y,z,w,h,col=VERT):
    pts=[(x,y-h*.51,z),(x-w*.44,y-h*.18,z+.014),(x-w*.50,y+h*.09,z+.018),(x,y+h*.49,z),(x+w*.48,y+h*.09,z+.012),(x+w*.41,y-h*.17,z+.015)]
    for i in range(len(pts)):m.face([pts[i],pts[(i+1)%len(pts)],(x,y,z+.027)],col,BOIS)
    m.poutre((x,y-h*.43,z+.004),(x,y+h*.40,z+.005),.006,OR,BOIS)
def panneau_saisons(m):
    # Planches botaniques inventees, quatre feuilles et deux rosettes.
    m.taille_douce((0,1.34,0),(1.80,2.14,.11),NOIX,BOIS,coupe=.037)
    m.bloc((0,1.34,.067),(1.61,1.94,.04),CREME,BOIS)
    for j in range(2):
        for i in range(2):
            x=(i-.5)*.69;y=.93+j*.76
            m.taille_douce((x,y,.095),(.57,.61,.018),PAPIER,BOIS,coupe=.011)
            if i==0:feuille_planche(m,x,y+.035,.109,.33,.41,VERT if j else SAUGE)
            else:
                for k in range(6):
                    a=k*tau/6;feuille_planche(m,x+.11*cos(a),y+.08+.11*sin(a),.11,.12,.17,ROUGE if j else BLEU)
                m.disque(x,y+.08,.142,.043,OR,BOIS,14,.01)
            m.bloc((x,y-.235,.111),(.31,.016,.009),NOIX,BOIS)
    m.poutre((0,.38,.096),(0,2.29,.096),.018,OR,BOIS)
def bibliotheque(m):
    w=2.76;h=2.83
    for x in (-1.28,1.28):
        m.taille_douce((x,h*.5,0),(.17,h,.74),NOIX,BOIS,coupe=.034)
        m.taille_douce((x,.12,0),(.25,.23,.79),NOIR,BOIS,coupe=.029)
    m.bloc((0,1.43,-.34),(2.52,2.71,.07),BLEUFONCE,BOIS)
    for row,y in enumerate((.21,.86,1.51,2.16,2.78)):
        m.taille_douce((0,y,0),(w,.11,.79),PIN,BOIS,coupe=.03)
        m.bloc((0,y-.045,.397),(w-.06,.05,.028),NOIX,BOIS)
        if row<4:
            # Rythme irregulier de formats et quelques volumes couches.
            for i in range(16):
                x=-1.18+i*.149
                if (i+row*2)%7==0:
                    with m.repere(x,y+.06,.01,.0):livre(m,.12,.25+.05*(i%3),.40,i+row)
                elif (i+row)%5==0:continue
                else:
                    with m.repere(x,y+.06,.045,.04*((i+row)%3-1)):livre(m,.085+.014*(i%3),.27+.055*((i+row)%4),.28+.03*(i%2),i+row)
    for j in range(7):m.disque((j-3)*.33,2.75,.423,.034,OR,LAITON,12,.018)
def fauteuil_lire(m):
    for x in (-.43,.43):
        for z in (-.39,.39):m.taille_douce((x,.29,z),(.14,.58,.14),NOIX,BOIS,coupe=.026)
        m.courbe([(x,.55,-.39),(x,.91,-.44),(x*.86,1.38,-.50)],.083,NOIX,BOIS,8)
    m.taille_douce((0,.58,0),(1.04,.18,.98),SAUGE,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.97,-.43),(1.02,.76,.19),BLEU,ÉTOFFE,coupe=.091)
    for j in range(3):
        x=(j-1)*.27;m.poutre((x,.67,-.32),(x,1.26,-.32),.014,LIN,ÉTOFFE)
    for s in (-1,1):
        m.poutre((s*.44,.58,.29),(s*.44,.92,.29),.076,NOIX,BOIS)
        m.courbe([(s*.44,.90,.31),(s*.46,.94,.10),(s*.43,.97,-.41)],.064,PIN,BOIS,8)
def table_lecture(m):
    for x in (-.92,.92):
        for z in (-.41,.41):m.poutre((x,.025,z),(x*.94,.83,z),.14,NOIX,BOIS)
        m.poutre((x,.28,-.45),(x,.28,.45),.10,NOIX,BOIS)
    m.taille_douce((0,.87,0),(2.35,.17,1.20),PIN,BOIS,coupe=.065)
    m.taille_douce((-.30,.964,0),(1.41,.028,.91),SAUGE,ÉTOFFE,coupe=.022)
    with m.repere(-.29,.98,.12,.12):livre_ouvert(m,.61,.44)
    with m.repere(.64,.98,-.10,.09):livre(m,.13,.34,.23,3)
    m.taille_douce((.72,.996,.29),(.34,.05,.23),PAPIER,BOIS,coupe=.013)
    m.poutre((.59,1.025,.23),(.86,1.06,.36),.012,NOIX,BOIS)
    m.fut((-.91,.981,-.18),(-.91,1.085,-.18),.049,.053,NOIR,ÉMAIL,16)
    m.bloc((0,.31,0),(2.05,.11,.83),NOIX,BOIS)
    for j in range(3):
        with m.repere((j-1)*.59,.374,0,.15*j):livre(m,.18,.50,.40,j)
def tisaniere(m):
    for x in (-.36,.36):
        for z in (-.31,.31):m.poutre((x,.025,z),(x,.73,z),.09,NOIX,BOIS)
    m.taille_douce((0,.74,0),(.94,.15,.86),PIN,BOIS,coupe=.055)
    m.fut((-.18,.82,0),(-.18,.92,0),.10,.14,CREME,ÉMAIL,18)
    m.fut((-.18,.92,0),(-.18,1.10,0),.14,.08,ROUGE,ÉMAIL,18)
    cercle(m,(-.18,1.10,0),(1,0,0),(0,0,1),.08,.015,OR,ÉMAIL,18)
    m.courbe([(-.05,.96,0),(.05,1.00,0),(.04,1.08,0),(-.11,1.09,0)],.017,OR,ÉMAIL,7)
    m.fut((-.31,1.00,0),(-.43,1.09,.015),.045,.027,ROUGE,ÉMAIL,12)
    for i,z in enumerate((-.20,.22)):
        m.fut((.20,.822,z),(.20,.846,z),.123,.123,CREME,ÉMAIL,18)
        m.fut((.20,.847,z),(.20,.97,z),.068,.080,CREME,ÉMAIL,16)
        cercle(m,(.20,.972,z),(1,0,0),(0,0,1),.079,.012,OR,ÉMAIL,18)
        m.courbe([(.27,.88,z),(.33,.9,z),(.33,.94,z),(.27,.95,z)],.013,CREME,ÉMAIL,6)
def calendrier_sculpture(m):
    # Calendrier saisonnier fictif: cercle en bois, quatre panneaux de motifs, aucun texte connu.
    m.taille_douce((0,.11,0),(.71,.22,.59),NOIX,BOIS,coupe=.048)
    m.poutre((0,.23,0),(0,.99,0),.11,PIN,BOIS)
    cercle(m,(0,1.16,0),(1,0,0),(0,1,0),.42,.045,NOIX,BOIS,28)
    for j in range(4):
        a=j*tau/4;b=(j+1)*tau/4
        m.face([(0,1.16,.035),(.40*cos(a),1.16+.40*sin(a),.035),(.40*cos(b),1.16+.40*sin(b),.035)],TONS[j],BOIS)
        x=.26*cos((a+b)*.5);y=1.16+.26*sin((a+b)*.5)
        feuille_planche(m,x,y,.048,.12,.16,CREME)
    m.poutre((0,1.16,.06),(.17,1.46,.06),.022,OR,LAITON)
    m.boule((0,1.16,.07),(.046,.046,.026),OR,LAITON,12,6)
def commode_etude(m):
    for x in (-.77,.77):m.taille_douce((x,.60,0),(.14,1.20,.66),NOIX,BOIS,coupe=.03)
    m.bloc((0,.60,-.30),(1.48,1.09,.08),BLEUFONCE,BOIS)
    m.taille_douce((0,1.21,0),(1.73,.14,.71),PIN,BOIS,coupe=.043)
    for row,y in enumerate((.27,.67,1.01)):
        for j,x in enumerate((-.37,.37)):
            m.taille_douce((x,y,.32),(.69,.31,.06),NOIX if row%2 else PIN,BOIS,coupe=.021)
            cercle(m,(x,y,.36),(1,0,0),(0,1,0),.048,.013,OR,LAITON,12)
    for j in range(3):
        x=-.60+j*.24
        with m.repere(x,1.291,-.04,.12*j):livre(m,.13,.24+.05*j,.30,j)
    m.taille_douce((.43,1.32,.04),(.43,.06,.36),PAPIER,BOIS,coupe=.018)
def lit_saisons(m):
    for x in (-.55,.55):
        for z in (-1.01,1.01):m.taille_douce((x,.39,z),(.14,.78,.14),NOIX,BOIS,coupe=.027)
    m.taille_douce((0,.35,0),(1.30,.20,2.17),NOIX,BOIS,coupe=.039)
    m.taille_douce((0,.53,0),(1.27,.20,2.11),LIN,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.67,.26),(1.28,.16,1.48),BLEU,ÉTOFFE,coupe=.056)
    for j in range(7):
        z=-.34+j*.20
        for i in range(3):
            x=(i-1)*.30;m.face([(x-.11,.755,z),(x,.755,z-.075),(x+.11,.755,z),(x,.755,z+.075)],CREME,ÉTOFFE)
    m.taille_douce((0,.66,-.59),(.83,.19,.40),CREME,ÉTOFFE,coupe=.067)
    m.taille_douce((0,.94,-1.03),(1.19,.64,.12),NOIX,BOIS,coupe=.04)
    for j in range(4):m.taille_douce(((j-1.5)*.24,.98,-.958),(.17,.37,.025),SAUGE,BOIS,coupe=.021)
def tapis(m,x,y,z,w,l,col=BLEU):
    m.taille_douce((x,y+.017,z),(w,.033,l),col,ÉTOFFE,coupe=.025)
    for s in (-1,1):m.bloc((x+s*(w*.5-.07),y+.037,z),(.042,.008,l-.09),LIN,ÉTOFFE)
    for i in range(8):
        zz=z+(i-3.5)*l*.10
        for j in range(3):
            xx=x+(j-1)*w*.24;m.face([(xx-.105,y+.041,zz),(xx,y+.041,zz+.08),(xx+.105,y+.041,zz),(xx,y+.041,zz-.08)],OR if i%2 else CREME,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c8d0d0",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b4c1cc",VITRE)
class BaieSaisons(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Cabinet des saisons","Porte du cabinet prive",SEUIL,DEHORS,ambiance="boutique",recul=1.40)
    d.plan.update(superpose=True,court="Cabinet",largeur_entree=1.03,largeur_sortie=1.03,portee=2.64,accueil=1.23,eclairage={"fond":"bdc8c0","ambiant":"d3d5c7","energie":.28,"brume":"b8c2bb","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"ced5ca",.84),(1,H,U-.19,"d7ccb8",.76)):
        sx=1.623433322/2.26;sz=8.174345043/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.623433322,2.917107877,ferme=True,couleur="a13d39",modele="PorteSaisons"));continue
                typ="clos" if (i+4*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieSaisons(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Saisons{niveau}{int(j%2)}"+typ.title(),BLEU))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,11.953066584,sx),ton=col,lambris=lambris,bois=NOIX)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,11.953066584,sx),ton=col,lambris=lambris,bois=NOIX)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,8.174345043,sz),ton=col,lambris=lambris,bois=NOIX)
    sol(d,-B,B,F,R,mat=BOIS,teintes=("b1a78f","b7ac95","c0b49c","a6a18e"),module=(1.61,.39),joindre=.009)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.64,3.64,-5.90,1.51),teinte=NOIX,lames=("a6a18c","b5a68b","908c78","a79c86"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("Bibliotheque",(-4.42,0,-2.70),-pi/2,bibliotheque,(2.80,2.87,.82),("Volumes",-3.03,-2.70))
    meuble("Bibliotheque",(4.42,0,-2.70),pi/2,bibliotheque,(2.80,2.87,.82),("Ouvrages",3.03,-2.70))
    meuble("TableLecture",(0,0,-2.78),0,table_lecture,(2.39,1.37,1.23),("Lecture",0,-1.50))
    meuble("FauteuilLire",(2.65,0,-4.45),-.65,fauteuil_lire,(1.28,1.36,1.32),("Fauteuil",1.55,-4.45))
    meuble("Tisaniere",(-2.70,0,-4.45),0,tisaniere,(.98,1.16,.89),("Pause",-1.67,-4.45))
    d.serie("PanneauSaisons",(.70,.20,-5.05),0,panneau_saisons)
    m=d.lot("TapisLecture");tapis(m,0,0,-2.78,2.89,2.18);tapis(m,-2.70,0,-4.35,1.38,1.30,SAUGE);tapis(m,2.65,0,-4.35,1.42,1.30,SAUGE)
    meuble("Bibliotheque",(-4.43,H,-3.02),-pi/2,bibliotheque,(2.80,2.87,.82),("Notes",-3.00,-3.02))
    meuble("TableLecture",(-.20,H,-2.88),0,table_lecture,(2.39,1.37,1.23),("Etude",-.20,-1.53))
    meuble("LitSaisons",(3.88,H,-2.85),0,lit_saisons,(1.34,1.29,2.19),("Logis",2.55,-2.85))
    meuble("CommodeEtude",(-2.28,H,-4.39),0,commode_etude,(1.78,1.67,.75),("Carnets",-2.28,-3.37))
    meuble("CalendrierSculpture",(1.48,H,-4.35),0,calendrier_sculpture,(.86,1.64,.64),("Calendrier",1.48,-3.35))
    m=d.lot("TapisHaut");tapis(m,-.20,H,-2.88,2.78,2.18,SAUGE);tapis(m,2.55,H,-2.85,1.17,2.80)
    for y,ceil,poses in ((0,H-.27,((-3.05,-2.70,1.49),(0,-2.78,1.52),(3.05,-2.70,1.49),(2.4,-4.19,1.20),(-2.39,-4.32,1.21))), (H,H+U-.25,((-3.00,-3.02,1.45),(-.20,-2.88,1.52),(2.55,-2.85,1.10),(-2.28,-4.39,1.28),(1.48,-4.35,1.20)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="f7edce",niveau=e,rayon=4.7)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.40),(-3.1,1.3,-2.70),68,0),("volumes",(-3.03,1.67,-2.70),(-4.42,1.41,-2.70),62,0),("ouvrages",(3.03,1.67,-2.70),(4.42,1.41,-2.70),62,0),("lecture",(0,1.67,-1.50),(0,1.04,-2.78),64,0),("fauteuil",(1.55,1.67,-4.45),(2.65,.89,-4.45),62,0),("pause",(-1.67,1.67,-4.45),(-2.70,.99,-4.45),62,0),("planches",(.09,1.67,-4.15),(.70,1.41,-5.05),64,0),("notes",(-3.00,H+1.67,-3.02),(-4.43,H+1.41,-3.02),61,1),("etude",(-.20,H+1.67,-1.53),(-.20,H+1.08,-2.88),62,1),("logis",(2.55,H+1.67,-2.85),(3.88,H+.82,-2.85),62,1),("carnets",(-2.28,H+1.67,-3.37),(-2.28,H+1.28,-4.39),62,1),("calendrier",(1.48,H+1.67,-3.35),(1.48,H+1.22,-4.35),61,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["vues"]["montee"][0]=-4.576;d.plan["vues"]["descente"][0]=4.606
    d.plan["parcours"]=[[0,-1.50],[-3.03,-1.50],[-3.03,-2.70],[-3.60,-3.35],[-3.60,-4.42],[-4.576,-4.42],[-4.576,-5.90],[-3.64,-5.90],[3.64,-5.90,H],[4.606,-5.90,H],[4.606,-4.66,H],[2.65,-4.66,H],[2.55,-2.85,H],[2.55,-1.40,H],[-.20,-1.53,H],[-3.00,-1.53,H],[-3.00,-3.02,H],[-2.28,-3.37,H],[-3.00,-3.02,H],[-3.00,-1.53,H],[-.20,-1.53,H],[2.55,-1.40,H],[2.55,-3.35,H],[1.48,-3.35,H],[2.55,-3.35,H],[2.65,-4.66,H],[4.606,-4.66,H],[4.606,-5.90,H],[3.64,-5.90,H],[-3.64,-5.90],[-4.576,-5.90],[-4.576,-4.42],[-3.60,-4.42],[-3.60,-3.35],[-3.03,-2.70],[-3.03,-1.50],[-1.67,-1.50],[-1.67,-4.45],[.09,-4.15],[1.55,-4.45],[1.55,-1.50],[3.03,-1.50],[3.03,-2.70],[3.03,-1.50],[0,-1.23]]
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
