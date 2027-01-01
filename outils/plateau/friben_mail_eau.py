"""Deux terrasses au-dessus des étangs et une échancrure rocheuse du lac."""
# ruff: noqa: F403,F405
from friben_mail_bosquets import *
from stachion_marais_pilotis import Pilotis
from gradins_blender import balustrade,parcours
import friben_mail_plan as plan


class Jetée(Pilotis):
    def __init__(self,g,sol,nom,col):
        super().__init__(g,sol,nom+"Mail",plan.SITES[nom],teinte=col,graine=80733)
        self.cle="mail_pieux_"+nom.lower()

    def rambarde(self,a,b):
        if (b-a).length<.067:return
        balustrade(self.o,self.c,list(parcours([a,b])),0.,pierre=TUF,metal=self.teinte,
                   main=BOISSON,hauteur=1.023,rythme=2.847,colonnes=False,bornes=False)
        n=ceil((b-a).length/2.716)
        u=b-a
        u.y=0.
        u.normalize()
        v=u.cross(Y)
        for k in range(n+1):
            t=a.lerp(b,k/n)
            clé=tuple(round(q,2) for q in t)
            if clé not in self.poteaux:
                self.poteaux.add(clé)
                self.o.fut(t-Y*.245,t+Y*1.214,.111,.094,self.teinte,FER,8)
                disque(self.d,t+Y*1.192,Y,.164,.082,OR,LAITON,8)
                self.nb+=1
                if self.nb%11==4 and not (abs(t.z-771.)<1.38 and -207.<t.x<-180.):
                    self.o.fut(t+Y*1.14,t+Y*1.726,.066,.053,self.teinte,FER,6)
                    lanterne(self.d,t+Y*1.926,u,.934,"ffe09a")
            if k==n:continue
            q=a.lerp(b,(k+.5)/n)+Y*.64
            self.o.poutre(t+Y*.902,q,.044,self.teinte,FER)
            self.o.poutre(a.lerp(b,(k+1)/n)+Y*.902,q,.044,self.teinte,FER)
            disque(self.d,q,v,.144,.109,OR,LAITON,6)


def bouton(l,p,u,n):
    # Un oeil émaillé au milieu d'un éventail de brins, monté sur une tige à pans.
    v=Y.cross(u)
    l.fut(p,2.035,.162)
    q=p+Y*2.173
    for i in range(-4,5):
        d=u*sin(i*.36)+Y*cos(i*.36)
        l.o.poutre(q,q+d*(1.521-.169*abs(i)),.056,OR,LAITON)
        t=q+d*(1.41-.169*abs(i))
        a=v.cross(d)
        feuille(l.d,t-d*.459,d*.813+v*.071,a*.156,n,0.,ÉMAIL)
        disque(l.d,t,v,.082,.102,OR,LAITON,8)
    for k in (-1,1):rosace(l.o,q+v*.073*k,-u*k,Y,.411,n,n=7)


