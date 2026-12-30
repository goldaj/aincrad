"""Sous-faces des trois terrasses, en mètres dans le repère du jeu.

La lèvre et la hauteur des pointes restent celles du plan. La composition
porte sur la partie suspendue, sans déplacer les promenades au-dessus.
"""
from math import cos, sin, tau, pi
from random import Random

from mathutils import Vector as V

from ensembles_blender import anneau, radial, limbe
from maillage import X, Y, Z, melange, CUIVRE, GRÈS, BOIS, LAITON, FER, PLEIN, LAMPE

OR = "e8b769"
IVOIRE = "eadbb6"

# (rayon relatif, profondeur, déport du centre). Le rapport largeur / hauteur
# de l'ellipse et le signe du déport viennent de la fiche du jardin.
PROFILS = {
    "Astronome": [
        (.002,1.,1.), (.031,.899,.996), (.057,.745,.91), (.096,.587,.67),
        (.16,.484,.46), (.26,.382,.285), (.38,.324,.11), (.52,.257,.038),
        (.68,.189,0.), (.817,.151,0.), (.94,.092,0.), (1.,.049,0.)],
    # La lèvre reste fine. Le profil de la vasque ne se resserre en tige
    # qu’une fois les deux rangs d’arcades dégagés, vers l’amont du jet.
    "Sources": [
        (.002,1.,1.), (.018,.827,.992), (.038,.607,.967), (.069,.411,.921),
        (.107,.303,.796), (.197,.202,.59), (.318,.153,.343), (.464,.124,.153),
        (.623,.104,.046), (.781,.087,0.), (.896,.054,0.), (1.,.008,0.)],
    "Verger": [
        (.002,1.,1.), (.053,.834,.965), (.076,.655,.921), (.13,.57,.745),
        (.228,.508,.514), (.306,.449,.25), (.426,.425,.148), (.523,.33,.083),
        (.676,.269,.032), (.79,.165,0.), (.934,.147,0.), (1.,.049,0.)],
}


def point(profil, d, i, a):
    f, k, e = profil[i]
    x = e*d["b"]
    return V((x+f*d["w"]*cos(a), -.46-k*d["h"], f*d["d"]*sin(a)-.226*x))


def arceau(o, points, epaisseurs, ton, mat, n):
    """Interpolation cubique entre les attaches de la nervure en version fine."""
    def densifier(valeurs):
        sortie=[]
        for i in range(len(valeurs)-1):
            p,q=valeurs[i:i+2]
            entree=.5*(q-valeurs[max(0,i-1)])
            fin=.5*(valeurs[min(len(valeurs)-1,i+2)]-p)
            for j in range(3):
                t=j/3
                sortie.append(p+(q-p)*(t*t*(3-2*t))+(entree*(1-t)-fin*t)*(t*(1-t)))
        return sortie+[valeurs[-1]]
    if n>=6:
        points=densifier(points)
        epaisseurs=densifier(epaisseurs)
    o.courbe(points,epaisseurs,ton,mat,n,lisser=True)


