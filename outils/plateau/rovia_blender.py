"""Blender en arrière-plan, patines et volumes des rives du 004."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fabrique_blender import *


def coque(o,teinte="17314d",pont="aa5636",largeur=.575,longueur=2.42,proue=.91):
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
        o.taille_douce(q+Y*.069,(w*1.41,.057,.261),"87383c",ÉTOFFE,k=0,coupe=.024)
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
        coque(o,col,bois,w,l,h)
        g.ajouter("gondoles",o)
    g.finir((0,0,0),5.,barque=True)


def main():
    args=sys.argv[sys.argv.index("--")+1:]
    sortie=Path(args[0]).resolve()
    for nom in args[1:] or ["gondoles"]:
        if nom=="gondoles": gondoles(sortie)
        elif nom=="balcon":
            from rovia_balcon import balcon
            balcon(sortie)
        elif nom=="palais":
            from rovia_palais import palais
            palais(sortie)
        elif nom=="ponts":
            from rovia_ponts import ponts
            ponts(sortie)
        elif nom=="quais":
            from rovia_quais import quais
            quais(sortie)
        elif nom=="place":
            from rovia_place import place
            place(sortie)
        elif nom=="chantier":
            from rovia_chantier import chantier
            chantier(sortie)
        elif nom=="rues":
            from rovia_rues import rues
            rues(sortie)
        elif nom=="usco":
            from rovia_usco import usco
            usco(sortie)
        elif nom=="yofel":
            from rovia_yofel import yofel
            yofel(sortie)
        elif nom=="parvis":
            from rovia_parvis import parvis
            parvis(sortie)
        elif nom=="ramees":
            from rovia_ramees import ramees
            ramees(sortie)
        elif nom=="negoces":
            from rovia_negoces import negoces
            negoces(sortie)
        elif nom=="squares":
            from rovia_squares import squares
            squares(sortie)
        elif nom=="goulets":
            from rovia_goulets import goulets
            goulets(sortie)
        elif nom=="amarres":
            from rovia_amarres import amarres
            amarres(sortie)
        elif nom=="oratoire":
            from rovia_oratoire import oratoire
            oratoire(sortie)
        elif nom=="canopee":
            from rovia_canopee import canopee
            canopee(sortie)
        elif nom=="pavillon":
            from rovia_pavillon import pavillon
            pavillon(sortie)
        elif nom=="corniches":
            from rovia_corniches import corniches
            corniches(sortie)
        else: raise ValueError(f"Chantier de Rovia inconnu · {nom}")


if __name__=="__main__":
    main()
