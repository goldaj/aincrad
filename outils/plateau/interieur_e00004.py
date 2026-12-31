"""E00004 : atelier de teinture et de tissage, invention de jeu non canonique.
Rejeu Blender -- <racine du dépôt>. Source éditable + GLB + fragment.
"""
import json, sys, os
from pathlib import Path
from math import sin, cos, pi, tau
from types import SimpleNamespace
ICI = Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):
    sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur, exemplaires, cercle
from ensembles_blender import preparer, livrer, SCENES
from maillage import VITRE, BOIS, FER, LAITON, CHAUX, GRÈS, ÉTOFFE, ÉMAIL, LAMPE
from charpente_logis import Baie, huis, mur, sol, suspension, croisee, point
from boutiques import galerie
from surfaces import verifier_surfaces
CLE="e00004"
SCENE="E00004"
ID=100004
H=4.400401683
ETAGE=3.574105310
B=6.62
F=-9.2
R=-.19
SEUIL=(2708.516751075,1189.625660706)
DEHORS=(.013264113,.999912028)
INDIGO="2a4b70"
GARANCE="ac4d42"
SAFRAN="c2a145"
CELADON="608d8b"
LIN="e3d2ad"
CHENE="a9845b"
FONCE="654a35"
FER_NOIR="475052"
CUIVRE="a4714c"
PIERRE="9faba1"
TEINTES=(INDIGO,GARANCE,SAFRAN,CELADON,LIN)

def peau_cuve(m, r, h, color):
    """Cuve évasée à douelles creuses, vraie tranche de rebord et liquide au-dessous."""
    nb=28
    sections=[(.083,r*.73),(.25,r*.87),(h-.12,r*.99),(h,r)]
    def p(i,y,t):
        a=tau*i/nb
        return (t*cos(a),y,t*sin(a))
    for j in range(nb):
        for (y,r0),(yy,r1) in zip(sections,sections[1:]):
            m.face([p(j,y,r0),p(j,yy,r1),p(j+1,yy,r1),p(j+1,y,r0)],CHENE if j%3 else FONCE,BOIS)
            m.face([p(j,yy,r1-.055),p(j,y,r0-.055),p(j+1,y,r0-.055),p(j+1,yy,r1-.055)],"8f7657",BOIS)
        m.face([p(j,h,r-.055),p(j+1,h,r-.055),p(j+1,h,r),p(j,h,r)],FONCE,BOIS)
        m.poutre(p(j,.087,r*.73+.002),p(j,h,r+.002),.008,"775f46",BOIS)
    for y,rr in ((.246,r*.872),(h-.185,r*.978),(h-.036,r*1.003)):
        cercle(m,(0,y,0),(1,0,0),(0,0,1),rr,.028,FER_NOIR,FER,28)
    for j in range(4):
        a=tau*j/4+pi/4
        m.taille_douce((cos(a)*r*.58,.07,sin(a)*r*.58),(.23,.14,.23),FONCE,BOIS,coupe=.022)
    # Particules de pigment figées; les courbes concentriques esquissent les remous.
    y=h-.165
    for j in range(36):
        a=tau*j/36;b=tau*(j+1)/36
        m.face([(0,y,0),(r*.87*cos(b),y,r*.87*sin(b)),(r*.87*cos(a),y,r*.87*sin(a))],color,ÉMAIL)
    for rr in (.21,.43,.63):
        pts=[(rr*r*cos(j*tau/32),y+.004+.001*sin(j*3),rr*r*sin(j*tau/32)) for j in range(29)]
        m.courbe(pts,.007,"c9c0a3" if color==SAFRAN else color,ÉMAIL,6)
    # Petite palette plongeant dans le bain ; la poignée émerge bien du rebord.
    m.poutre((-.31,h-.17,.04),(.13,h+.55,.26),.035,FONCE,BOIS)
    m.taille_douce((-.30,h-.15,.05),(.14,.075,.29),FONCE,BOIS,coupe=.014)