def armature(o, nom, d, fin):
    profil = PROFILS[nom]
    n = 144 if fin else 72
    poses = [[point(profil,d,j,tau*i/n) for i in range(n)] for j in range(len(profil))]
    # Pierres en écaille aux Sources, cartouches sombres sous la sphère et
    # assises d'ocre sous les pommiers. La même alternance aux deux distances.
    pierres = {
        "Astronome": ("384f66","416787","304363","628ca0"),
        "Sources": ("92bab0","a5cbcc","79a399","d2ddc7"),
        "Verger": ("8b6252","915c47","c18e62","e6bd77"),
    }[nom]
    for j in range(len(poses)-1):
        p,q=poses[j:j+2]
        for i in range(n):
            angle=(i-.5)*tau/n
            secteur=int(angle*24/tau+24.)
            if nom=="Astronome":
                c=2 if j in (3,6,9) else 3 if j==10 else secteur%2
                nuance=.841+.16*cos(12.*angle)
            elif nom=="Sources":
                c=3 if j in (3,5,9) else 2 if j==7 else secteur%2
                nuance=.757+.211*cos(12.*angle)+.223*j/11.
            else:
                # L'ocre devient plus clair et la mousse se densifie vers
                # la rive. Une nervure traverse plusieurs assises.
                def mousse(k,l):
                    a=tau*l/n
                    fond=("875239","955637","be965c","7e8d55")[min(k//3,3)]
                    accent=.544+.198*cos(9.*a-1.742*sin(.44*k))+.174*sin(3.*a+.59*k)
                    return melange(fond,accent+.373*k/11.)
                o.face([p[i-1],q[i-1],q[i],p[i]],mat=GRÈS,tons=[
                    mousse(j,i-1),mousse(j+1,i-1),mousse(j+1,i),mousse(j,i)])
                continue
            o.face([p[i-1],q[i-1],q[i],p[i]],melange(pierres[c],nuance),GRÈS)
    o.face(poses[0],pierres[2],GRÈS)
    def p(i,a):
        return point(profil,d,i,a)
    def cercle(i,ep,ton,mat,bas):
        colonne=[v-Y*bas for v in poses[i]]
        o.courbe(colonne+[colonne[0]],ep,ton,mat,7 if fin else 4,cap=False,lisser=True)
    if nom=="Astronome":
        meridiens(o,p,cercle,fin)
    elif nom=="Sources":
        aqueduc(o,p,cercle,fin)
    else:
        racines(o,p,cercle,fin)
    return poses[-1]



def meridiens(o, p, cercle, fin):
    """Des lames arquées portent deux couronnes au-dessous de la sphère."""
    cercle(5,.342,OR,LAITON,.127)
    cercle(9,.534,"9c8660",LAITON,.319)
    if fin:
        cercle(10,.163,IVOIRE,GRÈS,.087)
        cercle(8,.137,"406675",CUIVRE,.072)
    # La seconde couronne est tenue en retrait par les lames.
    centre=(p(3,0)+p(3,pi))*.5-Y*1.07
    anneau(o,centre,X,Z,13.7,.45,OR,LAITON,96 if fin else 48,rayon_v=12.54)
    if fin:
        anneau(o,centre-Y*.352,X,Z,13.7,.151,IVOIRE,GRÈS,96,rayon_v=12.54)
        anneau(o,centre+Y*.151,X,Z,12.668,.16,"8ebacc",CUIVRE,96,rayon_v=11.418)
    for i in range(12):
        a=tau*i/12
        u=radial(a)
        noeud=centre+X*(cos(a)*13.7)+Z*(sin(a)*12.54)
        lame=[p(1,a),p(2,a)+u*2.7-Y*1.31,noeud,p(6,a)+u*1.36-Y*5.49,
              p(7,a)+u*1.81-Y*3.12,p(9,a)-Y*.417,p(11,a)-Y*.082]
        arceau(o,lame,[.21,.376,.586,.729,.711,.83,.452],"ba9969",LAITON,8 if fin else 5)
        if fin:
            v=radial(a+pi*.5)
            arceau(o,[q-Y*e for q,e in zip(lame,[.21,.427,.617,.786,.762,.869,.497])],
                     [.066,.107,.17,.19,.172,.181,.105],"405679",FER,6)
            # Une perle à chaque rencontre de la couronne et du méridien.
            o.fut(noeud-Y*.785,noeud+Y*.613,1.04,.826,OR,LAITON,9)
            o.boule(noeud-Y*.784,(.679,.6,.679),"ffdfb4",LAMPE,9,5)
            for s in (-1,1):
                o.courbe([noeud+Y*.51,p(5,a)+v*s*1.58-Y*.881,p(6,a)+v*s*3.1],
                         [.33,.224,.377],"688da3",CUIVRE,6)
    if fin:
        for i in range(72):
            a=tau*(i+.5)/72
            pt=p(9,a)-Y*.53
            o.poutre(pt,pt-radial(a)*(3.1 if i%3==0 else 1.24)-Y*.81,.187,IVOIRE,GRÈS)


def aqueduc(o,p,cercle,fin):
    """Deux rangs d'archivoltes prolongent les arcades du jardin des Sources."""
    cercle(4,.586,"62b6ac",CUIVRE,.17)
    cercle(7,.589,IVOIRE,GRÈS,.187)
    cercle(10,.353,"5e9f9e",CUIVRE,.214)
    if fin:
        cercle(9,.276,OR,LAITON,.26)
        cercle(5,.221,"e2cd99",LAITON,.144)
    n=16
    portee=3.12
    for i in range(n):
        a=tau*i/n
        q=p(7,a)-Y*portee
        console=[p(1,a),p(2,a)-Y*.364,p(3,a)-Y*1.31,p(4,a)-Y*2.11,
                 p(5,a)-Y*2.39,p(6,a)-Y*2.67,q,p(9,a)-Y*.874,p(11,a)-Y*.069]
        arceau(o,console,[.107,.327,.564,.866,1.067,1.156,.78,.521,.264],
               "c7d7c7",GRÈS,7 if fin else 5)
        o.fut(q+Y*.52,p(7,a),.746,1.376,"efdbb1",GRÈS,9 if fin else 5)
        o.fut(q+Y*1.13,q-Y*.74,1.358,.942,"609b9d",CUIVRE,10 if fin else 6)
        o.fut(q-Y*.74,q-Y*1.67,.811,.052,OR,LAITON,9 if fin else 5)
        m=15 if fin else 7
        arc=[p(7,a+tau*j/(m*n))-Y*(portee-2.51*sin(pi*j/m)**.637) for j in range(m+1)]
        o.courbe(arc,.492,IVOIRE,GRÈS,6 if fin else 4,lisser=True)
        if fin:
            o.courbe([v-Y*.546 for v in arc],.212,OR,LAITON,6)
            arceau(o,[v-Y*h for v,h in zip(console[2:],[.886,1.1,1.32,1.28,.97,.77,.397])],
                     [.13,.14,.18,.21,.286,.21,.116],"68bfc2",CUIVRE,6)
            arriere=[p(5,a+tau*j/(12*n))-Y*(2.44-1.99*sin(pi*j/12)**.788) for j in range(13)]
            o.courbe(arriere,.367,"558592",CUIVRE,7)
            o.boule(arc[m//2]-Y*.393,(.683,.844,.652),"ffdf82",LAMPE,8,5)



def racines(o,p,cercle,fin):
    """Grosses racines de bois doré et retombées vivantes du verger."""
    cercle(10,.471,"889454",CUIVRE,.27)
    for i in range(9):
        a=tau*i/9
        rang=[p(k,a+.197*sin(.44*k))-Y*e for k,e in
              enumerate((.0,.085,.293,.502,.59,.78,1.08,1.81,1.49,.98,.79,.055))]
        arceau(o,rang,[.108,.301,.515,.835,.964,1.19,1.35,1.196,.95,.812,.633,.331],
               "977553",BOIS,9 if fin else 5)
        for s in (-1,1):
            t=a+s*.232
            arceau(o,[rang[6],rang[7]+radial(a+s*pi*.5)*3.1,p(8,t)-Y*1.52,p(9,t+s*.07)-Y*1.41,
                      p(10,t+s*.12)-Y*.89,p(11,t+s*.151)],
                     [1.01,.71,.638,.556,.35,.174],"bf9c6a",BOIS,7 if fin else 4)
        if fin:
            arceau(o,[q-Y*e for q,e in zip(rang[3:],[.898,.99,1.23,1.38,1.3,1.01,.84,.686,.353])],
                     [.086,.137,.144,.212,.211,.174,.141,.129,.072],OR,LAITON,6)
    # Les poses maîtresses et hauteurs ne dépendent pas du niveau de détail.
    r=Random(62049)
    for i in range(33):
        a=tau*(i+r.uniform(.19,.81))/33
        longueur=r.uniform(2.35,7.)*(1.+.594*cos(a*3.1+.56))
        for j in range(r.randint(3,8)):
            b=a+r.uniform(-.041,.041)
            rideau(o,p(11,b),b,longueur*r.uniform(.391,1.176),i*31+j,fin)


def rideau(o,attache,a,h,graine,fin):
    r=Random(85017+graine)
    u=radial(a)
    v=radial(a+.5*pi)
    phase=r.random()*tau
    axe=attache+u*r.uniform(.19,.4)
    teinte=r.choice(("769447","8aad53","4c7d54","98b761","6f9043"))
    fleuri=graine%7 in (1,5)
    def pose(t):
        return axe+v*(.175*sin(phase+6*t)+.588*t*t)-Y*(h*t-.5)+u*(.221*cos(phase-5*t)+.09)
    m=max(6,int(h*2.35)) if fin else 5
    trajet=[attache-u*.24+Y*.453]+[pose(i/m) for i in range(m+1)]
    if fin:
        o.courbe(trajet,[.071*(1.-.86*i/(m+1)) for i in range(m+2)],
                "667138",BOIS,4,lisser=True)
    else:
        o.courbe(trajet,[.26*(1.-.788*i/(m+1)) for i in range(m+2)],
                teinte,PLEIN,4,lisser=True)
        if fleuri:
            centre=pose(.784)
            o.fut(centre+Y*.36,centre-Y*.42,.26,.05,"be9dcd",PLEIN,5)
        return
    n=max(7,int(h*4.6))
    for j in range(n):
        t=(j+r.random())/n
        depart=pose(t)
        angle=phase+2.39*j+r.uniform(-.41,.41)
        b=radial(angle)
        travers=radial(angle+pi*.5)
        taille=r.uniform(.489,.829)*(1.-.53*t)
        fin_tige=depart+b*(taille*.31)-Y*.046
        milieu=fin_tige+(b*.381-Y*.328)*taille
        extremite=milieu+(b*.251-Y*.593)*taille
        rive=milieu+Y*(taille*.13)
        ton=melange(teinte,r.uniform(.597,1.51))
        uv=[(.5,0.),(0.,.413),(.5,.975),(1.,.413)]
        points=[depart,rive-travers*taille*.421,extremite,rive+travers*taille*.421]
        limbe(o,points,ton,coeur=milieu,uv=uv,nervure=(.5,.47))
        if fleuri and j%8==4:
            for k in range(7):
                centre=fin_tige+radial(k*2.34)*(.123-.014*k)-Y*(.091*k+.079)
                ep=.131-.011*k
                o.boule(centre,(ep,ep*1.34,ep),"d6bee7" if k>2 else "ac84c5",PLEIN,5,3)
