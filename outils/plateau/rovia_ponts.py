"""Les quais de la ville blanche. Des tabliers bombés qu'on traverse aussi sur l'eau."""
from fabrique_blender import *
from rovia_palais import caisse_fleurs, FLEURS, PIERRES, FONTE, MURS, PLINTHE, LIN, VOLETS

PAVES="d1c5af"
IVOIRE_PONT="e6ddc9"
BAS="858276"
OXYDE="397974"
CENTRE=point(1040.,3.,-2920.)
RETRAIT=36.
PLACE=20.


def paves(o,p,u,w,d,ton=PAVES,densite=1.):
    """Les joints conservent leur taille d'un quai à l'autre."""
    v=u.cross(Y)
    q=u*w*.5
    t=v*d*.5
    x,z=w*.321*densite,d*.319*densite
    o.face([p-q-t,p-q+t,p+q+t,p+q-t],ton,GRÈS,[(0.,0.),(.0,z),(x,z),(x,.0)],vent=18.)


def tablier(x,rayon,levee):
    return levee*max(.0,1.-(abs(x)/rayon)**1.744)


def arcade(nom,rayon,levee,largeur,ouverture,decor=None,contact=None,base=X*.0,u=X):
    """Même profil pour les blocs voussoirs et la surface d'appui côté marche."""
    v=u.cross(Y)
    n=48 if rayon>=12. else 36
    r=Random(1441+n+len(nom))
    cl=IVOIRE_PONT
    def q(x,y=.0,z=.0):
        return base+u*x+v*z+Y*y
    def plat(x,z,y=.0):
        return q(x,tablier(x,rayon,levee)+y,z)
    a=largeur*.5
    if contact is not None:
        c=contact
        for j in range(n):
            t,b=((2.*k/n-1.)*rayon for k in (j,j+1))
            c.face([plat(t,-a),plat(t,a),plat(b,a),plat(b,-a)],cl)
            # L'intrados ferme le passage depuis les deux rives sans saillie
            # verticale entre le tablier et le quai.
            def plafond(x):
                return -1.969+(1.969+levee-.639)*sqrt(max(.0,1.-(x/ouverture)**2))
            if abs((t+b)*.5)<ouverture:
                c.face([q(t,plafond(t),-a),q(b,plafond(b),-a),q(b,plafond(b),a),q(t,plafond(t),a)])
            for s in (-1,1):
                c.face([plat(t,(a-.16)*s),plat(t,(a-.16)*s,.98),plat(b,(a-.16)*s,.98),plat(b,(a-.16)*s)])
                if min(abs(t),abs(b))>ouverture or (abs(t)>ouverture or abs(b)>ouverture):
                    c.face([q(t,-3.,a*s),plat(t,a*s),plat(b,a*s),q(b,-3.,a*s)])
        return
    o=decor
    hauteur=1.969+levee-.639
    # Intrados clair, archivolte et extrados. Une section verticale par
    # voussoir assure un vrai retour de la pierre sous l'arche.
    cintre(o,base-Y*1.969,u,v,ouverture,hauteur,.379,largeur+.047,cl,GRÈS,39,claveaux=True,cle=.036)
    cintre(o,base-Y*1.969,u,v,ouverture+.41,hauteur+.41,.087,largeur+.137,LIN,GRÈS,48)
    cintre(o,base-Y*1.969,u,v,ouverture+.497,hauteur+.497,.048,largeur+.146,BAS,GRÈS,48)
    for j in range(n):
        t,b=((2.*k/n-1.)*rayon for k in (j,j+1))
        ton=r.choice(PIERRES)
        o.face([plat(t,-a),plat(t,a),plat(b,a),plat(b,-a)],ton,GRÈS)
        for s in (-1,1):
            o.poutre(plat(t,a*s,-.106),plat(b,a*s,-.106),.166,cl,GRÈS,.231)
            o.poutre(plat(t,a*s,-.237),plat(b,a*s,-.237),.084,PLINTHE,GRÈS,.138)
            z=(a-.103)*s
            for y,e,col in [(.107,.217,cl),(.977,.129,cl),(.868,.082,cl),(1.054,.061,LIN)]:
                o.poutre(plat(t,z,y),plat(b,z,y),e,col,GRÈS,.322 if y>.97 else .246)
            for x in [t+(b-t)*.255,t+(b-t)*.745]:
                if abs(t+(b-t)*.5)<.2: continue
                p=plat(x,z)
                for h1,h2,r1,r2 in [(.202,.28,.086,.093),(.28,.394,.071,.104),
                                      (.394,.692,.104,.052),(.692,.78,.052,.079),(.78,.89,.075,.09)]:
                    o.fut(p+Y*h1,p+Y*h2,r1,r2,ton,GRÈS,7,False)
            # La maçonnerie n'obstrue pas l'ouverture en ellipse.
            def naissance(x):
                return -1.97+(hauteur+.28)*sqrt(max(0.,1.-(x/(ouverture+.226))**2))
            o.face([q(t,naissance(t),s*(a-.04)),plat(t,s*(a-.04),-.116),
                    plat(b,s*(a-.04),-.116),q(b,naissance(b),s*(a-.04))],cl,BLOC)
        if j%2==0:
            o.poutre(plat(t,.5*largeur-.288,.012),plat(t,-.5*largeur+.288,.012),.024,BAS,GRÈS)
    for s in (-1,1):
        for x in [-rayon,-rayon*.505,0.,rayon*.505,rayon]:
            p=plat(x,(a-.106)*s)
            o.bloc(p+Y*.573,(.471,1.141,.387),cl,GRÈS,(u,Y,v))
            for y,w,h in [(.096,.552,.192),(1.037,.517,.104),(1.152,.578,.132)]:
                o.taille_douce(p+Y*y,(w,h,w*.899),LIN,GRÈS,(u,Y,v),coupe=.02)
            disque(o,p+Y*.59+v*s*.219,v,.122,.053,OXYDE,ÉMAIL,12)
            if abs(x)>=rayon-.05:
                o.boule(p+Y*1.352,(.146,.146,.146),cl,GRÈS,10,5)
            elif x==.0:
                o.taille_douce(p+v*.262*s+Y*.342,(.687,1.531,.258),LIN,GRÈS,(u,Y,v),coupe=.094)
                rosace(o,p+v*.411*s+Y*.374,u*s,Y,.296,OXYDE,ÉMAIL,8)
                anneau(o,p+v*.419*s+Y*.374,u,Y,.296,.024,OR,LAITON,20)
        for t in (-1.,1.):
            p=q(ouverture*t,-1.69,s*(a-.148))
            o.bloc(p-Y*.286,(.811,2.276,.843),BAS,BLOC,(u,Y,v))
            o.bloc(p+Y*.744,(.901,.314,.983),cl,GRÈS,(u,Y,v))
            o.bloc(p+Y*.991,(.81,.146,.834),LIN,GRÈS,(u,Y,v))