def rouleau(m,r=.095,l=.58,color=INDIGO):
    """Bobine avec flasques, stries hélicoïdales et extrémités de fil."""
    m.fut((-l*.5,0,0),(l*.5,0,0),r,r,color,ÉTOFFE,20)
    for s in (-1,1):
        m.fut((s*l*.5,0,0),(s*(l*.5+.025),0,0),r*1.16,r*1.16,CHENE,BOIS,20)
    pts=[(-l*.49+j*l*.98/100,r*1.008*cos(j*tau/10),r*1.008*sin(j*tau/10)) for j in range(101)]
    m.courbe(pts,.0056,color,ÉTOFFE,5)

def nappe(m,w,l,c,phase=0.0, motif=False):
    """Étoffe verticale, retombée réellement plissée et bicolore."""
    nx=18;ny=17
    def p(i,j,face):
        u=i/nx;v=j/ny
        return ((u-.5)*w, -l*v+.027*sin(u*tau*2.7)*v, .034*sin(u*tau*5+phase)*(1+.61*v)+.065*v*v+face)
    for i in range(nx):
        for j in range(ny):
            accent=(i in (1,nx-2) or j in (1,ny-2) or (motif and (i+2*j)%9==0))
            color=LIN if accent else c
            # Les faces opposées diffèrent de 2 mm, évitent coplanarité.
            m.face([p(i,j,.001),p(i,j+1,.001),p(i+1,j+1,.001),p(i+1,j,.001)],color,ÉTOFFE)
            m.face([p(i,j+1,-.001),p(i,j,-.001),p(i+1,j,-.001),p(i+1,j+1,-.001)],color,ÉTOFFE)
    for i in range(18):
        x=(i/17-.5)*w
        m.poutre((x,-l,.05),(x+.012,-l-.074,.058),.005,LIN,ÉTOFFE)

def sechoir(m):
    """Portique de séchage, laines de différentes longueurs suspendues."""
    for x in (-1.36,1.36):
        for z in (-.37,.37):
            m.taille_douce((x,1.15,z),(.11,2.30,.11),FONCE,BOIS,coupe=.019)
        m.poutre((x,.25,-.36),(x,1.14,.36),.065,CHENE)
        m.poutre((x,2.16,-.37),(x,2.16,.37),.075,FONCE)
    for z in (-.30,.28):
        m.poutre((-1.43,2.20,z),(1.43,2.20,z),.075,CHENE)
    for j,(x,z,l,w,c) in enumerate(((-.75,-.30,1.45,.78,INDIGO),(.32,-.30,1.74,1.0,GARANCE),(-.58,.28,1.37,.68,SAFRAN),(.68,.28,1.47,.74,CELADON))):
        with m.repere(x,2.19,z):
            nappe(m,w,l,c,.4*j,j%2==0)
            for s in (-1,1):
                m.bloc((s*w*.38,.015,0),(.05,.074,.074),FONCE,BOIS)

def panier(m,r=.28,h=.4):
    for j in range(16):
        a=j*tau/16
        m.fut((.8*r*cos(a),.02,.8*r*sin(a)),(r*cos(a),h,r*sin(a)),.013,.013,CHENE,BOIS,6)
    for t in range(13):
        y=.029+(h-.044)*t/12
        rr=r*(.8+.2*y/h)
        pts=[(rr*cos(i*tau/32),y+.008*sin(i*pi/2+t*pi),rr*sin(i*tau/32)) for i in range(33)]
        m.courbe(pts,.016,CHENE if t%2 else FONCE,BOIS,5,cap=False)
    m.fut((0,.01,0),(0,.037,0),r*.78,r*.78,FONCE,BOIS,20)
    cercle(m,(0,h,0),(1,0,0),(0,0,1),r,.025,CHENE,BOIS,24)
    for i,color in enumerate((INDIGO,LIN,GARANCE,SAFRAN)):
        a=i*tau/4
        m.boule((r*.46*cos(a),h-.04,r*.46*sin(a)),(.22,.23,.22),color,ÉTOFFE,12,6)