def ponant(l):
    o,d=l.o,l.d
    centre=P(-176.,2.278,771.)
    c=centre+Y*4.186
    # Nervures des deux peaux d'un pavillon en forme de bouton de nénuphar.
    def pétale(j,u,r):
        a,b=((6.82,1.173),(5.281,.336),(3.819,.85),(1.942,2.327),(.77,4.479))[r]
        return c+radial((j+u-.5)*tau/12)*(a-.462*abs(u))+Y*(b+(.782 if r<2 else .324)*abs(u))
    for j in range(12):
        u,v=radial(j*tau/12),radial((j+.5)*tau/12)
        a=centre+v*5.481
        l.fut(a,4.51,.218)
        o.poutre(a+Y*3.211,c+v*3.887,.113,BOISSON,BOIS)
        for s in (-.5,0.):
            for r in range(4):
                t=[pétale(j,s,r),pétale(j,s+.5,r),pétale(j,s+.5,r+1),pétale(j,s,r+1)]
                o.face(t,(PRUNE,"be5566","ab586e",PRUNE)[r],TUILE)
                o.face([p-Y*.076 for p in reversed(t)],LIN if r%2 else CREME,GRÈS)
                for k in ((0,3),(0,1)):
                    o.poutre(t[k[0]],t[k[1]],.112 if k[1]==3 else .103,OR if k[1]==3 else CHENE,LAITON)
        b=pétale(j,0.,0)
        disque(d,b,Y,.106,.183,OR,LAITON,8)
        l.lampe(b-Y*.411,u,1.028,.727,4.24)
        if j in (1,4,7,10):
            greffer(l.g,PAIRE[1],centre+u*4.717,j*tau/12+pi/2,.726)
    disque(o,c+Y*4.531,Y,1.026,.255,OR,LAITON,16)
    o.boule(c+Y*5.13,(.521,.907,.521),PRUNE,ÉMAIL,16,7)
    for j in (0,1):anneau(d,c+Y*3.887,radial(j*pi/2),Y,1.581,.058,OR,LAITON,34)
    for i in range(5):anneau(o,c+Y*(.171+i*.284),X,Z,5.344-i*.719,.103,BOISSON,BOIS,24)
    disque(o,c+Y*1.424,Y,2.5,.123,PRUNE,ÉMAIL,20)
    rosace(d,c+Y*1.287,X,Z,1.991,PRUNE,n=12)
    o.poutre(c+Y*.377,c+Y*1.404,.075,OR,LAITON)
    l.lampe(c+Y*.241,Z,2.83,1.61,8.247)
    # La lunette du couchant laisse libre le retour par le milieu.
    a=P(-208.417,1.623,771.)
    for s in (-1,1):
        p=a+Z*s*3.614
        bouton(l,p,X,PRUNE)
        o.poutre(p+Y*1.699,p-Z*s*1.047+Y*2.898,.176,CHENE,BOIS)
    a+=Y*3.176
    for r,e,t in ((3.061,.193,PRUNE),(2.827,.054,OR),(3.637,.092,OR)):
        anneau(o,a,Z,Y,r,e,t,LAITON,54)
    for j in range(29):
        u=Z*cos(j*tau/29)+Y*sin(j*tau/29)
        q=a+u*3.377
        chevron(d,q+X*.114,u,X.cross(u),.28,.197,OR if j%2 else PRUNE)
        o.poutre(a+u*3.062,a+u*3.653,.043,OR,LAITON)


def levant(l):
    o,d=l.o,l.d
    a=P(189.,7.751,760.)
    for s in (-1,1):
        bouton(l,a+Z*6.817*s,X,VIF)
        for j in (-1,1):greffer(l.g,PAIRE[2],a+X*5.004*j+Z*s*6.392,0.,1.16)
    aurore(l,a)
    a=P(229.,2.114,760.)
    # Un couvert à deux ailes. Des vases de verre s'abritent dans l'évidement central.
    for j in (-1,1):
        p=a+Z*5.075*j
        for i in range(-2,3):
            u=p+X*(3.073*i)
            cintre(o,u+Y*2.981,Z,X,4.136,3.124,.175,.196,VIF,FER,20)
            for s in (-1,1):
                q=u+Z*(4.183*s)
                l.fut(q,3.125,.151,CREME)
                if i<2:
                    o.poutre(q+Y*3.,q+Y*3.+X*3.075,.127,BLEU,FER)
                    cable(o,q+Y*2.656,q+Y*2.656+X*3.075,.517,.028,OR,9)
            if i>=2:continue
            for k in range(12):
                def verre(t,m):
                    a=t*pi/12
                    return u+Y*2.981+X*m*3.073+Z*cos(a)*4.217+Y*sin(a)*3.207
                a0,a1,b1,b0=verre(k,0),verre(k+1,0),verre(k+1,1),verre(k,1)
                o.poutre(a0,b0,.073,OR,LAITON)
                if k in (3,4,7,8):continue
                o.face([a0,a1,b1,b0],(CIEL,LAGON,"437b92","225273")[k%4],ÉMAIL)
                d.face([b0-Y*.042,b1-Y*.042,a1-Y*.042,a0-Y*.042],LIN,TOILE)
            o.poutre(u+X*1.54+Y*5.076,u+X*1.54+Y*6.277,.044,OR,LAITON)
            l.lampe(u+X*1.54+Y*4.812,Z,1.231,1.12,6.826)
        for k in range(9):
            b=p+X*(k-4)*1.193+Z*3.074*j
            if k in (3,4,5):continue
            t=b+Y*(2.191+sin(k*1.407)*.484)
            o.poutre(t,b+Y*5.186,.038,OR,LAITON)
            o.boule(t,(.349,.462,.349),CIEL,VITRE,10,5)
            anneau(d,t,Z,X,.367,.027,OR,LAITON,13)
            disque(d,t+Y*.381,Y,.154,.132,OR,LAITON,8)
            greffer(l.g,PAIRE[2],b,0.,.827)
            for i in range(7):
                w=radial(i*2.4)
                feuille(d,t+Y*.443,w*.379+Y*(.427+i*.032),w.cross(Y)*.144,l.r.choice(FEUILLES))
        greffer(l.g,PAIRE[1],p+Z*j*2.949,(pi if j>0 else 0.),.928)
    for s in (-1,1):
        q=a+X*6.15*s+Y*3.217
        o.poutre(q-Z*.984,q+Z*.984,.121,BLEU,FER)
        l.lampe(q-Y*.265,Z,1.161)


