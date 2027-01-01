"""Bain du sous-sol occidental. La coupole s'arrête sous le pavage."""
# ruff: noqa: F403,F405
from stachion_galey_ouvrage import *
from stachion_galey_logis import table, cruche


def bain(lot,p):
    o,d,r=lot.o,lot.d,lot.r

    def q(a,ray,h):
        return p+orientation(a)[1]*ray+Y*h

    for j in range(24):
        a,b,c=(radians(j*15.+k) for k in (-7.5,7.5,0.))
        u,v=orientation(c)
        # Trente centimètres de marches jusqu'à l'eau opaque.
        for r0,r1,h,ton in ((4.396,4.963,-.281,"8cbeab"),(4.963,5.451,-.141,LIN),
                             (5.451,5.921,0.,CRAIE),(5.921,6.212,0.,EAU),(6.212,10.342,0.,ROSE)):
            lot.face([q(a,r0,h),q(b,r0,h),q(b,r1,h),q(a,r1,h)],melange(ton,r.uniform(.907,1.117)),GRÈS)
            lot.face([q(a,r0,h-.176),q(b,r0,h-.176),q(b,r0,h),q(a,r0,h)],OCRE,GRÈS)
        if j!=18:
            lot.face([q(a,10.293,-.074),q(b,10.293,-.074),q(b,10.293,4.474),q(a,10.293,4.474)],GRES,ROC)
            t=p+v*10.043
            if j%3==0:
                pale(o,t+Y*1.854,u,Y,1.64,2.669,NOYER,GRÈS)
                cintre(o,t+Y*2.612-v*.168,u,-v,.858,.821,.267,.552,ROSE,n=12,claveaux=True)
                for s in (-1,1):
                    o.bloc(t+u*s*.916+Y*1.551,(.245,2.351,.421),ROSE,GRÈS,equerre(u))
                lot.bloc(t+Y*.656-v*.387,(1.981,.232,1.181),CRAIE,GRÈS,u)
                lot.lampe(t-v*.523+Y*1.508,u,1.301,"ffd396",1.969,9.)
            if j%6==1:
                table(lot,p+v*8.784,u,2.822,.921,.612)
                t=p+v*8.784+Y*.612
                cruche(lot,t-u*.785,.893,EAU)
                for k in range(3):
                    o.bloc(t+u*.536+Y*(.064+.131*k),(.926,.124,.547),
                           LIN if k!=1 else EAU,ÉTOFFE,equerre(u))
            if j%2==0:
                lot.poteau(p+v*7.714,5.538,.279,CRAIE)
        # Profil elliptique de la voûte, anneaux du départ à la clef.
        for i in range(9):
            def profil(t):
                angle=t*1.449/9
                return 10.317*cos(angle),4.426+3.339*sin(angle)
            r1,h1=profil(i)
            r2,h2=profil(i+1)
            pts=[q(a,r1,h1),q(b,r1,h1),q(b,r2,h2),q(a,r2,h2)]
            lot.face(pts,melange((OCRE,ROSE,GRES,"905241")[i%4],r.uniform(.829,1.11)),ROC)
            if j%3==0:
                o.poutre(q(a,r1,h1-.119),q(a,r2,h2-.119),.233,CRAIE,GRÈS)
            if i in (0,7):
                o.poutre(q(a,r1,h1-.133),q(b,r1,h1-.133),.126,OR,LAITON)
    lot.fut(p-Y*.662,p-Y*.238,5.139,5.117,"acd7d2",ÉMAIL,48)
    for j in range(18):
        t=r.uniform(0.,tau)
        anneau(d,p-Y*.228,X,Z,r.uniform(.371,4.492),.013,LIN,ÉMAIL,10,t,t+.629)
    lot.fut(p+Y*7.692,p+Y*7.963,1.455,1.387,NOYER,TRONC,16)
    for j in range(9):
        u,v=orientation(tau*j/9.)
        pts=[p+v*.93+Y*7.921,p+v*.762+Y*6.79+u*.118,p+v*.372+Y*5.313+u*.398,
             p+v*.584+Y*4.11-u*.072,p+v*.358+Y*r.uniform(2.917,3.722)-u*.449]
        o.courbe(pts,(.426,.434,.268,.181,.045),r.choice((NOYER,CHENE,BRUN)),TRONC,10,lisser=True)
        for k in (0,1,2):
            t=pts[-1]+Y*(-.154-.41*k)
            d.boule(t,(.043,.089,.057),BLEU,ÉMAIL,7,5)
    o.boule(p+Y*4.369,(.714,1.207,.781),"6ecabf",LAMPE,9,7)
    lot.g.eclairer(p+Y*3.017,"86e4e6",9.829,3.813,.094)


def construire_bain(g):
    lot=Lot(g,"vapeur","Bain")
    lot.salle(-87.317,-74.18,13.99,19.001,-9.,.411)
    lot.paroi(P(-87.117,-9.,16.512),Z,5.321,4.5,.393)
    lot.paroi(P(-80.716,-9.,18.93),X,12.948,4.5,.32)
    lot.paroi(P(-78.99,-9.,14.119),X,9.369,4.5,.311)
    lot.salle(-87.31,-74.1,14.012,19.101,-4.31,.298)
    lot.applique(P(-82.248,-6.743,18.631),-X,1.142)
    lot.applique(P(-76.497,-6.743,14.377),X,1.142)
    ornement(lot,P(-74.566,-9.,16.5),Z,2.512,3.424)
    for s in (-1,1):
        lot.paroi(P(-74.273,-9.,16.5+s*1.926),Z,1.238,4.341,.494)
    bain(lot,P(-64.,-9.,16.5))
    lot.ajouter()
