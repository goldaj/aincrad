"""Entaille méridionale. Basalte taillé, chemin des charges et sémaphore."""
from rovia_sylvain import *
from rovia_negoces import fardage
from rovia_pilotis import pieu
from rovia_parvis import annelets, CENTRE, PORTE, roue, ECUME, GRAPHITE, AZUR, OMBRE, BRONZE
from rovia_lieux import repere_entaille

PIN="8a5942"
SOMBRE="53382e"
GRIS="7b878d"
AZURITE="43a8ab"

HAVANE=("93523a","a46543","975d46","975939")


def entailler(g,o,c,p,u,v,t,r):
    """Des lames dans la pente, les plus basses font un socle au port."""
    def front(x,z,y):return p+u*x+v*z+Y*y
    for s in (-1,1):
        a=angle(-s*u)
        for i in range(-5,24):
            z=-4.+4.596*i+r.uniform(-1.399,1.321)
            x=(26.72-z*.193 if z<19. else max(4.379 if s<0 else 8.847,19.386-(z-21.51)*.276))
            if s<0 and z>56.:x+=(z-55.92)*.316
            x+=r.uniform(-1.331,1.291)
            vent=s*u
            b=front(x*s,z,0.)
            # Au-delà de la dernière volée la base de la tour reprend la roche.
            if (b-CENTRE).length<114.:continue
            base=t.hauteur(b.x,b.z)
            if z>=80. and s<0:continue
            vers=-vent
            for j in range(3):
                loc=b+vent*(j*6.43+3.332)+v*r.uniform(-2.154,1.954)
                y=t.hauteur(loc.x,loc.z)
                hauteur=(17.728+j*6.661+r.uniform(-4.393,5.214) if z<28.
                         else min(39.,y+r.uniform(1.233,7.991)))
                if z>72. and s==1:hauteur-=.284*(z-72.)
                w=r.uniform(5.419,9.464)
                d=r.uniform(6.519,9.116)
                if z<.0 and i%3==0:hauteur*=.685
                if hauteur<max(2.,y-2.):continue
                h0=min(hauteur*.21,base-3.,y-6.)
                haut=loc+Y*hauteur
                f=r.randrange(6,9)
                g.pose("pierres","Falaise%d"%f,loc+Y*h0,a-pi*.5+r.uniform(-.305,.294),(w,hauteur-h0,d))
                q=haut+vers*1.417-Y*.611
                touffe(g,q,r,1.531,a,True)
                if r.random()<.663:
                    g.pose("frondes","Canop%d"%r.randrange(7),q+Y*.437-vent*r.uniform(-.895,.949),
                           a+r.uniform(-.495,.354),(2.744,1.288,2.273),372)
                if (i+j)%3 and j<2:
                    for m in (-1,1):
                        b0=q+v*r.uniform(.416,1.961)*m+vers*d*.217
                        ramee(g,b0,angle(vers),r,r.choice([3,5,6,6,7]),r.uniform(.814,1.521),r.uniform(.717,2.993),267)
                # Bancs transversaux et contreforts taillés en éventail.
                if j==0:
                    for n in range(2 if z<38. else 1):
                        h=min(hauteur-1.,max(2.42,(hauteur-h0)*(.381+n*.324)+h0))
                        q0=loc+Y*h+vers*d*.437-v*r.uniform(-1.473,1.426)
                        g.pose("pierres","Falaise%d"%r.randrange(6,9),q0-Y*1.134,a-pi*.5,
                               (w*1.133,r.uniform(.849,2.338),d*.356))
                        touffe(g,q0+Y*.166,r,1.068,a,False)
                        if i%2==0:
                            ramee(g,q0+vers*1.014,a,r,r.choice([1,4,6,7]),1.047,1.246,217)
                if j==1 and i%2==0 and hauteur>14.:
                    # Tronc droit enraciné sous la calotte érodée.
                    arbre(g,c,haut-Y*1.164,a,1.669,f%2+2,1.238,False,436)
    # Piquets du duc-d'albe à l'extérieur de l'axe de navigation.
    for s in (-1,1):
        for k in range(4):
            q=front(s*(18.761+r.uniform(-1.91,1.53)),-2.671-k*6.354,1.)
            if (q-CENTRE).length<113.:continue
            for j in range(3):
                a=q+radial(j*tau/3.+.24)*.184
                pieu(o,a,r.uniform(1.219,1.621),.151,PIN,4.791)
            c.fut(q-Y*3.976,q+Y*1.461,.365,.346,BRUN,PLEIN,9)
            for h in (.534,.626,1.017,1.134):
                anneau(o,q+Y*h,u,v,.361,.056,CORDAGE,BOIS,12)
            if k%2==0:lanterne(o,q+Y*1.861,u,.956)


