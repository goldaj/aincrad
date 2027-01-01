"""Port de l'étang. Le fil de la place aux verriers se retrouve sur les lunettes du lac."""
from math import atan2,hypot
from random import Random
from types import SimpleNamespace
from anse_003 import barque
from fabrique_blender import equerre
from gradins_blender import balustrade,gradins,parcours
from voilure_blender import toile_tendue
from stachion_marais_flore import saule,iris,lotus,roseliere
from lexio_tripla_pierre import *
from lexio_tripla_plan import rive,pierres,PONT,LARGEUR,RIVE_2,ÉTANG
from lexio_tripla_boutique import lunette
from lexio_bourgs import modèle

PILOTS="tripla_pontons"
BERGES="tripla_rives"
EAU=.55


def plancher(o,d,c,q,u,longueur,largeur,k):
    v=u.cross(Y)
    c.bloc(q-Y*.173,(largeur,.346,longueur),NOIX,PLEIN,equerre(u))
    o.bloc(q-Y*.219,(largeur-.021,.251,longueur-.027),NOIX,BOIS,equerre(u))
    n=round(longueur/.363)
    r=Random(830+k)
    for i in range(n):
        p=q+v*longueur*((i+.5)/n-.5)
        ton=r.choice(("b6744a","b97449","ba7e53","ca8d5b","c48b61"))
        l=largeur-.212
        o.bloc(p-Y*.048,(l,.096,longueur/n-.009),ton,BOIS,equerre(u))
        for s in (-1,1):
            t=p+u*s*(l*.5-.164)
            if i%2:disque(d,t,Y,.022,.018,BRONZE,LAITON,6)
            if (i+s*k)%5==0:
                x=t-u*s*.417
                d.poutre(x,x-u*s*.806+v*.028,.011,ARGILE,BOIS)
    for s in (-1,1):
        p=q+u*s*(largeur*.5-.054)
        o.bloc(p-Y*.177,(.101,.353,longueur-.012),NOIX,BOIS,equerre(u))
        o.bloc(p-Y*.081,(.117,.038,longueur-.009),OR,LAITON,equerre(u))


def fût(o,p,r=.216):
    o.fut(p-Y*1.654,p-Y*.208,r,r*.929,NOIX,BOIS,9)
    for h in (.482,.678):disque(o,p-Y*h,Y,r*1.091,.082,BRONZE,FER,9)


def travées(g):
    for k in range(3):
        nom="MadriersDuLac"+str(k)
        o=g.lot(PILOTS,nom,modele=True)
        d=g.lot(PILOTS,"Proche"+nom,modele=True)
        c=g.contact(PILOTS,nom)
        q=X*0.
        plancher(o,d,c,q,X,8.,LARGEUR,k)
        for t in (-1,1):
            m=q+Z*2.*t
            for s in (-1,1):
                p=m+X*1.762*s
                fût(o,p)
                o.poutre(p-Y*.983,m-Y*.346,.157,FERME,BOIS)
            o.bloc(m-Y*.394,(4.156,.264,.217),LAQUE,BOIS)
        for obj in (o,d,c):obj.centre=X*(k-1)*6.
        g.ajouter(PILOTS,o,d,c)


def main(o,c,p,r,ton=MIEL):
    return balustrade(o,c,list(parcours([p,r])),0.,pierre=NOIX,metal=BRONZE,main=ton,
                      colonnes=False,bornes=True,rythme=3.827)


def berge(g,q,u,v,sol):
    cle="tripla_anse"
    o=g.lot(cle,"DallesDeLaRive")
    d=g.lot(cle,"ProcheLesRangsDeCuivre")
    c=g.contact(cle,"DallesDeLaRive")
    chemin=gradins(o,c,[q(0.,s,h) for s,h in pierres(sol)],LARGEUR,teinte=GRÈGE,
                   socle=OMBRE,nez=IVOIRE,bas=-.238,pente=.122,bord=.129)
    for s in (-1,1):
        bornes=balustrade(o,c,chemin[1:],s*2.044,pierre=PAILLE,metal=JADE,main=OR,
                          colonnes=False,bornes=True)
        for i,(p,w) in enumerate(bornes):
            if (i+s)%7==0:
                lanterne(o,p+Y*1.406,u,.918,LAIT,JADE)
                disque(d,p+Y*1.197,Y,.233,.057,JADE,ÉMAIL,9)
            if (i+s)%3==0:
                a=p+Y*.675+u*s*.146
                disque(d,a,u,.128,.071,OR,LAITON,10)
                disque(d,a+u*s*.043,u,.081,.041,LAGON,ÉMAIL,9)
        for i in range(8):
            t=10.4+i*12.196+s*2.917
            m=q(s*(6.33+.684*sin(t)),t,None)
            modèle(g,"Erable",(i+s+2)%3,m-Y*.104,t,.788+.179*sin(t))
            for j in range(4):
                p=q(s*(3.73+.541*sin(t+j)),t+j*1.06,None)
                modèle(g,"Fleurs",(i+j)%3,p-Y*.062,t+j,.814,52,124)
        modèle(g,"Fanal",1,q(s*3.556,7.982,None)-Y*.04,atan2(u.z,u.x))
    g.ajouter(cle,o,d,c)