def profil_pont(delta):
    a=delta*.5
    return ((14.5,3.257,4.76,9.12) if a>13. else
            (12.,2.844,4.37,8.12) if a>11. else (9.8,2.17,3.63,5.119))


def point_pont(g,contact,cle,a,b,r,numero):
    centre=(a+b)*.5
    u=(b-a).normalized()
    v=u.cross(Y)
    angle=atan2(u.z,u.x)
    rayon,levee,largeur,ouverture=profil_pont((a-b).length)
    nom={14.5:"Rialte",12.:"Place",9.8:"Canaletto"}[rayon]
    g.pose("arches","Pont"+nom,centre,angle,1.)
    arcade(nom,rayon,levee,largeur,ouverture,contact=contact,base=centre,u=u)
    for s in (-1,1):
        if numero%3!=1:
            for t in (-1.,1.):
                x=t*rayon*.35
                h=tablier(x,rayon,levee)
                q=centre+u*x+v*(largeur*.5+.15)*s+Y*(h+.516)
                g.pose("treilles","Vasque%d"%r.randrange(5),q,angle+(.0 if s==1 else pi),1.219,127)
                if numero%3==0:
                    g.pose("treilles","Glycine%d"%r.randrange(5),q+Y*.087,angle+(.0 if s==1 else pi),.73,166)
        for t in (-1.,1.):
            p=centre+u*t*(rayon+.176)+v*s*(largeur*.5+.073)
            g.pose("arches","Lampadaire",p,angle,1.053,275)
            c=contact
            c.fut(p,p+Y*3.419,.154,.064,FONTE,PLEIN,7)
            if t*s==1.: g.eclairer(p+Y*3.326,"ffd593",6.4,1.38,.13)

def lampadaire(o):
    for a,b,r0,r1,col,mat in [(0.,.26,.209,.201,PLINTHE,GRÈS),(.26,.32,.187,.178,OR,LAITON),
                              (.32,.57,.181,.121,FONTE,FER),(.57,2.73,.11,.056,FONTE,FER),
                              (2.73,2.871,.074,.11,OR,LAITON),(2.87,2.956,.111,.169,FONTE,FER)]:
        o.fut(Y*a,Y*b,r0,r1,col,mat,10)
    lanterne(o,Y*3.514,X,1.644,"ffe285")
    disque(o,Y*2.941,Y,.266,.081,FONTE,FER,10)
    for k in range(4):
        u=radial(pi*.5*k)
        o.courbe([Y*2.392,Y*2.552+u*.121,Y*2.696+u*.193,Y*2.856+u*.176,Y*2.927],
                 [.028,.034,.03,.021,.027],FONTE,FER,6,lisser=True)