def passage(g,o,c,p,u,v,r):
    # La seconde échelle est celle du pied. Une tablette de cuivre renforce
    # la bordure de granit. L’axe principal est dégagé sur plus de trois mètres.
    axes=equerre(u)
    for s in (-1,1):
        for k in range(5):
            q=p+u*s*(4.459+2.436*k)+v*(23.991 if k%2 else 22.618)
            fardage(g,c,q,angle(u)+r.uniform(-.32,.19),r.randrange(6),r.uniform(.787,1.144))
        for i in range(6):
            q=p+u*s*15.614+v*(4.716+i*3.541)
            for lot in o,c:
                lot.bloc(q+Y*.472,(.661,.993,.72),GRIS,BLOC,axes)
                if i<5:
                    lot.bloc(q+v*1.771+Y*.321,(.553,.652,3.54),OMBRE,BLOC,axes)
            o.bloc(q+Y*.993,(.832,.176,.898),ECUME,GRÈS,axes)
            if i<5:o.bloc(q+v*1.771+Y*.679,(.604,.116,3.541),PIERRE,GRÈS,axes)
            if not i%2:lanterne(o,q+Y*1.49,v,.972)
            elif s==-1:poterie(g,c,q+Y*1.091,angle(v),r,.91,4)
        for j in range(3):
            q=p+u*s*(3.429+j*.144)+v*(8.223+j*4.711+(1.848 if j==2 else .0))
            if j==1:poterie(g,c,q,angle(v),r,1.333,1)
            else:
                o.bloc(q+Y*.352,(1.122,.731,1.787),r.choice(HAVANE),BOIS,axes)
                c.bloc(q+Y*.352,(1.1,.717,1.774),PIN,PLEIN,axes)
                for k in range(3):
                    a=q+v*(k-1)*.612
                    o.bloc(a+Y*.771,(1.241,.147,.557),PIN,BOIS,axes)
                    couleur(g,a+Y*.742,angle(v),r,.747,3+k)
        # Les pavois se lisent à la fois depuis la barque et le quai.
        a=p+u*s*4.664+v*3.192
        for lot in o,c:
            lot.fut(a,a+Y*5.492,.168,.126,PIN,TRONC,10)
        for y in (.16,.64,3.59,4.71,5.459):
            disque(o,a+Y*y,Y,.197,.144,OR,LAITON,9)
        o.poutre(a+Y*4.658-v*1.881,a+Y*4.658,.129,PIN,BOIS)
        cable(o,a+Y*5.386,a+Y*4.658-v*1.811,.038,.031)
        drapeau(o,a+Y*4.642-v*1.03,v,-s*u,1.541,2.683,VERT if s<0 else ROUGE)
        pennon(o,a+Y*5.389,v,-s*u,1.496)
    for j in range(3):
        q=p-u*10.518+v*(5.782+1.473*j)
        fardage(g,c,q,angle(u)-.271,j+2,1.111)


