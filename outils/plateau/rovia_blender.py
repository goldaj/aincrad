"""Blender en arrière-plan, patines et volumes des rives du 004."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fabrique_blender import *


def coque(o,teinte="17314d",pont="aa5636",largeur=.575,longueur=2.42,proue=.91,ivoire=False):
    """Deux ceintures de listons suivent la tonture. L'avant regarde vers -Z."""
    n=26
    def membrure(t,h,flanc):
        k=abs(t)
        x=largeur*(1.-k**2.51)*(.314+.661*h)+.028
        y=-.257+.579*h+k**4.4*(.616 if t<0 else .222)*(.49+.51*h)
        z=-t*(longueur if t>=0 else longueur*.71)
        return point(x*flanc,y,z)

    for s in (-1,1):
        for k in range(n):
            t,u=2*k/n-1.,2*(k+1)/n-1.
            for j in range(5):
                h,g=j/5.,(j+1)/5.
                a,b,c,d=membrure(t,h,s),membrure(u,h,s),membrure(u,g,s),membrure(t,g,s)
                o.face([a,b,c,d],melange(teinte,.797+.063*j),ÉMAIL)
                if j>=2:
                    z=X*s*.044
                    o.face([d-z,c-z,b-z,a-z],melange(pont,1.14-.087*j),BOIS)
        for h,r,col,mat in [(1.,.049,"402e2c",BOIS),(.99,.019,OR,LAITON),(.77,.019,"e4ad55",LAITON),(.42,.011,OR,LAITON)]:
            p=[membrure(2*i/n-1.,h,s)+X*(s*.052 if h==.99 else .0) for i in range(n+1)]
            o.courbe(p,r,col,mat,7,lisser=True)
        for k in range(3,n-3,3):
            t=2*k/n-1.
            o.courbe([membrure(t,h,s)-X*s*.054 for h in (.48,.66,.81,.94)],.022,"dd9950",BOIS,5)
            disque(o,membrure(t,.838,s)+X*.024*s,X,.024,.021,OR,LAITON,8)
    for k in range(n):
        t,u=2*k/n-1.,2*(k+1)/n-1.
        for h,c in [(.53,pont),(0.,"483135")]:
            a,b,c0,d=membrure(t,h,-1),membrure(u,h,-1),membrure(u,h,1),membrure(t,h,1)
            o.face([a,b,c0,d],melange(c,.91+.079*cos(k*8.21)),BOIS)
    for v in [-.47,.384]:
        q=membrure(v,.84,0.)
        w=abs(membrure(v,.84,1).x)
        o.taille_douce(q,(2*w,.1,.326),"b87542",BOIS,k=0,coupe=.019)
        for i in (-1,1): o.poutre(q-X*w+Z*(i*.138)+Y*.046,q+X*w+Z*(i*.138)+Y*.046,.016,OR,LAITON)
        soie = "f1dec0" if ivoire else "87383c"
        o.taille_douce(q+Y*.069,(w*1.41,.057,.261),soie,ÉTOFFE,k=0,coupe=.024)
        for i in (-1,1):
            # Galon tissé et trois boutons dans le creux de l'assise.
            b=q+Y*.098+X*(w*.612*i)
            for x in (-.013,.013):
                o.poutre(b+X*x-Z*.108,b+X*x+Z*.108,.006,"c18844",ÉTOFFE)
            for z in (-.071,.0,.071):
                disque(o,b+Z*z,Y,.01,.004,OR,LAITON,7)
    # Proue inspirée de l'iris d'eau. Une volute en laiton masque la tête
    # de l'étrave, avec deux lames recourbées de part et d'autre du bois.
    p=membrure(1.,.43,0.)
    t=p+Y*proue-Z*.148
    o.courbe([p,p+Y*.146-Z*.064,t+Z*.047-Y*.197,t],[.084,.07,.045,.016],OR,LAITON,9)
    for s in (-1,1):
        pts=[membrure(i/n,.982,s) for i in range(n-7,n+1)]
        pts.extend([membrure(1.,1.,0.)-Z*.05+Y*.058,t-Y*.102,t])
        o.courbe(pts,[.024]*(len(pts)-1)+[.012],OR,LAITON,7)
        o.courbe([t-Y*.211,t+X*.082*s+Z*.021-Y*.145,t+X*.071*s-Y*.098,t-Y*.046],
                 [.01,.018,.024,.009],"f4cf77",LAITON,7)
    o.boule(t-Y*.126+Z*.017,(.043,.061,.041),"2c9ea4",ÉMAIL,10,5)
    anneau(o,t-Y*.128+Z*.028,X,Y,.051,.011,OR,LAITON,14,rayon_v=.069)
    # Deux brins d’iris incrustés dans la pointe. Le fil clair reste visible
    # assis, même lorsque la partie basse de la coque passe sous le reflet.
    for s in (-1,1):
        col="266c72" if ivoire else "30b6b0"
        axe=[membrure(.374+.558*i/16,.958,s)-X*s*.027+Y*.012 for i in range(17)]
        o.courbe(axe,.013,OR,LAITON,6)
        for j in (4,8,12):
            b=axe[j]
            avant=(axe[j+1]-axe[j-1]).normalized()
            delta=point(-s*.055,.032,.008)
            o.courbe([b-avant*.059,b+delta,b+delta*1.34+avant*.093],
                     [.006,.024,.004],col,ÉMAIL,7)
            o.boule(b+Y*.009,(.014,.016,.014),"fce9c0",ÉMAIL,7,4)
        brin=t+Z*.041-Y*.081
        o.courbe([t-Y*.189,brin+X*s*.063,brin+X*s*.096+Y*.064,brin+X*s*.085+Y*.113],
                 [.011,.023,.013,.002],col,ÉMAIL,7)
        o.courbe([t-Y*.189,brin+X*s*.058+Z*.016,brin+X*s*.086+Y*.079+Z*.009],
                 [.006,.007,.002],OR,LAITON,5)
    a=membrure(-1.,.36,0.)
    o.poutre(a,a+Y*.398,.092,pont,BOIS)
    o.boule(a+Y*.417,(.064,.092,.064),OR,LAITON,8,4)
    for s in [-1,1]:
        a=point(s*largeur*.8,.357,.94)
        b=point(s*largeur*.838,.425,-1.22)
        o.courbe([a,b],[.026,.018],"e59d5c",BOIS,7)
        o.poutre(a+Y*.006,a+Z*.284+Y*.005,.054,"95522d",BOIS,.106)


def gondoles(sortie):
    g=Fabrique("Gondoles","rovia",sortie)
    for nom,col,bois,w,l,h in [("Barque","113a51","b55738",.519,2.32,.803),
                              ("Nacre","f3e5b7","ba5f3d",.749,2.957,.864),
                              ("Ardoise","13283b","80463b",.654,3.257,1.31),
                              ("Cinabre","68272a","965039",.589,2.86,1.04)]:
        o=g.lot("gondoles",nom,"Barques",True)
        coque(o,col,bois,w,l,h,nom=="Nacre")
        g.ajouter("gondoles",o)
    g.finir((0,0,0),5.,barque=True)


def main():
    args=sys.argv[sys.argv.index("--")+1:]
    sortie=Path(args[0]).resolve()
    from ateliers_004 import module
    from importlib import import_module
    for nom in args[1:] or ["gondoles"]:
        fabriquer = gondoles if nom == "gondoles" else getattr(import_module(module(nom)), nom)
        fabriquer(sortie)


if __name__=="__main__":
    main()