def canots(o,d,c,q,s,h,ton):
    """Deux amarres, posées aux extrémités des virures, conduisent au ponton."""
    v=(q(0.,1.)-q(0.,0.)).normalized()
    p=q(s,h,EAU+.124)
    barque(SimpleNamespace(contact=c),o,p,v,ton)
    for i in (-1,1):
        t=q(s+(1.847 if s<0. else -1.847),h+i*2.62)
        disque(o,t+Y*.183,Y,.091,.397,BRONZE,FER,8)
        disque(o,t+Y*.347,Y,.137,.076,OR,LAITON,8)
        cable(d,t+Y*.229,p+v*i*2.84+Y*(.786+.132*i),.283,.022,IVOIRE,brins=1)


def pontons(g,q,u,v):
    cle="tripla_avancee"
    o=g.lot(cle,"JeteeDesOptiques")
    d=g.lot(cle,"ProcheAmarres")
    c=g.contact(cle,"JeteeDesOptiques")
    a=atan2(u.z,u.x)
    for x,indices in ((0.,range(24)),(RIVE_2,range(7,14))):
        for i in indices:
            p=q(x,-196.+8*i)
            nom="MadriersDuLac"+str((i+int(x))%3)
            g.pose(PILOTS,nom,p,a)
            g.pose(PILOTS,"Proche"+nom,p,a,1.,56)
            if i%4==0:
                s=-1 if not x else 1
                modèle(g,"Fanal",i%3,p+u*s*1.721,a+pi*(i%3),.836)
        for s in (-1,1):
            partie=((-200.,-8.213),) if s<0 else ((-200.,-142.286),(-137.714,-94.286),(-89.714,-8.213))
            if x:partie=((-143.928,-88.072),) if s>0 else ((-137.714,-94.286),)
            for début,fin in partie:main(o,c,q(x+s*2.067,début),q(x+s*2.067,fin))
    for h,s in ((-140.,-1),(-92.,1)):
        p=q(RIVE_2*.5,h)
        plancher(o,d,c,p,-v,RIVE_2-LARGEUR,LARGEUR,8+s)
        for t in (-1,1):
            main(o,c,q(2.315,h+t*2.02),q(RIVE_2-2.329,h+t*2.02))
            fût(o,p+v*t*1.741)
        main(o,c,q(RIVE_2-1.833,h+s*3.879),q(RIVE_2+1.663,h+s*3.879))
    for k,h in enumerate((-163.,-64.)):canots(o,d,c,q,-3.736,h,(AZUR,SANG)[k])
    # Deux chambres au-dessus du bras d'eau, les oculaires tournés vers le large.
    for i,h in enumerate((-125.,-109.)):
        m=q(RIVE_2,h)
        for s in (-1,1):
            for t in (-1,1):colonne(o,d,c,m+u*s*1.626+v*t*2.062,3.546,.749)
        for s in (-1,1):
            p=m+Y*3.548+v*s*2.062
            o.poutre(p-u*2.212,p+u*2.212,.189,MIEL,BOIS)
            p=m+Y*3.548+u*s*1.618
            o.poutre(p-v*2.697,p+v*2.697,.195,LAQUE,BOIS)
            w=m+Y*4.716
            toile_tendue(o,w-v*2.653,w+v*2.653,p+v*2.653+u*s*.528,p-v*2.653+u*s*.528,
                         (JADE,LAQUE)[i],IVOIRE,-Y*.328,les=4,motif=2,ralingue=0.)
            for t in (-1,1):
                o.poutre(w+v*2.653*t,p+v*2.653*t+u*s*.528,.083,OR,LAITON)
        o.poutre(w-v*2.769,w+v*2.769,.149,JADE,ÉMAIL)
        lunette(o,d,m+u*1.263,-v,1.682)
        disque(c,m+u*1.263+Y*.627,Y,.341,1.263,OR,PLEIN,8)
    g.ajouter(cle,o,d,c)