def moufle(o,p,u,v,a,h,teinte,amont):
    """Le réa tourne entre les joues. Les gorges portent les deux brins."""
    disque(o,p,v,a*.882,.313,SOMBRE,BOIS,24)
    for k in (-1,1):
        disque(o,p+v*k*.171,v,a,.063,teinte,LAITON,24)
        disque(o,p+v*k*.216,v,a*.839,.037,GRAPHITE,FER,24)
        roue(o,p+v*k*.262,u*k,Y,a*.797,BRONZE,AZURITE,7)
        b=p+v*k*.373
        o.bloc(b+Y*h*.5,(a*.647,abs(h)+.388,.159),teinte,CUIVRE,equerre(u))
        disque(o,b,v,.141,.184,OR,LAITON,10)
    disque(o,p+Y*h,v,.128,.868,PIN,BOIS,10)
    # Retour du cordage par le haut ou par le bas de la poulie.
    points=[p+(u*cos(j*pi/18)+Y*sin(j*pi/18)*amont)*a*.914 for j in range(19)]
    o.courbe(points,[.046]*len(points),CORDAGE,BOIS,6)


def palan(g,o,c,p,u,v,r):
    axes=equerre(u)
    for s in (-1,1):
        q=p+u*s*2.813
        for lot in o,c:
            lot.bloc(q+Y*.432,(1.278,.864,1.376),GRIS,BLOC,axes)
            lot.bloc(q+Y*4.538,(.473,8.981,.521),SOMBRE,BOIS,axes)
        for t in (-1,1):
            o.poutre(q+v*t*.947+Y*.522,q+Y*3.431,.236,PIN,BOIS)
            o.poutre(q+Y*5.984,q+v*t*1.52+Y*7.493,.281,PIN,BOIS)
            o.bloc(q+v*t*.308+Y*3.631,(.178,6.178,.074),PIN,BOIS,axes)
        o.poutre(q+Y*6.459,q-u*s*1.476+Y*7.862,.291,PIN,BOIS)
        for h in (.611,1.326,3.396,5.63,6.561,7.611,8.039,8.518):
            o.bloc(q+Y*h,(.611,.186,.734),GRAPHITE,FER,axes)
            for k in (-1,1):disque(o,q+Y*h+v*k*.376,v,.064,.043,OR,FER,8)
        o.boule(q+Y*9.147,(.381,.538,.381),AZUR,ÉMAIL,11,7)
        lanterne(o,q-v*.472+Y*4.092,-u,1.581)
        o.poutre(q-v*1.991+Y*7.891,q+v*1.991+Y*7.891,.431,PIN,BOIS)
    for s in (-1,1):
        o.poutre(p-u*3.559+v*s*.452+Y*8.114,p+u*3.559+v*s*.452+Y*8.114,.443,SOMBRE,BOIS)
        disque(o,p+Y*8.311+u*3.558*s,u,.349,.197,BRONZE,LAITON)
        sangle=p+u*s*2.674
        cable(o,sangle+Y*8.54,p+u*2.917+v*8.317+Y*7.773,.511,.047,CORDAGE,11,1)
    # Le bloc suspendu vient d'être décalé des coins de levage.
    haut=p+Y*6.988
    bas=p+Y*3.971-u*.548
    moufle(o,haut,u,v,.624,1.235,BRONZE,1.)
    moufle(o,bas,u,v,.441,-.786,AZUR,-1.)
    attache=p+Y*8.042-u*.952
    tambour=p+u*1.471+Y*1.391
    for a,b in [(attache,bas-u*.403),(bas+u*.403,haut-u*.571),
                (haut+u*.571,tambour-u*.399)]:
        cable(o,a,b,.012,.046,CORDAGE,15,1)
    disque(o,tambour,v,.346,1.814,SOMBRE,BOIS,16)
    for s in (-1,1):
        a=tambour+v*s*.647
        for lot in o,c:lot.bloc(a-Y*.613,(.457,1.639,.213),PIN,BOIS,axes)
        roue(o,tambour+v*s*.891,u*s,Y,.813,BRONZE,AZURITE,10)
    for j in range(-5,6):
        disque(o,tambour+v*(j*.09),v,.409,.083,CORDAGE,BOIS,18)
    charge=p-u*.548+Y*1.392
    for lot in (o,c):lot.bloc(charge,(1.826,1.15,1.531),GRIS,BLOC,axes)
    for s in (-1,1):
        a=charge+u*.599*s-Y*.641
        o.bloc(a,(.229,.177,1.883),GRAPHITE,FER,axes)
        for k in (-1,1):
            b=a+v*.85*k
            o.poutre(b,b+Y*1.147,.134,GRAPHITE,FER)
            cable(o,b+Y*1.143,bas-Y*.784,.057,.058,BRONZE)
        o.bloc(charge+u*s*.611-Y*1.217,(.277,.418,1.876),SOMBRE,BOIS,axes)
    c.bloc(charge-Y*.877,(1.722,.888,1.417),PIN,PLEIN,axes)
    # Bâtis d'où partent les rails à billots porteurs, fûts et paliers.
    a=p+Y*7.931+v*8.232+u*2.947
    b=p+Y*20.524+v*17.967+u*19.331
    for j in range(3):
        q=a.lerp(b,j*.5)
        for k in (-1,1):
            sommet=q+u*.752*k
            pied=sommet-Y*(sommet.y+.862)
            for lot in o,c:lot.fut(pied,sommet,.364,.266,PIN,BOIS,9)
            o.poutre(q+u*k*1.82,q-u*k*.832-Y*2.354,.176,PIN,BOIS)
        o.poutre(q-u*1.821,q+u*1.822,.453,CHATAIGNE,BOIS)
        for k in (-1,1):disque(o,q+u*1.564*k,Y,.163,.417,OR,LAITON)
    dir=(b-a).normalized()
    m=Y.cross(dir).normalized()
    for s in (-1,1):
        z=m*.749*s+Y*.269
        o.poutre(a+z,b+z,.229,SOMBRE,BOIS)
        o.poutre(a+z+Y*.151,b+z+Y*.151,.099,GRAPHITE,FER)
    for j in range(31):
        q=a.lerp(b,j/30.)
        o.poutre(q-m*.932,q+m*.932,.149,r.choice(HAVANE),BOIS)
    for j in range(5):
        q=b+u*(2.07-j*.885)
        drapeau(o,q+Y*4.014,v,u,2.284,1.771,ROUGE if j%2==0 else PIERRE)
        o.poutre(q-Y*1.12,q+Y*4.072,.166,SOMBRE,BOIS)
        o.poutre(q-v*1.347+Y*4.072,q+v*1.347+Y*4.072,.146,PIN,BOIS)


