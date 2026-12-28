"""Blender 4.5. Le rempart ouvert au levant et la volée éventrée de la terre haute."""
from math import cos, sin, tau, pi
import random

from ensembles_blender import anneau
from botanique import limbe as feuille
from maillage import Y, melange, rotation, GRÈS, LAITON, TRONC, CUIVRE, PETALE
from vestiges import SEUILS

PIERRE=("b8ae98","c6bc9e","bdb79f","b1b19b","aaa288","d6c9a9","baaf8e")
BRONZE, PATINE="c49964","59887c"


class Porche:
    """V vers le promeneur, U à sa droite. Tirages du menu détail indépendants."""
    def __init__(self,o,p,haut,fin,dalles):
        self.o=o
        self.haut=haut
        self.fin=fin
        self.seuil=t=SEUILS["Sortie" if haut else "Ruines"]
        self.u,_,self.v=rotation(t.angle)
        self.p=p-self.v*t.recul
        self.g=random.Random(301311 if haut else 703171)
        self.d=random.Random(301312 if haut else 703172)
        self.dalles=dalles

    def lieu(self,x,y,z):
        return self.p+self.u*x+Y*y+self.v*z

    def pierre(self,pos,taille,ton,axes=None,biseau=.06):
        """Lit stable, quatre éclats indépendants et deux lèvres de fracture."""
        axes=axes or (self.u,Y,self.v)
        if not self.fin:
            self.o.bloc(pos,taille,ton,GRÈS,axes)
            return
        a,h,b=[q*.5 for q in taille]
        d=self.d
        u,w,v=axes
        m=min(.46*h,.31*a,.31*b,biseau)
        lignes=[]
        for j,(y,jeu) in enumerate(((-h,.63),(-h+.76*m,0.),(h-1.08*m,0.),(h,1.))):
            x=a-m*jeu
            z=b-m*jeu
            pans=[]
            for k,(s,t) in enumerate(((-1,-1),(-1,1),(1,1),(1,-1))):
                e=m*d.uniform(.47,1.68)
                dx,dz=m*d.uniform(.0,.47),m*d.uniform(.0,.52)
                courbe=[pos+w*y+u*(s*(x-e))+v*(t*(z-dz)),
                        pos+w*y+u*(s*(x-dx))+v*(t*(z-e))]
                pans.extend(courbe[::-1] if k%2 else courbe)
            lignes.append(pans)
        self.o.face(lignes[0][::-1],melange(ton,.62),GRÈS)
        self.o.face(lignes[-1],melange(ton,1.06),GRÈS)
        for j,(base,dessus) in enumerate(zip(lignes,lignes[1:])):
            for i in range(8):
                teinte=melange(ton,(.694,1.,1.16)[j]*d.uniform(.9,1.11))
                self.o.face((base[i-1],base[i],dessus[i],dessus[i-1]),teinte,GRÈS)

    def marches(self):
        # Un appui continu sous les joints, une vraie contremarche à chaque nez.
        t=self.seuil
        d=self.d
        base=self.dalles
        if not self.fin:
            for a,b,y,z in t.appuis():
                q0=self.lieu(0.,y-t.cote,a)
                q1=self.lieu(0.,z-t.cote,b)
                cote=self.u*5.132
                base.face([q0-cote,q1-cote,q1+cote,q0+cote],PIERRE[1],GRÈS)
            return
        for j,(z0,z1,h) in enumerate(t.lignes()):
            z=(z0+z1)*.5
            y=h-t.cote
            q=self.lieu(0.,y,z)
            base.bloc(q-Y*.36,(10.25,.662,z1-z0-.019),"544d43",GRÈS,(self.u,Y,self.v))
            demarches=j>=t.assises
            joints=[-5.132]
            for i in range(1,7):
                decal=(.29 if j%2 else -.29) if demarches else 0.
                joints.append((i-3.5)*1.47+decal+d.uniform(-.094,.088))
            joints.append(5.132)
            for i,(a,b) in enumerate(zip(joints,joints[1:])):
                e=d.uniform(.004,.012)
                haut=.267 if demarches else .164
                centre=q+self.u*((a+b)*.5)-Y*(haut*.5+d.uniform(.0,.004))
                ton=PIERRE[(i+2*j)%7]
                if demarches:
                    ton=melange(ton,.836 if self.haut else .721)
                debut=len(base.uv2)
                base.taille_douce(centre,(b-a-.015,haut,z1-z0-e),ton,GRÈS,(self.u,Y,self.v),0,.017)
                for k in range(debut,len(base.uv2)):
                    base.uv2[k]=(GRÈS,1.-(19. if demarches else 18.))
                # Trait en retrait dans la tranche de quelques marches.
                if demarches and (i+2*j)%4!=2:
                    pos=centre-self.v*((z1-z0-e)*.5)+Y*.061
                    base.bloc(pos,(b-a-.054,.021,.012),PATINE,CUIVRE,(self.u,Y,self.v))

    def parapet(self):
        o=self.o
        u,v=self.u,self.v
        r=self.g
        # Le noyau sombre passe sous la fouille et arrête le jour aux joints.
        for k in (-1,1):
            o.bloc(self.lieu(k*7.9,1.,-2.47),(4.96,6.83,6.97),"756d5c",GRÈS,(u,Y,v))
            for j in range(8):
                y=-.625+.727*j
                for i in range(3):
                    q=self.lieu(k*(6.13+i*1.72),y,1.186)
                    self.pierre(q,(1.714,.721,.74),r.choice(PIERRE))
                for i in range(4):
                    q=self.lieu(k*10.416,y,-.083-i*1.83)
                    self.pierre(q,(.67,.716,1.817),r.choice(PIERRE))
                for i in range(4):
                    q=self.lieu(k*5.19,y,-.114-i*1.825)
                    self.pierre(q,(.973,.712,1.809),melange(r.choice(PIERRE),.644))
            for j,y in enumerate((.154,.487,4.118,4.428)):
                q=self.lieu(k*7.87,y,-2.375)
                o.taille_douce(q,(5.972,.243 if j%2 else .294,7.99),
                               PATINE if j==2 else PIERRE[j],CUIVRE if j==2 else GRÈS,(u,Y,v),1,.039)
            # Une tablette large et des redans à des hauteurs inégales.
            for j in range(4):
                z=.439-j*1.91
                self.pierre(self.lieu(k*8.15,4.98,z),(5.14,.453,1.89),PIERRE[j])
                n=([2,1,1,2] if k==-1 else [0,1,0,0])[j] if self.haut else (
                    [0,0,1,2] if k==-1 else [3,3,1,4])[j]
                for i in range(n):
                    q=self.lieu((9.896-r.uniform(-.086,.096))*k,5.495+i*.611,z)
                    self.pierre(q,(1.49,.62,1.891),r.choice(PIERRE),biseau=.118)
                if n:
                    self.pierre(self.lieu(9.866*k,5.317+n*.611,z),(1.782,.282,2.008),PIERRE[3])
        # Vers l'amont, six lits de part et d'autre du mur plein, puis l'amorce
        # d'un fronton. La construction reste lisible par l'arrière en vol.
        o.bloc(self.lieu(0.,1.31,-5.988),(11.64,7.95,1.32),"706b5b",GRÈS,(u,Y,v))
        for j in range(15):
            n=(10 if j%2==0 else 11) if j<10 else (6,5,5,4,3)[j-10]
            l=21.4 if j<10 else (12.31,11.06,9.44,7.91,5.71)[j-10]
            y=-1.87+.676*j
            for i in range(n):
                x=(i+.5-n*.5)*l/n
                pos=self.lieu(x,y,-6.544+r.uniform(-.092,.078))
                self.pierre(pos,(l/n-.013,.677,1.244),melange(r.choice(PIERRE),.847),biseau=.097)
            if j in (4,8):
                o.taille_douce(self.lieu(0.,y+.322,-7.11),(l+.14,.175,.587),PIERRE[4],GRÈS,(u,Y,v),1,.036)
        self.revers()
        if self.haut: return
        for k in (-1,1):
            for x in (4.38,8.805):
                for i in range(6 if x>6. else 9):
                    pos=self.lieu(k*x,-1.69+i*.903,-7.24)
                    self.pierre(pos,(2.-.081*i,.914,2.62-.183*i),r.choice(PIERRE),biseau=.109)
                y=3.294 if x>6. else 6.
                self.pierre(self.lieu(k*x,y,-7.185),(1.998,.397,1.563),PIERRE[5])
                if self.fin:
                    o.taille_douce(self.lieu(k*x,y-.13,-7.26),(2.02,.079,1.47),PATINE,CUIVRE,(u,Y,v),1,.067)

    def revers(self):
        # Côté haut des cannelures adossées encadrent la rosace, côté bas
        # on voit le flanc cassé de la courtine et son dernier contrefort.
        u,v=self.u,self.v
        o=self.o
        if self.haut:
            for k in (-1,1):
                for i in range(2):
                    q=self.lieu(k*(3.25+3.46*i),0.,-7.129)
                    h=5.56-i*1.261
                    o.fut(q-Y*2.174,q+Y*.414,.786,.663,PIERRE[4],GRÈS,11)
                    o.fut(q+Y*.33,q+Y*h,.588,.459,PIERRE[i+1],GRÈS,13,nuance=.165)
                    if self.fin:
                        for m in range(6):
                            a=pi*(m+.5)/6
                            radial=u*cos(a)-v*sin(a)
                            o.fut(q+Y*.354+radial*.575,q+Y*h+radial*.44,.054,.048,PIERRE[1],GRÈS,6)
                    o.fut(q+Y*(h-.17),q+Y*(h+.16),.49,.674,PATINE,CUIVRE,13)
                    self.pierre(q+Y*(h+.235),(1.368,.265,1.343),PIERRE[6],biseau=.061)
            self.soleil(self.lieu(0.,3.721,-7.16),1.659,-v)
            if self.fin:
                for k in (-1,1):
                    p=self.lieu(k*2.114,4.954,-7.165)
                    o.fut(p,p-v*.291,.237,.305,PATINE,CUIVRE,8)
                    o.fut(p-v*.287,p-v*.39,.138,.117,BRONZE,LAITON,8)
        else:
            for i in range(9):
                x=-9.217+.879*i
                q=self.lieu(x,-.107,-7.47-.213*cos(i*2.9))
                self.pierre(q,(1.478,.996+.28*sin(i),1.177),PIERRE[(i+2)%7],rotation(.39-i*.49),.116)
            # Semelle de la frise brisée en trois tronçons.
            for i in range(3):
                q=self.lieu(-5.41+i*2.56,.69-i*.194,-7.478)
                a=.04*(i-1)
                v1=v*cos(a)+u*sin(a)
                u1=u*cos(a)-v*sin(a)
                o.taille_douce(q,(2.497,.486,.935),PIERRE[1],GRÈS,(u1,Y,v1),0,.081)

    def goutte(self):
        # Le motif vertical, vu depuis la terre haute, court de la
        # troisième rangée du tympan à la base de l'arc intérieur.
        o=self.o
        u,v=self.u,self.v
        p=self.lieu(0.,3.794,-5.121)
        o.fut(p,p+v*.241,.893,.924,"4d716d",CUIVRE,4)
        o.fut(p+v*.22,p+v*.295,.81,.787,"956737",LAITON,4)
        o.fut(p+v*.251,p+v*.341,.641,.634,"327272",CUIVRE,4)
        o.fut(p+v*.297,p+v*.443,.29,.221,"b4a366",LAITON,7)
        for k in (-1,1):
            q=p+u*(1.105*k)
            o.poutre(q-u*k*.71+Y*.426,q+u*k*.57+Y*.663,.171,PATINE,CUIVRE)
            o.poutre(q-u*k*.699-Y*.399,q+u*k*.57-Y*.648,.192,PATINE,CUIVRE)
            if self.fin:
                for i in range(3):
                    t=q+u*(.46*i*k)
                    o.fut(t-v*.224,t+v*.217,.129-.03*i,.138-.041*i,BRONZE,LAITON,8)

    def voute(self):
        # Trois lits de profondeur. À la sortie, le jour entre par la brèche
        # de la première arcade. Le rempart conserve sa clef au couchant.
        o=self.o
        u,v=self.u,self.v
        r=self.g
        for k in (-1,1):
            for j,(z,x,y,h) in enumerate(((.836,5.08,.46,4.14),(-1.32,4.7,.1,4.99),(-3.775,4.391,.12,5.1))):
                b=self.lieu(k*x,y,z)
                self.pierre(b,(1.27,h,1.385),melange(PIERRE[2+j],1.-j*.162))
                for dy,w,teinte in ((1.281,1.441,"957d59"),(1.47,1.672,PATINE),(1.691,1.806,"c1bba1")):
                    o.taille_douce(self.lieu(k*x,.69+dy,z),(w,.226,w),teinte,
                                   CUIVRE if teinte==PATINE else GRÈS,(u,Y,v),1,.096)
                if self.fin:
                    for m in (-1,1):
                        a=b+u*(.522*m)+v*.679
                        o.fut(a-Y*1.29,a+Y*(1.961-y),.093,.082,BRONZE,LAITON,7)
            if self.fin:
                self.pierre(self.lieu(k*5.106,.266,1.48),(1.48,.46,.619),PIERRE[1])
        for j,(w,h,avant,fond,n) in enumerate(((4.456,4.88,1.64,-.922,23),(4.055,4.21,-.941,-3.15,19),
                                               (3.712,3.69,-3.178,-6.32,17))):
            centre=self.lieu(0.,2.52,0.)
            for i in range(n):
                b,c=pi*(i+.012)/n,pi*(i+.988)/n
                cle=i==n//2
                t=(1.87 if cle else 1.53+r.uniform(-.135,.19))*(1.-.096*j)
                z=avant+(.314 if cle else r.uniform(-.056,.059))
                if self.haut and (j==0 and 5<=i<15 or j==1 and 8<=i<12):
                    continue
                def coin(angle,e):
                    return centre+u*((w+e)*cos(angle))+Y*((h+e)*sin(angle))
                face=[coin(b,0.),coin(b,t),coin(c,t),coin(c,0.)]
                ton=melange(PIERRE[(i+2*j)%7] if not cle else "e5d7b8",1.-.144*j)
                o.face([q+v*z for q in face],ton,GRÈS)
                o.face([q+v*fond for q in reversed(face)],melange(ton,.845),GRÈS)
                for k in range(4):
                    q,g=face[k-1],face[k]
                    o.face([q+v*fond,g+v*fond,g+v*z,q+v*z],melange(ton,.822),GRÈS)
                if self.fin:
                    for e,mat,co,l in ((.198,LAITON,BRONZE,.071),(.481,CUIVRE,PATINE,.316),(.755,LAITON,BRONZE,.098)):
                        o.poutre(coin(b,e)+v*z,coin(c,e)+v*z,l,co,mat)
                    if j==0 or cle:
                        q=coin((b+c)*.5,1.041)+v*(z-.017)
                        o.fut(q,q+v*.106,.087,.134,BRONZE,LAITON,4,angle=(b+c)*.5)
            if (self.haut and j==2) or (not self.haut and j==0):
                self.soleil(centre+Y*(h+.894)+v*(avant+.261),.852 if j==0 else .69,v)
        # Fermer le tympan contre la troisième couronne.
        for j in range(10):
            n=(5 if j%2 else 4) if j<9 else 3
            l=8.94 if j<8 else (7.7 if j==8 else 5.85)
            for i in range(n):
                q=self.lieu((i+.5-n*.5)*l/n,-.834+j*.773,-5.644)
                self.pierre(q,(l/n-.017,.773,1.137),melange(r.choice(PIERRE),.61))
        if self.haut:
            self.goutte()
        else:
            self.soleil(self.lieu(0.,4.923,-5.128),.894,v)

    def soleil(self,p,r,v):
        # Reflets étagés du bronze sur le médaillon enchâssé dans la pierre.
        o=self.o
        u=self.u if self.v.dot(v)>0. else -self.u
        o.fut(p,p+v*.132,r*.923,r,PATINE,CUIVRE,14)
        o.fut(p+v*.113,p+v*.208,r*.87,r*.801,"cda366",LAITON,14)
        if not self.fin: return
        fond=p+v*.205
        o.fut(fond-v*.036,fond+v*.048,.714*r,.659*r,"356f74",CUIVRE,24)
        o.fut(fond+v*.016,fond+v*.155,r*.252,r*.194,"e6be72",LAITON,11)
        for k in range(12):
            e=k*tau/12
            t=u*cos(e)+Y*sin(e)
            w=Y*cos(e)-u*sin(e)
            q=fond+v*.064+t*(.457*r)
            o.taille_douce(q,((.311 if k%3 else .448)*r,.088*r,.057),"dfbb7b",LAITON,(t,w,v),0,.016)
        anneau(o,fond+v*.005,u,Y,r*.804,.028,"bd8942",LAITON,32)

    def debris(self):
        # L'éboulis et les tambours brisés ferment les marches après le
        # dernier palier. Le sommet de la voûte reste visible derrière eux.
        u,v=self.u,self.v
        g=self.g
        t=self.seuil
        bas=.0845-t.marches*t.hauteur
        for j in range(3):
            n=7 if j<2 else 11
            for i in range(n):
                x=(i+.5-n*.5)*7.69/n
                h=(.96+.69*abs(x) if self.haut else 1.274+.44*abs(x+.67))* (1.-.2*j)
                d=.86 if j<2 else .441
                a=t.angle+g.uniform(-.26,.26)
                u1,_,v1=rotation(a)
                e=g.uniform(-.614,.594) if self.haut else g.uniform(-1.074,.88)
                axes=(u1*cos(e)+Y*sin(e),Y*cos(e)-u1*sin(e),v1)
                q=self.lieu(x+.192*sin(i*1.8+j),bas+h*(.12+j*.326),-5.058-j*.197+g.uniform(-.174,.169))
                self.pierre(q,(g.uniform(1.34,1.864)-j*.318,h*g.uniform(.92,1.19),d+.28),
                            melange(g.choice(PIERRE),g.uniform(.56,.85)),axes,.13)
        for k in (-1,1):
            for j in range(6):
                z=.144-.74*j
                x=(3.971-g.uniform(.09,.63))*k
                y=.0845-max(0.,.51-z)*t.hauteur/t.giron
                m=g.uniform(.571,1.25)
                q=self.lieu(x,y+.094,z)
                a=t.angle+g.uniform(-.61,.61)
                self.pierre(q,(1.486,.642*m,1.22),g.choice(PIERRE),rotation(a),.131)
        if self.haut:
            # Trois sections d'une colonnette tombée dans la brèche.
            p=self.lieu(1.55,bas+.56,-4.421)
            oblique=(-u+Y*.326+v*.087).normalized()
            for j in range(3):
                q=p+oblique*(j*1.403)
                self.o.fut(q,q+oblique*1.351,.567,.538,PIERRE[j],GRÈS,11,nuance=.137,angle=t.angle)
                self.o.fut(q+oblique*.047,q+oblique*.192,.594,.587,PATINE,CUIVRE,11)
        else:
            # Une partie de la courtine s'est versée au pied du fût rompu.
            for j in range(3):
                for i in range(5-j*2):
                    q=self.lieu(-10.347+i*1.16+j*1.023,.047+j*.487,4.04+g.uniform(-.45,.49))
                    self.pierre(q,(1.472,.88,1.203),g.choice(PIERRE),rotation(t.angle+g.uniform(-.64,.52)),.17)

    def batir(self):
        self.marches()
        self.parapet()
        self.voute()
        self.debris()

    def rocaille(self,ancrer):
        self.ancrer=ancrer
        # Sur la corniche, des rosettes bleu vert, en bas des touffes
        # blondes. Les racines partent du joint entre deux blocs.
        if not self.fin: return
        d=self.d
        u,v=self.u,self.v
        for k in (-1,1):
            for i in range(4):
                self.fleurir(self.lieu(k*(.706+i*.574),7.827,-6.776),d.uniform(.511,.904))
            for i in range(7):
                z=d.uniform(-4.77,.62)
                p=self.lieu(k*d.uniform(6.97,8.935),5.173,z)
                self.fleurir(p,.97+d.uniform(-.35,.61))
            for j in range(6):
                z=d.uniform(-.2,.23)-.732*j
                h=.0845-max(0.,.51-z)*self.seuil.hauteur/self.seuil.giron
                x=k*d.uniform(2.641,3.55)
                p=self.lieu(x,h-.16,z)
                self.fleurir(p,d.uniform(.684,1.14))
            for j in range(9):
                z=d.uniform(1.862,3.449)
                p=self.lieu(k*d.uniform(4.01,5.63),-.065,z)
                self.fleurir(p,d.uniform(.588,1.038))
            for j in range(3):
                p=self.lieu(k*(3.894-j*.41),-.986,-4.132+d.uniform(-.179,.191))
                self.fleurir(p,.753)
        if self.haut:
            # Deux rangs de fleurons au-dessus du jour.
            for k,n in ((1,4),(-1,7)):
                for j in range(n):
                    a=(.238+j*.138)
                    p=self.lieu(k*5.679*cos(a),2.52+6.142*sin(a),1.585)
                    self.fleurir(p,d.uniform(.414,.781))

    def fleurir(self,p,r):
        d=self.d
        # Rechercher le dessus, puis la face des parements sur les arêtes.
        # Si les deux rayons manquent, seule la terre de l'approche peut
        # recevoir une plante. Laisser les corniches sans appui dégagées.
        sol=self.ancrer(p,Y,1.074,.042)
        if sol is not None:
            p=sol
        elif p.y>self.seuil.cote+.142:
            face=self.ancrer(p,self.v,.46,.017)
            if face is None: return
            p=face
        elif p.y<self.seuil.cote-.33:
            return
        else:
            p=p.copy()
            p.y=self.seuil.cote-.041
        palette=("578b66","417654","6e9a43","508979") if self.haut else ("847a36","719037","64833c","9aa044")
        n=d.randrange(11,17)
        for j in range(n):
            a=tau*(j+d.uniform(-.31,.27))/n
            axe=self.u*cos(a)+self.v*sin(a)
            biais=Y.cross(axe)
            b=d.uniform(.15,.55)*r
            h=(.794-b)*d.uniform(.52,1.04)*r
            w=d.uniform(.034,.079)*r
            # Les lames extérieures retombent. Les jeunes pousses du coeur
            # s'inclinent à peine et laissent dépasser les étamines.
            feuille(self.o,p,axe*b+Y*h,Y-axe+biais*d.uniform(-.397,.534),
                    w,d.choice(palette),"coeur" if self.haut else "ovale",1,.266,.179,d.uniform(-.69,.55))
        for _ in range(d.randrange(1,4)):
            haut=Y*d.uniform(.488,.814)*r
            t=p+haut+self.u*d.uniform(-.247,.308)+self.v*.121
            q=t.lerp(p,.517)+self.u*d.uniform(-.071,.068)
            self.o.courbe([p,q,t],(.012*r,.008*r,.006*r),"4c7136",TRONC,5)
            normale=(Y+self.v*d.uniform(.42,1.61)+self.u*d.uniform(-1.32,1.32)).normalized()
            a=normale.cross(self.u).normalized()
            b=normale.cross(a)
            couronne=6 if self.haut else 9
            teinte=d.choice(("978be9","797ed6","c4c1ed")) if self.haut else d.choice(("f0b858","efdcab","e7e5d0"))
            for i in range(couronne):
                angle=tau*(i+d.uniform(-.099,.129))/couronne
                direction=a*cos(angle)+b*sin(angle)
                hauteur=(direction+normale*d.uniform(.183,.493))*r*d.uniform(.088,.114)
                feuille(self.o,t,hauteur,normale,self.haut*.018*r+.032*r,melange(teinte,d.uniform(.86,1.076)),
                        "petale",0,.224,-.083,.112,PETALE)
            self.o.boule(t+normale*.016*r,(.027*r,.024*r,.029*r),"eeb13f",PETALE,7,3)