def rotonde(g,q,u,v):
    cle="tripla_miroir"
    o=g.lot(cle,"AbriDuCiel")
    d=g.lot(cle,"ProcheLaitonsDuCiel")
    c=g.contact(cle,"AbriDuCiel")
    m=q(0.,0.)
    plancher(o,d,c,m,u,16.,20.,14)
    for x in (-9.617,-5.066,0.,5.066,9.617):
        for z in (-7.68,-3.942,0.,3.942,7.68):fût(o,q(x,z),.32)
        o.poutre(q(x,-7.883)-Y*.417,q(x,7.883)-Y*.417,.352,NOIX,BOIS)
    for s in (-1,1):
        for a,b in ((-9.647,-2.324),(2.324,9.647)):
            main(o,c,q(a,s*7.869),q(b,s*7.869))
        main(o,c,q(9.834*s,-7.649),q(9.834*s,7.649))
        canots(o,d,c,q,11.632*s,-2.4*s,JADE if s==1 else VIOLET)
        modèle(g,"Banc",2,q(s*8.116,-.522),atan2(u.z,u.x)+s*pi/2,.987)
        for t in (-1,1):modèle(g,"Fanal",1,q(9.526*s,t*7.468),atan2(u.z,u.x))
    # La table d'orientation affleure le plancher. Son centre est le repère du plan.
    disque(o,m+Y*.006,Y,3.966,.018,JADE,ÉMAIL,48)
    disque(o,m+Y*.016,Y,3.844,.013,IVOIRE,GRÈS,48)
    etoile(o,m+Y*.026,u,v,3.602,AZUR,16,.446,ÉMAIL)
    etoile(d,m+Y*.031,u,v,2.035,OR,8,.586,LAITON)
    disque(o,m+Y*.032,Y,.714,.012,VIOLET,ÉMAIL,28)
    for j in range(32):
        t=tau*j/32
        w=u*cos(t)+v*sin(t)
        disque(d,m+w*3.732+Y*.027,Y,.063,.019,SANG if j%4 else JADE,ÉMAIL,8)
    # Huit lés tendus des tenons d'angle au petit oculus ouvert.
    def couronne(j,rayon,h):
        t=(j+.5)*pi/4
        return m+(u*cos(t)+v*sin(t))*rayon+Y*h
    for i in range(8):
        def p(j,r,y):return couronne((j+i)%8,r,y)
        pied=p(0,6.212,0.)
        colonne(o,d,c,pied,4.212,1.169)
        origine=p(0,1.569,7.746)
        fin=p(0,7.328,3.536)
        o.poutre(origine,fin,.21,LAQUE,BOIS)
        o.poutre(p(0,6.212,4.273),p(1,6.212,4.273),.211,JADE,ÉMAIL)
        o.poutre(p(0,6.212,3.618),p(0,5.117,5.174),.112,OR,LAITON)
        toile_tendue(o,origine,p(1,1.569,7.746),p(1,7.328,3.536),fin,
                     LAGON if i%2 else AZUR,OR,-Y*.682,les=6,motif=1,ralingue=0.)
        w=p(1,7.328,3.536)
        o.poutre(fin,w,.094,OR,LAITON)
        for j in range(9):
            b=fin.lerp(w,j/9)
            e=fin.lerp(w,(j+1)/9)
            h=(b+e)*.5-Y*(.223+.084*(j%2))
            o.face([b,e,h],LAIT if j%2 else LAQUE,ÉTOFFE)
            if j%2:disque(d,h+Y*.041,Y,.041,.067,OR,LAITON,7)
        if i%2:
            luminaire(g,o,d,pied+Y*2.813,Y.cross((m-pied).normalized()),1.261)
        else:
            t=Y.cross((pied-m).normalized())
            lunette(o,d,m+(pied-m)*.779,t,1.796)
            disque(c,m+(pied-m)*.779+Y*.722,Y,.373,1.441,OR,PLEIN,8)
    for r,h,ep,t in ((1.568,7.773,.216,OR),(1.429,8.073,.121,JADE),(1.374,8.237,.082,OR)):
        anneau(o,m+Y*h,u,v,r,ep,t,LAITON if t==OR else ÉMAIL,32)
    for i in range(8):
        p=couronne(i,1.519,7.724)
        w=(p-m-Y*7.724).normalized()
        o.fut(p,p+w*.362+Y*1.126,.116,.017,OR,LAITON,8)
        d.fut(p+w*.357+Y*1.009,p+w*.357+Y*1.229,.131,.044,GLACE,ÉMAIL,9)
    main(o,c,q(-1.973,7.869),q(1.973,7.869))
    g.ajouter(cle,o,d,c)