def gorge(g,o,c,p,u,v,r):
    # Les embouchures de drainage sortent du flanc rocheux face à face.
    for s in (-1,1):
        f=-u*s
        w=Y.cross(f)
        for j in range(3):
            y=(13.45,7.89,4.876)[j]+(1.11 if s==1 else 0.)
            a=p+u*s*(25.971-j*1.764)+v*(j*6.591+1.408)+Y*y
            axes=equerre(w)
            h=y+4.937
            for lot in (c,o):lot.bloc(a-Y*(h*.5-2.201),(5.118,h,6.541),GRIS,BLOC,axes)
            for k in (-1,1):
                q=a+w*k*2.114+f*3.214
                o.bloc(q-Y*(h*.5-2.314),(.761,h,1.076),OMBRE,GRÈS,axes)
                for n in range(3):
                    o.bloc(q-Y*(n*.716),(.881,.176,1.206),ECUME,GRÈS,axes)
            o.bloc(a+Y*2.292,(5.627,.571,7.714),ECUME,GRÈS,axes)
            o.bloc(a+Y*2.716,(5.312,.332,7.346),OMBRE,BLOC,axes)
            bouche=a+f*3.281
            disque(o,bouche,f,1.581,.218,BRONZE,LAITON,16)
            disque(o,bouche+f*.189,f,1.402,.244,AZUR,CUIVRE,16)
            disque(o,bouche+f*.291,f,1.214,.274,GRAPHITE,FER,16)
            for k in range(-2,3):
                q=bouche+f*.439+w*k*.411
                o.poutre(q+Y*1.136,q-Y*.791,.069,FER_NOIR,FER)
            for k in (-1,1):
                ramee(g,bouche+w*1.697*k+f*.397+Y*2.502,angle(f),r,5,1.16,1.542,260)
            largeur=1.893 if j==0 else 1.214
            if j!=1:rideau(g,bouche+f*.624-Y*(y-1.),angle(f),y-1.383,largeur,2.12 if j==0 else .613,r)
            for k in range(2):
                q=a+w*(k-.5)*2.354+Y*2.747
                couleur(g,q,angle(f),r,2.219,3)
                touffe(g,q+f*2.616,r,1.254,angle(f),True)


