"""E00050 - Relais des trois sentiers, logement-depot de trois aventuriers inventes.
Equipement strictement decoratif: sacs, tenues, plastrons de mannequin non fonctionnels.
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
CLE="e00050";SCENE="E00050";ID=100050
H=4.424559120;U=3.413639014;B=7.36;F=-11.18;R=-.19
SEUIL=(2693.464212189,1217.029764404);DEHORS=(.369098013,-.929390476)
BRUN="745b41";PIN="a38b67";NOIR="4b5051";LIN="d0c3a3";BLEU="52677f";VERT="748970";ROUGE="9b6054";BRONZE="b39a67";CUIR="957251";PAPIER="d1c5a5";ACIER="8d9897";ARDOISE="747e7f"
TONS=(BLEU,VERT,ROUGE)
def sac(m,w=.34,h=.53,d=.22,k=0):
    col=TONS[k%3]
    m.taille_douce((0,h*.50,0),(w,h,d),col,ÉTOFFE,coupe=.052)
    m.taille_douce((0,h*.79,d*.51),(w*.95,h*.33,.045),CUIR,BOIS,coupe=.032)
    m.taille_douce((0,h*.27,d*.55),(w*.69,h*.27,.10),CUIR,BOIS,coupe=.035)
    for s in (-1,1):
        x=s*w*.29
        m.bloc((x,h*.50,d*.58),(.045,h*.91,.022),BRUN,BOIS)
        cercle(m,(x,h*.53,d*.60),(1,0,0),(0,1,0),.033,.009,BRONZE,LAITON,10)
        m.courbe([(x,h*.78,-d*.49),(x,h*.69,-d*.68),(x,h*.39,-d*.76),(x,h*.20,-d*.50)],.021,CUIR,BOIS,6)
    m.courbe([(-w*.15,h,0),(-w*.12,h+.06,0),(w*.12,h+.06,0),(w*.15,h,0)],.017,BRUN,BOIS,6)
def rouleau(m,r=.095,l=.34,k=0):
    m.fut((-l*.5,.10,0),(l*.5,.10,0),r,r,TONS[k%3],ÉTOFFE,18)
    for s in (-1,1):
        x=s*l*.35;cercle(m,(x,.10,0),(0,1,0),(0,0,1),r*.96,.014,CUIR,BOIS,16)
        m.fut((s*l*.50,.10,0),(s*(l*.50+.012),.10,0),r*.25,r*.25,LIN,ÉTOFFE,12)
def caisse(m,w=.59,h=.38,d=.49,k=0):
    m.taille_douce((0,h*.5,0),(w,h,d),PIN,BOIS,coupe=.034)
    for s in (-1,1):
        m.bloc((s*w*.42,h*.5,d*.51),(.065,h,.034),BRUN,BOIS)
        m.bloc((s*w*.42,h*.5,-d*.51),(.065,h,.034),BRUN,BOIS)
    m.taille_douce((0,h+.033,0),(w+.024,.066,d+.025),BRUN,BOIS,coupe=.019)
    m.disque(0,h*.52,d*.53,.038,BRONZE,LAITON,12,.022)
    m.taille_douce((0,h+.071,0),(w*.61,.015,d*.48),TONS[k%3],ÉTOFFE,coupe=.014)
def lanterne_decor(m):
    r=.12;h=.34;n=6
    m.fut((0,.004,0),(0,.045,0),r,r,NOIR,FER,12)
    for i in range(n):
        a=i*tau/n;b=(i+1)*tau/n;P=lambda a,y,rr:(rr*cos(a),y,rr*sin(a))
        m.face([P(a,.045,r),P(b,.045,r),P(b,h*.74,r),P(a,h*.74,r)],LIN,ÉMAIL)
        m.poutre(P(a,.045,r),P(a,h*.74,r),.017,NOIR,FER)
        m.face([P(a,h*.74,r),P(b,h*.74,r),P(b,h*.94,r*.46),P(a,h*.94,r*.46)],BRONZE,FER)
    cercle(m,(0,h+.035,0),(1,0,0),(0,1,0),.048,.010,NOIR,FER,14)
def etagere_sacs(m):
    for x in (-1.36,1.36):
        m.taille_douce((x,1.29,0),(.17,2.58,.74),BRUN,BOIS,coupe=.034)
        m.taille_douce((x,.13,0),(.25,.25,.78),NOIR,BOIS,coupe=.03)
    m.bloc((0,1.29,-.34),(2.65,2.42,.07),VERT,BOIS)
    for row,y in enumerate((.20,.95,1.72,2.54)):
        m.taille_douce((0,y,0),(2.88,.11,.80),PIN,BOIS,coupe=.029)
        if row<3:
            for i in range(4):
                x=(i-1.5)*.64
                with m.repere(x,y+.06,.02,.11*(i-row)):
                    if row==1 and i%2:rouleau(m,.11,.43,i)
                    elif row==2 and i%2:caisse(m,.54,.32,.49,i)
                    else:sac(m,.32+.04*(i%2),.48+.05*(i%2),.28,i+row)
def mannequin_tenue(m,k=0):
    # Silhouette fantastique de plastron sur mannequin de rangement. Aucun modele protecteur fonctionnel.
    col=TONS[k%3]
    m.fut((0,.006,0),(0,.06,0),.25,.25,BRUN,BOIS,18)
    m.poutre((0,.06,0),(0,1.94,0),.074,PIN,BOIS)
    m.boule((0,1.83,0),(.147,.186,.139),PIN,BOIS,14,7)
    # Tissu sous tenue et plastron ornemental a facettes.
    for s in (-1,1):
        m.poutre((s*.12,.21,0),(s*.16,.98,0),.15,col,ÉTOFFE)
        m.boule((s*.17,.19,.09),(.112,.13,.19),CUIR,BOIS,12,6)
        m.boule((s*.27,1.42,0),(.17,.18,.17),ACIER,FER,14,6)
        m.poutre((s*.27,1.43,0),(s*.37,1.03,0),.16,col,ÉTOFFE)
    n=12;rings=[(.93,.22,.13),(1.19,.25,.16),(1.44,.32,.19),(1.59,.23,.145)]
    for (y,r,d),(yy,rr,dd) in zip(rings,rings[1:]):
        for i in range(n):
            a=i*tau/n;b=(i+1)*tau/n
            m.face([(r*cos(a),y,d*sin(a)),(r*cos(b),y,d*sin(b)),(rr*cos(b),yy,dd*sin(b)),(rr*cos(a),yy,dd*sin(a))],ACIER if i%2 else ARDOISE,FER)
    m.taille_douce((0,.93,.145),(.49,.12,.064),CUIR,BOIS,coupe=.025)
    m.taille_douce((0,.93,.187),(.13,.15,.035),BRONZE,LAITON,coupe=.02)
    # Bordure appliquee et un symbole geometrique fictif.
    m.face([(-.095,1.35,.191),(0,1.47,.215),(.095,1.35,.191),(0,1.23,.196)],BRONZE,LAITON)
    for j in range(3):m.poutre((-.19,1.03+j*.08,.161),(.19,1.03+j*.08,.161),.013,NOIR,FER)
    for s in (-1,1):
        m.courbe([(s*.31,1.49,.07),(s*.27,1.34,.14),(s*.22,1.17,.145)],.019,BRONZE,LAITON,6)
def armoire_tenues(m):
    for x in (-1.34,1.34):m.taille_douce((x,1.31,0),(.16,2.62,.75),BRUN,BOIS,coupe=.027)
    m.bloc((0,1.31,-.34),(2.63,2.55,.06),BLEU,BOIS)
    m.taille_douce((0,.13,0),(2.82,.20,.78),PIN,BOIS,coupe=.045)
    m.taille_douce((0,2.61,0),(2.82,.13,.79),PIN,BOIS,coupe=.038)
    for j,x in enumerate((-.86,0,.86)):
        with m.repere(x,.24,.02,.09*(j-1)):mannequin_tenue(m,j)
        m.disque(x,2.50,.40,.039,BRONZE,LAITON,12,.018)
def table_cartes(m):
    for x in (-1.07,1.07):
        for z in (-.43,.43):m.poutre((x,.025,z),(x*.95,.83,z),.14,BRUN,BOIS)
        m.poutre((x,.28,-.48),(x,.28,.48),.10,NOIR,BOIS)
    m.taille_douce((0,.86,0),(2.77,.16,1.23),PIN,BOIS,coupe=.058)
    m.taille_douce((-.37,.952,0),(1.50,.035,.92),PAPIER,ÉTOFFE,coupe=.018)
    # Carte imaginaire abstraite, aucun lieu ou trace canonique specifique.
    pts=[(-1.03,.975,-.26),(-.83,.975,-.11),(-.57,.975,-.19),(-.29,.975,.02),(.12,.975,.18),(.30,.975,.32)]
    m.courbe(pts,.012,BLEU,ÉTOFFE,5)
    for i,(x,z) in enumerate(((-.96,.28),(-.68,.04),(-.18,-.22),(.27,.20))):
        m.face([(x-.055,.976,z+.06),(x,.976,z-.055),(x+.055,.976,z+.06)],ROUGE if i%2 else VERT,ÉTOFFE)
    for i in range(3):
        x=-.93+i*.33;z=.14+.06*sin(i);m.bloc((x,.977,z),(.11,.009,.025),BRUN,BOIS)
    with m.repere(.72,.95,-.22):lanterne_decor(m)
    with m.repere(.90,.95,.22,.21):rouleau(m,.075,.29,1)
    m.taille_douce((0,.31,0),(2.44,.11,.89),BRUN,BOIS,coupe=.022)
    for j in range(3):
        with m.repere((j-1)*.70,.374,0):caisse(m,.61,.27,.68,j)
def banc_repos(m,k=0):
    for x in (-.77,.77):
        for z in (-.32,.32):m.taille_douce((x,.27,z),(.14,.54,.14),BRUN,BOIS,coupe=.025)
    m.taille_douce((0,.56,0),(1.86,.18,.77),TONS[k%3],ÉTOFFE,coupe=.062)
    m.taille_douce((0,.89,-.34),(1.86,.60,.13),PIN,BOIS,coupe=.04)
    for j in range(4):m.taille_douce(((j-1.5)*.42,.9,-.22),(.39,.42,.18),LIN if j%2 else TONS[(k+j)%3],ÉTOFFE,coupe=.064)
def etabli_entretien(m):
    for x in (-1.10,1.10):
        for z in (-.40,.40):m.poutre((x,.025,z),(x,.83,z),.15,BRUN,BOIS)
    m.taille_douce((0,.86,0),(2.83,.17,1.19),PIN,BOIS,coupe=.045)
    with m.repere(-.69,.955,-.08,.32):sac(m,.40,.48,.30,0)
    with m.repere(.58,.955,-.10,.28):rouleau(m,.112,.54,1)
    with m.repere(.96,.955,.24):lanterne_decor(m)
    # Petit trousseau de bobines, pince decorative et coupons de tissu.
    m.taille_douce((-.13,.972,.30),(.55,.029,.31),LIN,ÉTOFFE,coupe=.018)
    for j in range(3):
        x=-.28+j*.15
        m.fut((x,.99,.31),(x,1.10,.31),.039,.039,BRUN,BOIS,12)
        for i in range(5):cercle(m,(x,1.006+i*.016,.31),(1,0,0),(0,0,1),.044,.008,TONS[j],ÉTOFFE,12)
    m.courbe([(.30,.975,.33),(.37,1.005,.27),(.51,.975,.31)],.014,ACIER,FER,6)
    m.bloc((0,.31,0),(2.48,.10,.89),BRUN,BOIS)
    for j in range(3):
        with m.repere((j-1)*.70,.367,.0):caisse(m,.61,.28,.64,j)
def lit_simple(m,k=0):
    col=TONS[k%3]
    for x in (-.49,.49):
        for z in (-1.01,1.01):m.taille_douce((x,.39,z),(.14,.78,.14),BRUN,BOIS,coupe=.027)
    m.taille_douce((0,.35,0),(1.16,.20,2.17),BRUN,BOIS,coupe=.039)
    m.taille_douce((0,.53,0),(1.12,.20,2.11),LIN,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.67,.26),(1.14,.16,1.48),col,ÉTOFFE,coupe=.056)
    for j in range(7):
        z=-.34+j*.20;m.bloc((0,.755,z),(1.06,.008,.023),LIN,ÉTOFFE)
    m.taille_douce((0,.66,-.59),(.75,.18,.40),LIN,ÉTOFFE,coupe=.067)
    m.taille_douce((0,.94,-1.03),(1.08,.64,.12),PIN,BOIS,coupe=.04)
    for j in range(4):m.taille_douce(((j-1.5)*.24,.98,-.958),(.17,.37,.025),BRUN,BOIS,coupe=.021)
def coffres_personnels(m):
    for i in range(3):
        with m.repere((i-1)*.76,0,0):
            caisse(m,.68,.52,.62,i)
            with m.repere(0,.60,0,.13*i):rouleau(m,.082,.47,i)
def table_repas(m):
    for x in (-.85,.85):
        for z in (-.34,.34):m.poutre((x,.025,z),(x,.79,z),.12,BRUN,BOIS)
    m.taille_douce((0,.80,0),(2.12,.16,.99),PIN,BOIS,coupe=.05)
    m.taille_douce((0,.89,0),(1.86,.020,.73),VERT,ÉTOFFE,coupe=.025)
    for j in range(3):
        x=(j-1)*.60
        m.fut((x,.902,.04),(x,.937,.04),.145,.145,LIN,ÉMAIL,16)
        cercle(m,(x,.942,.04),(1,0,0),(0,0,1),.129,.018,ROUGE,ÉMAIL,16)
        m.fut((x,.902,-.28),(x,1.09,-.28),.064,.070,BRONZE,ÉMAIL,14)
    m.taille_douce((0,.944,.04),(.24,.09,.18),CUIR,ÉMAIL,coupe=.037)
def portique_capes(m):
    # Trois capes de voyage de longueurs distinctes, suspendues a un meuble autonome.
    for x in (-1.10,1.10):
        m.poutre((x,.025,-.18),(x,2.50,-.07),.13,BRUN,BOIS)
        m.poutre((x,.025,.21),(x,.29,0),.15,BRUN,BOIS)
    m.poutre((-1.15,2.44,-.07),(1.15,2.44,-.07),.10,PIN,BOIS)
    for j in range(3):
        x=(j-1)*.70;bottom=.72+.18*j;w=.53+.04*j;col=TONS[j]
        m.courbe([(x-.19,2.40,-.02),(x,2.48,-.02),(x+.19,2.40,-.02)],.022,BRONZE,LAITON,7)
        for k in range(11):
            u0=k/11;u1=(k+1)/11
            q=lambda u,y:(x+(u-.5)*w*(.76+.24*(2.40-y)/(2.40-bottom)),y,.04+.037*sin(u*tau*3)+.025*sin((2.40-y)*2.1))
            for i in range(5):
                y=bottom+(2.40-bottom)*i/5;yy=bottom+(2.40-bottom)*(i+1)/5
                m.face([q(u0,y),q(u1,y),q(u1,yy),q(u0,yy)],col,ÉTOFFE)
                m.face([q(u0,yy),q(u1,yy),q(u1,y),q(u0,y)],col,ÉTOFFE)
        m.poutre((x-w*.44,bottom+.035,.05),(x+w*.44,bottom+.035,.05),.015,LIN,ÉTOFFE)
    m.taille_douce((0,.20,0),(2.28,.14,.49),PIN,BOIS,coupe=.026)
def tabouret(m):
    for i in range(3):
        a=i*tau/3;x=.20*cos(a);z=.20*sin(a)
        m.poutre((x,.025,z),(x*.83,.45,z*.83),.086,BRUN,BOIS)
    m.fut((0,.45,0),(0,.55,0),.29,.29,PIN,BOIS,16)
    m.boule((0,.58,0),(.277,.055,.277),ROUGE,ÉTOFFE,18,6)

def tapis(m,x,y,z,w,l,col=BLEU):
    m.taille_douce((x,y+.017,z),(w,.033,l),col,ÉTOFFE,coupe=.025)
    for s in (-1,1):m.bloc((x+s*(w*.5-.07),y+.037,z),(.042,.008,l-.09),LIN,ÉTOFFE)
    for i in range(8):
        zz=z+(i-3.5)*l*.10
        for j in range(3):
            xx=x+(j-1)*w*.24;m.face([(xx-.105,y+.041,zz),(xx,y+.041,zz+.08),(xx+.105,y+.041,zz),(xx,y+.041,zz-.08)],LIN if i%2 else BRONZE,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c8d0d0",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b4c1cc",VITRE)
class BaieRelais(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Relais des trois sentiers","Porte du relais",SEUIL,DEHORS,ambiance="boutique",recul=1.60)
    d.plan.update(superpose=True,court="Relais",largeur_entree=1.38,largeur_sortie=1.38,portee=3.14,accueil=1.32,eclairage={"fond":"adbcca","ambiant":"ccd2cb","energie":.26,"brume":"aeb8bf","densite":.002,"lueur":.33})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"c7cace",.86),(1,H,U-.19,"d7ccb8",.76)):
        sx=2.145744448/2.26;sz=11.943723988/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.145744448,3.009710024,ferme=True,couleur="a13d39",modele="PorteRelais"));continue
                typ="clos" if (i+2*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieRelais(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Relais{niveau}{int(j%2)}"+typ.title(),BLEU))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,15.798755579,sx),ton=col,lambris=lambris,bois=BRUN)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,15.798755579,sx),ton=col,lambris=lambris,bois=BRUN)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,11.943723988,sz),ton=col,lambris=lambris,bois=BRUN)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a8b1aa","b7b6a7","b0b3ac","a3afa9"),module=(.76,.58),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.22,4.22,-9.20,1.60),teinte=BRUN,lames=("a6a18c","b5a68b","908c78","a79c86"))
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("ArmoireTenues",(-6.19,0,-3.18),-pi/2,armoire_tenues,(2.86,2.68,.82),("Tenues",-4.77,-3.18))
    meuble("EtagereSacs",(6.18,0,-3.18),pi/2,etagere_sacs,(2.90,2.60,.84),("Sacs et rouleaux",4.77,-3.18))
    meuble("TableCartes",(0,0,-3.24),0,table_cartes,(2.81,1.36,1.27),("Carte commune",0,-1.94))
    meuble("EtabliEntretien",(-4.55,0,-6.50),0,etabli_entretien,(2.87,1.52,1.23),("Entretien sacs",-4.55,-5.22))
    meuble("BancReposVert",(4.91,0,-6.86),0,banc_repos,(1.90,1.22,.81),("Repos",4.91,-5.70),1)
    meuble("CoffresPersonnels",(0,0,-7.06),0,coffres_personnels,(2.25,.80,.66),("Bagages",0,-5.97))
    meuble("PortiqueCapes",(2.40,0,-7.91),0,portique_capes,(2.43,2.56,.52),("Capes",2.40,-6.84))
    m=d.lot("TapisVente");tapis(m,0,0,-3.24,3.32,2.40);tapis(m,-4.55,0,-6.50,3.03,2.33,VERT);tapis(m,4.91,0,-6.12,2.25,2.48,ROUGE)
    # Trois couchages, couleurs distinctes, rangement et espace repas prive.
    meuble("LitBleu",(-5.79,H,-3.16),0,lit_simple,(1.20,1.29,2.21),("Couchage bleu",-4.53,-3.16),0)
    meuble("LitVert",(-3.43,H,-3.16),0,lit_simple,(1.20,1.29,2.21),("Couchage vert",-2.15,-3.16),1)
    meuble("LitRouge",(5.62,H,-3.10),0,lit_simple,(1.20,1.29,2.21),("Couchage rouge",4.36,-3.10),2)
    meuble("EtagereSacs",(-6.22,H,-6.35),-pi/2,etagere_sacs,(2.90,2.60,.84),("Reserve equipe",-4.79,-6.35))
    meuble("CoffresPersonnels",(-2.01,H,-6.53),0,coffres_personnels,(2.25,.80,.66),("Coffres privees",-2.01,-5.46))
    meuble("TableRepas",(2.12,H,-4.15),0,table_repas,(2.16,1.13,1.03),("Repas",2.12,-2.99))
    meuble("BancReposBleu",(2.12,H,-5.69),0,banc_repos,(1.90,1.22,.81),("Salon",2.12,-4.97),0)
    meuble("CoffresPersonnels",(6.24,H,-6.55),pi/2,coffres_personnels,(2.25,.80,.66),("Paquets",4.98,-6.55))
    meuble("Tabouret",(3.75,H,-4.45),0,tabouret,(.60,.65,.60),("Troisieme siege",4.65,-4.45))
    m=d.lot("TapisHaut");tapis(m,-4.53,H,-3.16,1.15,2.74);tapis(m,4.36,H,-3.10,1.15,2.74,ROUGE);tapis(m,2.12,H,-4.15,2.81,3.08,VERT)
    for y,ceil,poses in ((0,H-.27,((-4.77,-3.18,1.50),(0,-3.24,1.58),(4.77,-3.18,1.50),(-4.55,-6.50,1.43),(4.91,-6.50,1.20),(0,-7.06,1.1))), (H,H+U-.25,((-4.60,-3.16,1.26),(4.8,-3.10,1.23),(-4.8,-6.35,1.38),(-2.0,-6.53,1.17),(2.12,-4.15,1.48),(4.98,-6.55,1.1)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="f7e4bf",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.43),(-4.3,1.2,-3.28),68,0),("tenues",(-4.77,1.67,-3.18),(-6.19,1.35,-3.18),63,0),("sacs",(4.77,1.67,-3.18),(6.18,1.35,-3.18),62,0),("cartes",(0,1.67,-1.94),(0,1.0,-3.24),64,0),("entretien",(-4.55,1.67,-5.22),(-4.55,1.12,-6.50),62,0),("repos",(4.91,1.67,-5.70),(4.91,.85,-6.86),61,0),("bagages",(0,1.67,-5.97),(0,.56,-7.06),61,0),("bleu",(-4.53,H+1.67,-3.16),(-5.79,H+.83,-3.16),62,1),("vert",(-2.15,H+1.67,-3.16),(-3.43,H+.83,-3.16),62,1),("rouge",(4.36,H+1.67,-3.10),(5.62,H+.83,-3.10),62,1),("reserve",(-4.79,H+1.67,-6.35),(-6.22,H+1.36,-6.35),62,1),("coffres",(-2.01,H+1.67,-5.46),(-2.01,H+.53,-6.53),61,1),("repas",(2.12,H+1.67,-2.99),(2.12,H+1.02,-4.15),63,1),("paquets",(4.98,H+1.67,-6.55),(6.24,H+.54,-6.55),61,1)):
        d.vue(nom,pos,target,fov,level)
    d.vue("capes",(2.40,1.67,-6.84),(2.40,1.50,-7.91),62)
    d.vue("troisieme_siege",(4.65,H+1.67,-4.45),(3.75,H+.57,-4.45),62,1)
    d.plan["vues"]["montee"][0]=-5.156;d.plan["vues"]["descente"][0]=5.186
    d.plan["parcours"]=[[0,-1.94],[-3.4,-1.94],[-4.77,-1.94],[-4.77,-3.18],[-4.55,-5.22],[-2.65,-5.22],[0,-5.97],[2.40,-6.84],[3.4,-5.70],[4.91,-5.70],[4.77,-3.18],[4.77,-1.94],[0,-1.94],[-2.00,-1.94],[-2.00,-4.87],[-2.00,-7.65],[-5.156,-7.65],[-5.156,-9.20],[-4.22,-9.20],
      [4.22,-9.20,H],[5.186,-9.20,H],[5.186,-8.04,H],[4.98,-6.55,H],[4.65,-4.45,H],[4.36,-4.80,H],[4.36,-3.10,H],[4.36,-1.69,H],[2.12,-1.69,H],[2.12,-2.99,H],[.15,-2.99,H],[-2.15,-3.16,H],[-2.15,-1.69,H],[-4.53,-1.69,H],[-4.53,-3.16,H],[-4.53,-4.73,H],[-4.79,-6.35,H],[-4.32,-5.46,H],[-2.01,-5.46,H],[-.10,-5.46,H],[-.10,-7.65,H],[2.4,-7.65,H],[5.186,-8.04,H],[5.186,-9.20,H],[4.22,-9.20,H],[-4.22,-9.20],[-5.156,-9.20],[-5.156,-7.65],[-2.00,-7.65],[-2.00,-4.87],[-2.00,-1.94],[0,-1.32]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.1,6.2),13.1,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