def jardins(g,sol,q,u):
    """Les pieds de la saulaie suivent la pente réelle. Les lotus suivent la nappe."""
    familles=(
        ("Saule",saule,("",None,"Canop","Tresses","CanopRejets","Pointes"),(0,0,208,112,51)),
        ("Roseau",roseliere,("","Fuseaux"),(174,65)),
        ("Iris",iris,("","Etamines"),(89,52)),
        ("Lotus",lotus,("","Boutons"),(112,62)))
    sujets={}
    for i,(nom,fabriquer,prefixes,distances) in enumerate(familles):
        for k in range(2):
            noms=[("Appuis" if a is None else a)+"Etang"+nom+str(k) for a in prefixes]
            lots=[g.lot(BERGES,n,"Contacts" if n.startswith("Appuis") else "Etang",True) for n in noms]
            fabriquer(lots,Random(723005+i*117+k*271),k)
            for obj in lots:obj.centre=point(k*17.,0.,i*17.)
            g.ajouter(BERGES,*lots)
            sujets[nom,k]=tuple(zip([a for a in noms if not a.startswith("Appuis")],distances))
    r=Random(718216)
    def poser(nom,p,e=1.):
        a=r.uniform(0.,tau)
        for n,b in sujets[nom,r.randrange(2)]:g.pose(BERGES,n,p,a,e,b)
    # Ne pas gagner le sentier de la route ou le pied de la passerelle.
    routes=[(x,z) for i in (4,5,6) for x,z in sol.plan["voies"][i] if hypot(x-ÉTANG[0],z-ÉTANG[1])<439.]
    for j in range(71):
        a=tau*(j+r.uniform(-.31,.31))/71.
        dx,dz=cos(a),sin(a)
        lac=sol.rive(*ÉTANG,dx,dz,maxi=401,cote=EAU,debut=96.)
        if not lac:continue
        x,z,l=lac
        if abs((x-ÉTANG[0])*u.x+(z-ÉTANG[1])*u.z)<16. and z>ÉTANG[1]:continue
        if any((x-i)**2+(z-h)**2<32.**2 for i,h in routes):continue
        def pied(t,b,flotte=False):
            xx,zz=x+t*dx-b*dz,z+t*dz+b*dx
            y=sol.hauteur(xx,zz)
            if flotte and y>EAU-.06:return None
            return point(xx,EAU if flotte else y,zz)
        if j%3==0:
            p=pied(7.762,0.)
            if p.y>EAU+.179:poser("Saule",p-Y*.143,r.uniform(.748,1.146))
        for i in range(r.randrange(4,10)):
            p=pied(r.uniform(-2.861,.614),r.uniform(-5.,5.))
            if p.y<EAU+.317:poser("Roseau",p,r.uniform(.781,1.119))
        for i in range(6):
            p=pied(r.uniform(.061,4.447),r.uniform(-4.,4.))
            if EAU-.021<=p.y<EAU+.877:poser("Iris",p-Y*.034,r.uniform(.827,1.211))
        for i in range(1+j%4):
            p=pied(r.uniform(-8.,-3.),r.uniform(-6.,6.),True)
            if p is not None:poser("Lotus",p,r.uniform(.767,1.324))
    for j in range(27):
        h=r.uniform(-197.,-11.)
        s=r.choice((-1,1))
        x=s*r.uniform(4.271,7.156)
        if s>0 and -148.<h<-85.:x+=RIVE_2
        if s<0 and (abs(h+163.)<7. or abs(h+64.)<7.):continue
        for i in range(r.randrange(3,8)):
            poser("Lotus",q(x+s*r.uniform(0.,3.114),h+r.uniform(-2.477,2.477),EAU),r.uniform(.768,1.232))
    for s in (-1,1):
        for i in range(21):
            p=q(s*r.uniform(3.798,10.668),r.uniform(-204.,-195.),None)
            if p.y<EAU+.342:poser("Roseau",p,r.uniform(.781,1.177))


def construire(g,sol):
    p,l=rive(sol)
    if abs(sol.plan["niveau_eau"]-EAU)>.001:raise ValueError("Revoir le tirant d'eau des canots")
    def absolu(x,t,y=PONT):return point(*p(x,y,t))
    def q(x,t,y=PONT):return absolu(x,l+t,y)
    u=(q(21.,0.)-q(-21.,0.)).normalized()
    v=u.cross(Y)
    travées(g)
    berge(g,absolu,u,v,sol)
    pontons(g,q,u,v)
    rotonde(g,q,u,v)
    jardins(g,sol,q,u)
    return PILOTS,BERGES