def veille(g,o,c,p,u,v,r):
    """Sémaphore au-dessus des dernières volées, roses du chenal et herbes."""
    for k in (-1,1):
        a=p+u*k*5.442
        h=10.14 if k>0 else 6.36
        for lot in o,c:
            lot.fut(a-Y*4.917,a+Y*h,1.311,.821,GRIS,BLOC,12)
        for y in (1.317,h-1.773,h-.824,h):
            disque(o,a+Y*y,Y,1.364,.422,ECUME,GRÈS,16)
            disque(o,a+Y*(y+.302),Y,1.286,.154,AZUR,CUIVRE,16)
        haut=a+Y*(h+.637)
        o.fut(haut-Y*.116,haut+Y*2.114,.916,.793,AZURITE,LAMPE,13)
        for n in range(8):
            b=haut+radial(n*pi*.25)*.871
            o.fut(b,b+Y*2.16,.093,.083,BRONZE,LAITON,7)
        dome(o,haut+Y*2.131,1.944,3.713,r,12)
        annelets(o,a-v*1.022+Y*(h-3.712),-v,-u,1.357)
        for j in range(4):
            q=a+v*(j*1.285-1.379)+u*k*r.uniform(1.195,2.369)
            g.pose("pierres","Falaise7",q-Y*2.874,angle(v)+j*.581,(3.796,4.619+j*.477,4.312))
            touffe(g,q+Y*(1.129+j*.477),r,1.236,angle(-u*k),True)
        for z in (-1.,1.):
            ramee(g,a+v*z*1.214+Y*h,angle(v*z),r,3,1.312,2.217,204)
        g.eclairer(haut+Y*1.181,"5ed7f1",7.944,2.642)
    a=p+u*5.442+Y*8.116
    b=p-u*5.442+Y*5.913
    cable(o,a,b,.787,.061,CORDAGE,28,2)
    for j in range(1,10):
        d=j/10.
        q=a.lerp(b,d)-Y*(4.*.787*(1.-d)*d)
        if j==5:
            lanterne(o,q-Y*.74,u,1.637)
        else:
            e=.619+r.uniform(.0,.424)
            col=(ROUGE,VERT,AZUR,ARGILE)[j%4]
            o.face([q-u*.364,q+u*.36,q-Y*e+v*.188],col,ÉTOFFE,vent=.221)
            o.face([q-u*.357-Y*.016,q-Y*e+v*.176,q+u*.361-Y*.014],col,ÉTOFFE,vent=.212)