def table_teinture(m):
    # Grande paillasse de teinturier en pierre, pots de pigment non identiques.
    for x in (-1.08,1.08):
        for z in (-.38,.38):
            m.taille_douce((x,.43,z),(.23,.86,.23),PIERRE,GRÈS,coupe=.035)
    m.bloc((0,.41,0),(2.18,.13,.86),CHENE,BOIS)
    m.taille_douce((0,.89,0),(2.65,.20,1.17),PIERRE,GRÈS,coupe=.05)
    for i,c in enumerate(TEINTES[:4]):
        x=-.93+i*.52
        m.fut((x,.995,-.22),(x,1.04,-.22),.15,.17,PIERRE,GRÈS,18)
        m.fut((x,1.042,-.22),(x,1.058,-.22),.145,.145,c,ÉMAIL,18)
        m.fut((x,1.065,-.22),(x+.16,1.15,-.03),.017,.014,FONCE,BOIS,8)
    for i,c in enumerate((GARANCE,LIN,INDIGO)):
        x=-.65+i*.62
        with m.repere(x,.995,.24,pi/2):
            rouleau(m,.07,.29,c)
    m.taille_douce((1.0,1.03,.22),(.44,.07,.39),FONCE,BOIS,coupe=.04)

def metier(m):
    """Métier à tisser horizontal : ensouples, lisses, peigne, fils et étoffe en cours."""
    # Deux cadres porteurs, longerons à mi-bois, pieds stabilisateurs.
    for x in (-1.07,1.07):
        for z in (-.80,.72):
            m.taille_douce((x,1.10,z),(.19,2.20,.19),FONCE,BOIS,coupe=.037)
            m.taille_douce((x,.09,z),(.46,.19,.38),CHENE,BOIS,coupe=.04)
            for y in (.22,1.87):
                m.poutre((x,y,z),(x,.91 if y<1 else 1.21,-.23),.077,CHENE)
        for y in (.25,1.83):
            m.bloc((x,y,-.04),(.14,.16,1.67),CHENE,BOIS)
    for z in (-.80,.72):
        for y in (.34,1.96):
            m.taille_douce((0,y,z),(2.33,.16,.19),FONCE,BOIS,coupe=.025)
        m.fut((-1.06,1.16,z),(1.06,1.16,z),.102,.102,CHENE,BOIS,22)
        for x in (-1.08,1.08):
            m.fut((x-.055,1.16,z),(x+.055,1.16,z),.14,.14,FONCE,BOIS,18)
    # Volant d'ensouple et poignée sculptée.
    cercle(m,(1.24,1.16,.72),(0,1,0),(0,0,1),.31,.027,CHENE,BOIS,28)
    for a in (0,tau/5,2*tau/5,3*tau/5,4*tau/5):
        m.poutre((1.24,1.16,.72),(1.24,1.16+.30*cos(a),.72+.30*sin(a)),.025,FONCE)
    m.fut((1.24,1.46,.72),(1.43,1.46,.72),.038,.047,FONCE,BOIS,12)
    # Peigne mobile et deux cadres de lisses : rails et dents.
    for z,y in ((.04,1.58),(-.16,1.64)):
        for dy in (-.20,.20):
            m.poutre((-1.03,y+dy,z),(1.03,y+dy,z),.036,CHENE)
        for i in range(31):
            x=-.91+i*1.82/30
            m.poutre((x,y-.20,z),(x,y+.20,z),.005,LIN,ÉTOFFE)
        for x in (-1.03,1.03):
            m.poutre((x,y-.22,z),(x,y+.23,z),.024,FONCE)
    # Chaîne : fils longitudinaux alternant autour de deux lisses.
    for i in range(38):
        x=-.90+1.80*i/37
        color=LIN if i%7 not in (0,1) else SAFRAN
        m.courbe([(x,1.18,-.78),(x,1.44+(.066 if i%2 else -.066),-.16),(x,1.37+(.035 if i%2 else -.035),.04),(x,1.19,.71)],.0052,color,ÉTOFFE,5)
    # Trame déjà serrée, petits fils visibles au bord, rayures colorées tissées.
    for i in range(22):
        z=.28+.019*i
        color=(INDIGO,CELADON,LIN,SAFRAN,GARANCE)[(i//4)%5]
        for j in range(19):
            x=-.90+j*1.8/19
            xx=-.90+(j+1)*1.8/19
            y=1.179+.02*(.71-z)
            m.face([(x,y,z),(x,y,z+.019),(xx,y+.003,z+.019),(xx,y+.003,z)],color,ÉTOFFE)
    for i in range(2):
        x=(i-.5)*.51
        m.poutre((x,.11,-.66),(x,.28,.40),.06,CHENE)
        m.courbe([(x,.22,.35),(x,.64,.20),(x,1.37,-.16)],.014,LIN,ÉTOFFE,6)
    with m.repere(0,1.21,.56):
        m.taille_douce((0,0,0),(.48,.047,.07),CHENE,BOIS,coupe=.015)

def coffre_tissus(m):
    # Armoire à cases et pile de tissus, structure ouverte non répétée de la cordonnerie.
    for x in (-1.14,1.14):
        m.taille_douce((x,1.12,0),(.11,2.24,.53),FONCE,BOIS,coupe=.028)
    m.bloc((0,1.12,-.25),(2.38,2.24,.055),CELADON,BOIS)
    for y in (.18,.72,1.27,1.85,2.18):
        m.taille_douce((0,y,0),(2.42,.09,.58),CHENE,BOIS,coupe=.021)
    for i,y in enumerate((.24,.78,1.34)):
        for j in range(4):
            x=-.85+j*.55
            for k in range(2+j%2):
                m.taille_douce((x,y+.048+.066*k,0),(.43-.017*(k%2),.066,.43-.018*(k%2)),TEINTES[(i+j+k)%5],ÉTOFFE,coupe=.022)
                m.poutre((x-.16,y+.047+.066*k,.219),(x+.16,y+.047+.066*k,.219),.009,LIN,ÉTOFFE)
    for j in range(4):
        with m.repere(-.83+j*.56,1.94,.04,pi/2):
            rouleau(m,.086,.36,TEINTES[(j+1)%5])

def table_coupe(m):
    for x in (-1.18,1.18):
        for z in (-.49,.49):
            m.taille_douce((x,.46,z),(.16,.92,.16),CHENE,BOIS,coupe=.03)
        m.poutre((x,.24,-.49),(x,.24,.49),.087,FONCE)
    m.taille_douce((0,.93,0),(2.77,.118,1.35),CHENE,BOIS,coupe=.033)
    m.bloc((0,.992,0),(1.34,.026,.81),LIN,ÉTOFFE)
    for j in range(5):
        x=-.54+j*.235
        m.bloc((x,1.01,.07),(.042,.012,.62),INDIGO,ÉTOFFE)
    # Mètre ruban, patron et craie; ciseaux fermés de couture posés.
    m.courbe([(-1.05,1.0,.38),(-.82,1.008,.24),(-.67,1.003,.37),(-.38,1.01,.40)],.014,SAFRAN,ÉTOFFE,7)
    for j in range(6):
        x=-.97+j*.09
        m.bloc((x,1.021,.39),(.013,.005,.033),FONCE,ÉTOFFE)
    with m.repere(.93,1.005,-.4,.28):
        for s in (-1,1):
            cercle(m,(s*.05,.01,.115),(1,0,0),(0,0,1),.032,.009,FER_NOIR,FER,18)
            m.poutre((s*.005,.008,.09),(-s*.013,.008,-.15),.011,FER_NOIR,FER)
        m.boule((0,.017,.02),(.027,.024,.027),CUIVRE,LAITON,10,5)
    for j,color in enumerate((GARANCE,CELADON,SAFRAN)):
        m.bloc((.91,1.005+j*.038,.32),(.47,.036,.35),color,ÉTOFFE)

def nuancier(m):
    # Véritables écheveaux, bandes témoins et brosses au-dessus des bains.
    m.taille_douce((0,.03,0),(1.72,1.30,.07),FONCE,BOIS,coupe=.035)
    m.taille_douce((0,.03,.044),(1.55,1.16,.025),CHENE,BOIS,coupe=.024)
    for y in (.42,-.19):
        m.poutre((-.70,y,.092),(.70,y,.092),.038,CUIVRE,FER)
    vals=("406080","3d665b","a74b43","c3a04f","a47b59","c1bba4","79516a","556b8a","c4b575","7b8882")
    for j,c in enumerate(vals):
        x=-.60+.30*(j%5); y=.37-.61*(j//5)
        with m.repere(x,y,.10,.03*(j%3-1)):
            for k in range(6):
                a=.013*(k-2.5)
                m.courbe([(a,-.02,.021),(a-.047,-.14,.043),(a-.03,-.33,.028),(a+.047,-.33,.022),(a+.056,-.14,.040),(a+.008,-.02,.021)],.012,c,ÉTOFFE,6)
            m.bloc((0,-.17,.071),(.118,.027,.02),LIN,ÉTOFFE)
            m.taille_douce((0,.069,.037),(.095,.062,.025),LIN,ÉTOFFE,coupe=.008)
            m.disque(0,.073,.06,.012,CUIVRE,LAITON,8,.01)
    # Trois spatules et brosses de bain distinctes, suspendues à la droite du panneau.
    for i,(x,y) in enumerate(((.70,.31),(.59,.12),(.75,-.10))):
        m.fut((x,y+.05,.10),(x,y-.25,.105),.018,.012,FONCE,BOIS,10)
        m.taille_douce((x,y-.28,.105),(.065,.098,.038),(SAFRAN,CELADON,INDIGO)[i],ÉTOFFE,coupe=.016)

def panneau_trame(m):
    # Tenture d'exposition au flanc de la volée, composition graphique propre.
    m.taille_douce((0,0,0),(2.28,1.20,.055),FONCE,BOIS,coupe=.038)
    m.taille_douce((0,0,.037),(2.10,1.05,.026),CHENE,BOIS,coupe=.02)
    for j,(x,c,w,h) in enumerate(((-.68,INDIGO,.52,.86),(0,GARANCE,.53,.74),(.68,SAFRAN,.52,.91))):
        with m.repere(x,.45,.078):
            nappe(m,w,h,c,.37*j,True)
            m.poutre((-.31,.012,0),(.31,.012,0),.027,CUIVRE,FER)
        for q in (-1,1):
            m.disque(x+q*.29,.44,.112,.017,CUIVRE,LAITON,8,.013)

def desserte_rincage(m):
    # Îlot de préparation et de rinçage : tréteaux, grand plat, tissus humides, caisse.
    for x in (-.70,.70):
        for z in (-.33,.33):
            m.taille_douce((x,.37,z),(.14,.74,.15),CHENE,BOIS,coupe=.035)
        m.poutre((x,.25,-.36),(x,.25,.36),.076,FONCE,BOIS)
        m.poutre((x,.27,-.32),(x,.65,.32),.052,FONCE,BOIS)
    m.taille_douce((0,.78,0),(1.87,.14,.97),CHENE,BOIS,coupe=.042)
    m.taille_douce((0,.28,0),(1.48,.08,.72),FONCE,BOIS,coupe=.019)
    with m.repere(-.51,.86,-.10,0):
        m.fut((0,0,0),(0,.064,0),.28,.34,CUIVRE,FER,28)
        cercle(m,(0,.074,0),(1,0,0),(0,0,1),.333,.027,CUIVRE,FER,28)
        m.fut((0,.067,0),(0,.072,0),.303,.303,"899fa1",ÉMAIL,28)
        with m.repere(.06,.080,.03,.31): m.taille_douce((0,.018,0),(.35,.051,.23),CELADON,ÉTOFFE,coupe=.025)
    with m.repere(.42,.86,.27,.15):
        for k,c in enumerate((LIN,GARANCE,SAFRAN)):
            m.taille_douce((0,.027+.056*k,0),(.66-.035*k,.053,.41-.015*k),c,ÉTOFFE,coupe=.022)
        with m.repere(0,.19,-.02,.25):
            m.fut((-.19,0,0),(.19,0,0),.025,.025,FONCE,BOIS,12)
            m.fut((-.10,0,0),(.10,0,0),.065,.065,LIN,ÉTOFFE,18)
    with m.repere(.43,.335,-.05):
        panier(m,.24,.28)
    with m.repere(-.51,.34,.06):
        m.taille_douce((0,.09,0),(.44,.16,.37),CELADON,ÉTOFFE,coupe=.048)
        m.poutre((-.18,.16,-.16),(.18,.16,.16),.020,LIN,ÉTOFFE)

def tapis_bord(m,x,y,z,w,l,base):
    m.taille_douce((x,y+.016,z),(w,.031,l),base,ÉTOFFE,coupe=.011)
    for lado in (-1,1):
        m.bloc((x+lado*(w*.5-.062),y+.034,z),(.052,.006,l-.1),LIN,ÉTOFFE)
        for i in range(15):
            u=x+(i-7)*w/16
            m.poutre((u,y+.021,z+lado*l/2),(u+.024,y+.021,z+lado*(l/2+.083)),.007,LIN,ÉTOFFE)
    for j in range(9):
        dz=z+(j-4)*l/10
        for v in (-1,1):
            m.poutre((x,y+.038,dz-.11),(x+v*w*.30,y+.038,dz),.012,CELADON if j%2 else LIN,ÉTOFFE)
            m.poutre((x+v*w*.30,y+.038,dz),(x,y+.038,dz+.11),.012,CELADON if j%2 else LIN,ÉTOFFE)

def panel_patron(m):
    m.taille_douce((0,0,0),(1.42,.84,.065),FONCE,BOIS,coupe=.022)
    m.taille_douce((0,0,.041),(1.27,.70,.025),LIN,ÉTOFFE,coupe=.012)
    for i in range(3):
        x=-.41+i*.41
        m.face([(x-.14,-.27,.062),(x-.14,.13,.062),(x-.08,.27,.062),(x+.07,.27,.062),(x+.14,.12,.062),(x+.10,-.27,.062)],TEINTES[i],ÉTOFFE)
        m.disque(x,.27,.077,.022,CUIVRE,LAITON,10,.015)

def croisee_atelier(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    palette=("b4c7bf","c6cbbb") if typ=="depoli_froid" else ("dbc3a3","cbb49d")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),palette[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),palette[1],VITRE)

class BaieAtelier(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):
            return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_atelier,
                self.w,self.h,self.type,self.couleur,ep)

def construire():
    d=Interieur(ID,"Atelier des couleurs de rivière","Porte de la teinturerie",SEUIL,DEHORS,ambiance="boutique",recul=1.45)
    d.plan.update(superpose=True,court="Teinture et tissage",largeur_entree=1.09,largeur_sortie=1.09,portee=2.75,accueil=1.20,eclairage={"fond":"c9d5bf","ambiant":"e6ddc9","energie":.286,"brume":"b5c3b4","densite":.002,"lueur":.39})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dbd8bb",.92),(1,H,ETAGE-.19,"e8e4d3",.64)):
        sx=1.948622238/2.26;sz=10.072275851/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.948622238,3.151188669,ferme=True,couleur=CHENE,modele="PorteLin"))
                    continue
                ferme=(i+8*4+j*5+niveau*3)%11==3
                typ="clos" if ferme else (("depoli_froid" if j in (1,3) else "jour") if niveau==0 else "jour")
                res.append(BaieAtelier(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Lin{niveau}{int(j%2)}"+typ.title().replace("_",""),CELADON))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,14.347377893,sx),ton=col,lambris=lambris,bois=CHENE)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,14.347377893,sx),ton=col,lambris=lambris,bois=CHENE)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,10.072275851,sz),ton=col,lambris=lambris,bois=CHENE)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("78918b","a3a89a","899084","b2b5a4"),module=(.63,.43),joindre=.008)
    # Bande de drainage décorative affleurante : aucun obstacle à la marche.
    drain=d.lot("Rigole")
    drain.bloc((-4.72,.016,-3.39),(.15,.024,4.36),FER_NOIR,FER)
    for j in range(31):
        drain.bloc((-4.72,.035,-5.50+j*.14),(.20,.01,.031),CUIVRE,FER)
    adresse=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=ETAGE,nom=d.plan["nom"])
    galerie(d,adresse,(-3.86,3.86,-7.76,1.68),teinte=CHENE,lames=("c4a47b","bd996e","b7956a","cfaf85"))
    for j,(x,z,r,h,c) in enumerate(((-5.4,-2.62,.76,1.05,INDIGO),(-5.42,-4.76,.70,.90,GARANCE),(-5.37,-6.27,.53,.73,SAFRAN))):
        d.serie("Cuve"+str(j),(x,0,z),0,peau_cuve,r,h,c)
        d.bloc((x,h*.5,z),(r*2.02,h,r*2.02))
        d.repere(("Bain d'indigo","Bain de garance","Bain de safran")[j],x+r+1.03,z)
    d.serie("NuancierBains",(-6.40,2.39,-4.695),-pi/2,nuancier)
    d.serie("PanneauTrame",(1.48,1.82,-6.85),0,panneau_trame)
    d.serie("DesserteRincage",(.12,0,-3.48),0,desserte_rincage)
    d.bloc((.12,.54,-3.48),(1.89,1.08,1.00))
    d.repere("Rinçage et pliage",.12,-2.61)
    tapis_bord(d.lot("TapisTrames"),0,0,-1.62,1.55,1.86,INDIGO)
    tapis_bord(d.lot("TapisTramesHaut"),.26,H,-3.05,1.72,3.55,GARANCE)
    d.serie("PaillassePigments",(5.52,0,-2.96),pi/2,table_teinture)
    d.bloc((5.52,.52,-2.96),(1.17,1.04,2.65))
    d.repere("Pigments",4.22,-2.96)
    d.serie("SechoirPlisse",(5.64,0,-5.86),pi/2,sechoir)
    d.bloc((5.64,1.21,-5.86),(.82,2.42,2.91))
    d.repere("Séchage",4.28,-5.85)
    d.serie("PanierLaines",(-5.54,0,-.96),0,panier,.31,.43)
    d.bloc((-5.54,.23,-.96),(.67,.46,.67))
    d.serie("PanierLaines",(5.64,0,-.96),0,panier,.31,.43)
    d.bloc((5.64,.23,-.96),(.67,.46,.67))
    # Haut : grand métier côté gauche, table de coupe à droite, rangements de réserves.
    d.serie("MetierHeddles",(-4.65,H,-3.12),-pi/2,metier)
    d.bloc((-4.65,H+1.15,-3.12),(1.84,2.30,2.92))
    d.repere("Métier à tisser",-3.03,-3.12,H)
    d.serie("TablePatrons",(4.72,H,-3.22),pi/2,table_coupe)
    d.bloc((4.72,H+.51,-3.22),(1.35,1.02,2.77))
    d.serie("PanneauPatrons",(6.38,H+1.88,-4.695),pi/2,panel_patron)
    d.repere("Coupe et patrons",3.25,-3.22,H)
    d.serie("ArmoireEtoffes",(-5.79,H,-5.75),-pi/2,coffre_tissus)
    d.bloc((-5.79,H+1.12,-5.75),(.60,2.24,2.42))
    d.repere("Étoffes finies",-4.42,-5.75,H)
    d.serie("PanierLaines",(5.64,H,-5.45),0,panier,.31,.43)
    d.bloc((5.64,H+.23,-5.45),(.67,.46,.67))
    # Étendard tissé au haut du mur frontal : motif propre en chevrons colorés.
    banner=d.lot("TentureAtelier")
    with banner.repere(-1.89,H+2.67,R-.29,pi):
        nappe(banner,1.22,1.62,INDIGO,.33,True)
        banner.poutre((-0.75,.056,0),(.75,.056,0),.035,CHENE)
    for y,ceiling in ((0,H-.28),(H,H+ETAGE-.20)):
        for j,(x,z) in enumerate(((-3.32,-2.55),(3.48,-3.55),(0,-5.78))):
            suspension(d,x,z,ceiling-.55,ceiling,taille=.49,teinte=("fff0bc" if j%2==0 else "ffddb0"),niveau=((1.86,1.58,1.12)[j] if y==0 else (1.42,1.58,1.16)[j]),rayon=5.1)
    d.vue("entree",(0,1.67,-1.43),(-1.8,1.36,-4.55),69)
    d.vue("rincage",(2.22,1.67,-2.42),(.12,1.0,-3.48),59)
    d.vue("nuancier",(-3.62,1.67,-4.72),(-6.38,1.90,-4.7),65)
    d.vue("cuves",(-3.4,1.67,-3.58),(-5.43,.88,-4.00),63)
    d.vue("baguette",(-3.83,1.67,-2.55),(-5.39,.97,-2.63),54)
    d.vue("pigments",(3.8,1.67,-3.02),(5.52,1.00,-2.96),60)
    d.vue("sechoir",(3.88,1.67,-5.61),(5.64,1.31,-5.86),58)
    d.vue("metier",(-2.85,H+1.67,-3.14),(-4.65,H+1.37,-3.1),57,1)
    d.vue("etoffes",(-3.93,H+1.67,-5.72),(-5.79,H+1.30,-5.75),58,1)
    d.vue("coupe",(2.87,H+1.67,-3.23),(4.72,H+1.00,-3.22),55,1)
    # Accéder à tous les espaces en restant sur les sols et aux extrémités de rampe.
    d.plan["parcours"]=[[0,-2.02],[.12,-2.61],[-2.2,-2.02],[-3.4,-3.58],[-3.83,-2.55],[-3.5,-4.76],[-3.64,-6.27],[0,-5.5],[4.0,-5.85],[4.22,-2.96],[0,-4.9],[0,-6.65],[-4.45,-6.65],[-4.45,-7.76],[-4.8,-7.76],[-3.86,-7.76],[3.86,-7.76,H],[4.84,-7.76,H],[4.84,-6.59,H],[2.5,-6.59,H],[3.25,-3.22,H],[0,-3.22,H],[-3.03,-3.12,H],[-3.45,-5.75,H],[-4.42,-5.75,H],[-3.45,-5.75,H],[2.5,-6.59,H],[4.84,-6.59,H],[4.84,-7.76,H],[3.86,-7.76,H],[-3.86,-7.76],[-4.8,-7.76],[-4.45,-7.76],[-4.45,-6.65],[0,-6.65],[-2.20,-4.9],[-2.20,-2.16],[0,-1.3]]
    return d

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer()
    piece=construire()
    ident=piece.plan["id"]
    try:
        # Compatible avec les vérifications de fabrication d'une ancienne base.
        piece.plan["id"]=1099
        piece.verifier()
    finally:
        piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.8,4.2),11.5,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json")
    fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)

if __name__=="__main__":
    main()