def construire(g,sol):
    for nom,t in zip(plan.SITES,(PRUNE,VIF,LAQUE)):
        l=Jetée(g,sol,nom,t).fabriquer()
        l.livrer()
    for nom,fonction in (("Lunette",ponant),("Serres",levant)):
        l=Lot(g,"mail_"+nom.lower(),nom+"Etang")
        fonction(l)
        l.ajouter()


def aurore(l,p):
    """Deux ailes de faïence s'écartent sur le grand jour avant la descente vers la serre."""
    o,d=l.o,l.d
    q=p-X*1.633
    centre=q+Y*7.645
    for s in (-1,1):
        a=q+Z*5.211*s
        l.fut(a,4.466,.317,CREME)
        pied=a+Y*4.209
        vers=Z*s
        b=q+vers*2.636+Y*4.315
        o.courbe([pied,b,q+vers*1.193+Y*5.294,centre-Y*1.953],
                 [.181,.261,.119,.084],BLEU,FER,8)
        o.poutre(a+Y*2.226,b,.127,BOISSON,BOIS)
        l.lampe(b-Y*.484,vers,1.426,1.832)
        for k in range(9):
            u=k/8
            f=b.lerp(pied,u)
            t=q+vers*(1.736+u*7.19)+Y*(6.19+u*5.984+sin(u*pi)*1.419)
            v=f.lerp(t,.527)-vers*.671+X*.462
            m=v.lerp(t,.685)+Y*.29-X*.229
            o.courbe([f,v,m,t],[.116,.138,.071,.032],OR,LAITON,6)
            # Plumes pliées de chaque côté de la nervure. Le revers se voit au retour.
            for j in (-1,1):
                e=(vers*j*.376+Y*.081)*(.817+u*.318)
                teinte=(CIEL,LAGON,VIF,BLEU,CIEL,VIF,LAQUE,VIF,BLEU)[k]
                o.face([f,v,v+e-X*.331],teinte,ÉMAIL)
                o.face([v,m,m+e*.535-X*.21,v+e-X*.331],teinte,ÉMAIL)
                o.face([m,t,m+e*.535-X*.21],teinte,ÉMAIL)
            disque(d,m-X*.165,X,.183,.134,HELIOS,LAITON,9)
            disque(d,m-X*.237,X,.139,.028,BLEU,ÉMAIL,9)
        cable(d,a+Y*4.293,centre+Z*s*2.137,.475,.041,OR,11)
    for r,e,ton in ((2.199,.127,BLEU),(1.799,.061,OR)):
        anneau(o,centre,Z,Y,r,e,ton,LAITON,48)
    for k in range(24):
        u=Y*cos(k*pi/12)+Z*sin(k*pi/12)
        chevron(d,centre+u*2.006,u,X.cross(u),.289,.224,OR)
        if k%2==0:
            o.poutre(centre+u*1.731,centre+u*(2.614+.491*(k%4==0)),.072,HELIOS,LAITON)
        if k%3==0:o.poutre(centre,centre+u*1.866,.056,BLEU,FER)
    disque(o,centre,X,.917,.396,BLEU,ÉMAIL,16)
    for s in (-1,1):rosace(o,centre+X*.196*s,-Z*s,Y,1.061,OR,n=12)