def seuil_vert(g,o,c,t,r):
    """Le dernier balcon s'inscrit dans le pli du terrain, au pied de la tour."""
    route=t.plan["voies"][12]
    dx,dz=route[-1]
    x,z=route[-2]
    p=point(dx,8.054,dz)
    v=point(x-dx,0.,z-dz).normalized()
    u=Y.cross(v)
    # La route part à droite en redescendant. Conserver un large cône de vue
    # sur le retour au sémaphore et faire affleurer la roche sur les pentes.
    for s in (-1,1):
        for j in range(3):
            for i in range(-1,15 if s<0 else 8):
                m=i*3.938+r.uniform(-.938,.938)
                d=(9.142+.293*m if s<0 else 11.761+.516*m)+j*6.616+r.uniform(-1.378,1.441)
                a=p+u*(s*d)+v*m
                if (a-CENTRE).length<110.721:continue
                h=t.hauteur(a.x,a.z)
                hauteur=(1.376+2.797*j+r.uniform(-1.,2.)+
                         sin(i*1.691+j*.758)*1.417)*(.611 if i<=1 else 1.)
                if i<2:hauteur+=1.161
                q=point(a.x,h+max(.523,hauteur),a.z)
                vers=-s*u
                aa=angle(vers)
                w=r.uniform(4.391,6.927)
                d=r.uniform(4.721,7.236)
                g.pose("pierres","Falaise%d"%r.randrange(6,9),q-Y*(hauteur+6.028),
                       aa+pi*.5+r.uniform(-.259,.336),(w,hauteur+6.028,d))
                f=q+vers*.803-Y*.657
                touffe(g,f,r,1.493,aa,True)
                if i%2==0:
                    arbre(g,c,q-Y*.944,r.random()*tau,r.uniform(1.115,2.218),2+j%2,1.245,False,336)
                else:
                    g.pose("frondes","Canop%d"%r.randrange(7),f+Y*.213,aa,(3.552,1.835,2.892),288)
                if j==0:
                    for m0 in (-1,1):
                        z0=f+v*(m0*r.uniform(.269,1.128))+vers*d*.246
                        ramee(g,z0,aa,r,(i+2*m0)%8,1.109,r.uniform(1.331,2.717),246)
                    if i%3!=1:
                        h0=t.hauteur(a.x+vers.x*3.017,a.z+vers.z*3.017)
                        q0=point(a.x,h0-1.812,a.z)+vers*3.017
                        g.pose("pierres","Falaise8",q0,aa+.619,(3.774,3.257,4.528))
                        touffe(g,q0+Y*1.144,r,1.057,aa,True)
        # Vasques continues juste au-delà du garde-corps. La porte et la
        # voie de retour restent accessibles, même en longeant la rampe.
        for j in range(3):
            a=p+v*(2.963+5.372*j)+u*s*4.573
            axes=equerre(u)
            for lot in o,c:
                lot.bloc(a-Y*.589,(2.842,2.648,5.245),OMBRE,BLOC,axes)
                lot.bloc(a+Y*.725,(2.99,.186,5.296),ECUME,GRÈS,axes)
            o.bloc(a+Y*.582,(2.913,.169,5.271),AZUR,CUIVRE,axes)
            for k in range(5):
                b=a+v*(k-2)*1.047+Y*.828
                couleur(g,b-u*s*.941,angle(-s*u),r,.91+[.241,.04,.143][j],(k+j*2)%6)
                touffe(g,b+u*s*.737,r,1.111,angle(-s*u))
            if j==1:
                arbre(g,c,a+Y*.791,angle(v*s),1.481,2,1.081)
            else:
                q=a+Y*.817
                o.fut(q,q+Y*1.889,.419,.257,GRIS,GRÈS,11)
                for y in (.238,1.41,1.802):disque(o,q+Y*y,Y,.416,.141,BRONZE,LAITON,11)
                lanterne(o,q+Y*2.293,v,1.692)
                g.eclairer(q+Y*2.32,"f8bf79",5.263,1.883)
            for m in (-1.,1.):
                ramee(g,a+v*m*1.427-u*s*1.322+Y*.819,angle(-u*s),r,4,.743,.494,177)


def entaille(sortie):
    g=Fabrique("Entaille004","rovia",sortie)
    t=Relief(sortie)
    q=repere_entaille(t.plan)
    p=point(*q(0.,0.,0.))
    u=(point(*q(51.,0.,0.))-p).normalized()
    v=u.cross(Y)
    cle="approches_de_granit"
    o=g.lot(cle,"FlancsDeLEntaille")
    c=g.contact(cle,"EntailleDeGranit")
    r=g.r
    entailler(g,o,c,p,u,v,t,r)
    gorge(g,o,c,p,u,v,r)
    quai=p+Y*1.939
    passage(g,o,c,quai,u,v,r)
    palan(g,o,c,quai+u*9.728+v*15.215,u,v,r)
    pts=t.plan["voies"][12]
    x,z=pts[7]
    h,k=pts[8]
    avant=point(h-x,0.,k-z).normalized()
    veille(g,o,c,point(x,6.943,z),Y.cross(avant),avant,r)
    seuil_vert(g,o,c,t,r)
    g.ajouter(cle,o,c)
    g.finir(tuple(p+v*33.+Y*11.),108.)