def duc(o,p,u,haut=1.24):
    """Bois immergé, colliers d'amarrage et renfort d'acier."""
    v=u.cross(Y)
    q=p+Y*haut
    o.fut(p-Y*3.27,q,.118,.123,"8c583d",BOIS,10)
    for h in (.071,.462):
        disque(o,q-Y*h,Y,.132,.066,FONTE,FER,10)
        for t in (0.,pi*.5,pi,pi*1.5):
            n=u*cos(t)+v*sin(t)
            disque(o,q-Y*h+n*.129,n,.019,.022,OR,LAITON,6)
    for j in range(4):
        anneau(o,q-Y*(.206+j*.041),u,v,.127,.021,CORDAGE,BOIS,13)
    disque(o,q+Y*.006,Y,.106,.017,"cdaa79",BOIS,10)


def cale(o,c,p,u,large=False):
    """Quai bas et rampe parallèle au mur, vue depuis l'eau du côté +Z."""
    v=u.cross(Y)
    w=2.92 if large else 2.013
    l=6.288 if large else 3.416
    avant=p+v*w*.5
    def q(t):
        return avant+u*t-Y*(1.858*max(.0,min(1.,(t+3.095)/6.19)))
    def planches(a,b,n,bois):
        for j in range(n):
            t=a.lerp(b,(j+.5)/n)
            distance=(a-b).length
            sens=(b-a).normalized()
            axes=sens,v.cross(sens),v
            o.bloc(t-Y*.063,(distance/n-.009,.126,w),bois[j%len(bois)],BOIS,axes)
        ruban(c,a,b,v,w,"777777",PLEIN)
        ruban(o,a-Y*.113,b-Y*.113,v,w,"78583e",BOIS)
        for s in (-1,1):
            t=v*(w*.5-.127)*s-Y*.15
            o.poutre(a+t,b+t,.241,FONCE,BOIS)
            ruban(c,a+v*w*.5*s-Y*.11,b+v*w*.5*s-Y*.11,Y,.226,"777777",PLEIN)
    bois=["ad7752","ad805b","966247","a87149","ba8354"]
    planches(q(-5.314),q(-3.095),9,bois)
    planches(q(-3.095),q(3.095),27,bois)
    planches(q(3.095),q(3.095+l),int(4*l),bois)
    for i,x in enumerate([-5.27,-3.04,.0,3.126,3.032+l]):
        a=q(x)+v*(w*.5+.011)
        duc(o,a,u,1.016 if i<3 else .761)
        c.fut(a-Y*2.19,a+Y*.75,.132,.127,"eeeeee",PLEIN,7)
        if i in (0,1,2): cable(o,a+Y*.814,q([-3.04,.0,3.126][i])+v*(w*.5+.011)+Y*(.814 if i<2 else .564),.277,.037,CORDAGE,11)
    for s in (-1,1):
        a,b=q(3.216)+u*.019,q(2.932+l)
        for j in range(2):
            t=a.lerp(b,.13+.752*j)+v*(w*.426)*s
            disque(o,t+Y*.087,Y,.066,.213,FONTE,FER,7)
            disque(o,t+Y*.216,Y,.101,.063,OR,LAITON,8)


def ponts(sortie):
    g=Fabrique("Ponts004","rovia",sortie)
    plan=json.loads((sortie/"jeu/monde/rovia.json").read_text(encoding="utf-8"))
    for nom,param in [("Rialte",29.),("Place",24.),("Canaletto",19.6)]:
        o=g.lot("arches","Pont"+nom,"Cintres",True)
        arcade(nom,*profil_pont(param),decor=o)
        g.ajouter("arches",o)
    o=g.lot("arches","Lampadaire","Cintres",True)
    lampadaire(o)
    g.ajouter("arches",o)
    o=g.lot("arches","Amarrage","Cintres",True)
    duc(o,X*.0,X,1.618)
    g.ajouter("arches",o)
    cle="ponts_rovia"
    c=g.contact(cle,"Passerelles")
    for j,(a,b) in enumerate(plan["passerelles"]):
        point_pont(g,c,cle,point(a[0],3.,a[1]),point(b[0],3.,b[1]),g.r,j)
    # Quatre passerelles piétonnes sur les coins de la place, dégagées de
    # la croix d'eau et de l'accès aux embarcadères des grands bateaux.
    for s in (-1,1):
        for f in (-1,1):
            q=CENTRE+X*15.351*f+Z*s*28.
            point_pont(g,c,cle,q-Z*12.,q+Z*12.,g.r,24+s+f)
    g.ajouter(cle,c)
    g.finir(CENTRE,283.)
