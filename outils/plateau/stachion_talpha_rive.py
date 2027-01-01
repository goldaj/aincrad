"""Grève qui épouse chaque triangle de terrain, jusqu'à la nappe."""
# ruff: noqa: F403,F405
from math import hypot,atan2,radians
from stachion_talpha_roche import *
from maillage import CHAUX


def decouper(points,cote,haut):
    """Sutherland-Hodgman dans le plan de la face, sans changer l'altitude."""
    if not points:
        return []
    propre=[]
    a=points[-1]
    for b in points:
        if (a.y<cote)!=(b.y<cote):
            propre.append(a.lerp(b,(cote-a.y)/(b.y-a.y)))
        if (b.y>=cote)==haut:
            propre.append(b)
        a=b
    return propre


def bande_rive(r,limites):
    """Faces uniques dans une boîte XZ du disque adaptatif."""
    x0,z0,x1,z1=limites
    def indice(a):
        return int((a+r.decalage)//r.pas)
    for iz in range(indice(z0),indice(z1)+1):
        for ix in range(indice(x0),indice(x1)+1):
            cellule=r.secteur(ix+iz*r.cote)
            faces=set()
            for (x,z),f in cellule.items():
                if x0-8.<8*x<=x1 and z0-8.<8*z<=z1:
                    faces.update(f)
            yield from sorted(faces)


def pigment(p,bas,haut,teinte):
    t=min(1.,max(0.,(p.y-bas)/(haut-bas)))
    c=min(1.,max(0.,(p.y-6.1)/3.3))
    def canal(k):
        a,b=(int(col[k:k+2],16) for col in teinte)
        return min(255,round((a+(b-a)*t)*(1.-.196*c)))
    return "".join(f"{canal(j):02x}" for j in (0,2,4))


def sable(lot,r,limites,azimut,arc,largeur,sec):
    """Une projection radiale sert uniquement à borner le haut de la plage.
    Tous les points conservés sont extraits des triangles, même à la laisse.
    """
    niveau=r.plan["niveau_eau"]
    axe=radians(azimut)
    profils={}
    for i in range(-arc-4,arc+5):
        a=axe+radians(i)
        d=r.rive(.001,.001,sin(a),-cos(a),debut=260.,maxi=633.,cote=niveau)
        profils[i]=(d[2] if d else 477.)
    def distance(q):
        a=atan2(q.x,-q.z)-axe
        t=atan2(sin(a),cos(a))*180/pi
        i=int(t//1.)
        if i not in profils or i+1 not in profils:
            return -84.
        bord=profils[i]+(profils[i+1]-profils[i])*(t-i)
        d=bord+largeur*max(.44,1.-.59*(t/arc)**4)+2.64*sin(.117*q.z+.081*q.x)
        return min(d-hypot(q.x,q.z),hypot(q.x,q.z)-bord+56.,7.*(arc-abs(t)),
                   4.*(sec+.429*sin(q.z*.039)+.334*sin(q.x*.047)-q.y))
    for face in bande_rive(r,limites):
        x=sum(a for a,_,_ in face)/3.
        z=sum(b for _,_,b in face)/3.
        a=atan2(x,-z)-axe
        i=round(atan2(sin(a),cos(a))*180/pi)
        if abs(i)>arc+4 or max(p[1] for p in face)<niveau-.247:
            continue
        haut=sec+.871
        pts=[]
        a=P(*face[-1])
        d=distance(a)
        for k in face:
            b=P(*k)
            t=distance(b)
            if (d<0.)!=(t<0.):
                pts.append(a.lerp(b,d/(d-t)))
            if t>=0.:
                pts.append(b)
            a,d=b,t
        if len(pts)<3:
            continue
        if (pts[1]-pts[0]).cross(pts[2]-pts[0]).y<0.:
            pts.reverse()
        for b,t,c in ((niveau-.247,niveau+.38,("90b5ad","dfceae")),
                      (niveau+.38,1.681,("dfceae","f7f1dc")),
                      (1.681,haut,("f7f1dc","fffcf0"))):
            f=decouper(decouper(pts,b,True),t,False)
            for k in range(1,len(f)-1):
                tri=f[0],f[k],f[k+1]
                if (tri[1]-tri[0]).cross(tri[2]-tri[0]).length<.00003:
                    continue
                lot.o.face([p+Y*.018 for p in tri],mat=CHAUX,
                           tons=[pigment(p,b,t,c) for p in tri],
                           uv=[(p.x*.483,p.z*.483) for p in tri])


def nacrier(o,p,u,e,k):
    """Coquille en éventail à côtes alternées."""
    v=u.cross(Y)
    for i in range(9):
        def q(j):
            a=(j-4.5)*.212
            return p+(v*cos(a)+u*sin(a)+Y*(.126 if j%2 else .297))*e
        o.face([p,q(i),q(i+1)],(IVOIRE,"df9078","f1d8b8","f5b697")[(i%2)+k*2],GRÈS)


def debris(lot,r,azimut,arc,nb):
    s=lot.r
    for i in range(nb):
        a=radians(s.uniform(azimut-arc,azimut+arc))
        u=P(sin(a),0.,-cos(a))
        v=u.cross(Y)
        bord=r.rive(.001,.001,u.x,u.z,debut=300.,maxi=633.,cote=.55)
        if not bord:
            continue
        x,z,_=bord
        t=P(x,0.,z)+u*s.uniform(.47,10.829)
        if hypot(t.x+314.,t.z+287.)<9. or abs(t.x+350.-1.094*(t.z+320.))<4.2:
            continue
        e=s.uniform(.076,.302)
        for j in range(8):
            q=t+u*s.uniform(-1.41,1.41)+v*s.uniform(-3.48,3.48)
            q=pied(r,q.x,q.z,-.016)
            if j<2:
                lot.d.boule(q,(1.27*e,.34*e,e),s.choice(GREVES),ROC,6,3)
            elif j%2:
                nacrier(lot.d,q+Y*.012,radial(s.uniform(0.,tau)),s.uniform(.083,.186),j%3==0)
            else:
                lot.d.boule(q,(e*.537,e*.234,e*.387),s.choice((IVOIRE,"cc987b","69787d")),ROC,6,3)
        if i%7==0:
            t+=u*6.663
            q=pied(r,t.x,t.z)
            if q.y>1.3:
                for j in range(12):
                    w=radial(j*2.39)
                    p=pied(r,q.x+w.x*.241,q.z+w.z*.241)
                    feuille(lot.d,p,Y*s.uniform(.454,.799)+w*.466,w.cross(Y)*.172,
                            s.choice(("60866d","97a86e","779556")))


def construire_rives(g,r):
    lot=Lot(g,"greve","Greve")
    sable(lot,r,(-642.,-634.,-15.,-16.),-45,31,86.,9.372)
    debris(lot,r,-45,27,118)
    lot.finir()
    lot=Lot(g,"sud","Sud")
    sable(lot,r,(-472.,226.,426.,655.),176,31,55.,7.193)
    debris(lot,r,176,25,65)
    lot.finir()


def graminees(o,p,e,s):
    for j in range(13):
        u=radial(j*2.39)
        q=p+u*.091*e
        a=q+(Y*s.uniform(.344,.791)+u*.366)*e
        feuille(o,q,a-q,u.cross(Y)*(.087*e),s.choice(("c6bf85","9d9b66","719880")))
        if j%4==0:
            b=q+Y*(.633*e)+u*.329*e
            o.poutre(q,b,.014*e,"94935c",TRONC)
            for k in range(5):
                v=radial(k*tau/5.)
                feuille(o,b,(v*.146+Y*.053)*e,v.cross(Y)*(.116*e),IVOIRE)
            o.boule(b,(.047*e,.043*e,.045*e),OR,FRUIT,6,3)


def construire_laisses(g,r):
    lot=Lot(g,"nacre","Nacre")
    v=P(350.,0.,320.).normalized()
    u=Y.cross(v)
    depart=P(-350.,0.,-320.)
    s=lot.r
    # Ruban de dépôts naturels au droit des premières vagues.
    for i in range(-23,23):
        a=radians(-47.56+i*.431)
        x,z,_=r.rive(.001,.001,sin(a),-cos(a),debut=300.,maxi=633.,cote=.55)
        q=P(x,0.,z)
        for j in range(12):
            t=q+u*s.uniform(-1.37,1.37)-v*s.uniform(.038,1.864)
            f=pied(r,t.x,t.z,-.022)
            e=s.uniform(.034,.16)
            if j%4==1:
                nacrier(lot.d,f,radial(i+2.34*j),e,s.randint(0,1))
            else:
                lot.d.boule(f,(e,.354*e,.713*e),s.choice(("818f97","e1b097","bcada4","f8ecd5")),ROC,6,3)
    for signe in (-1,1):
        for i in range(27):
            q=depart+v*s.uniform(-7.,37.)+u*signe*s.uniform(5.81,31.43)
            a=pied(r,q.x,q.z,-.014)
            if a.y<1.6:
                continue
            e=s.uniform(.443,.929)
            for j in range(s.randint(1,4)):
                t=a+radial(i*.782+j*2.389)*s.uniform(.34,1.273)
                b=pied(r,t.x,t.z,-.014)
                graminees(lot.o,b,e,s)
                for k in range(3):
                    t=b+radial(k*2.391)*(.286+k*.171)
                    f=pied(r,t.x,t.z,-.022)
                    if j%2:
                        nacrier(lot.d,f,radial(i+j+k),.155*e,j%3==0)
                    else:
                        lot.d.boule(f,(.163*e,.071*e,.099*e),s.choice(GREVES),ROC,6,3)
        for j in range(3):
            a=depart+v*(-4.+j*6.163)+u*signe*(12.67+j*11.83)
            h=s.uniform(.53,.967)
            piliers(lot,r,a.x,a.z,1.514,.943,h,u,GREVES,n=8)
    lot.finir()
