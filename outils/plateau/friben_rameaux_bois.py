"""Modèles pour la forêt entretenue. Les branches et les plaques de mousse partagent les mêmes bouquets."""
# ruff: noqa: F403,F405
from friben_mail_bosquets import *
from friben_mail_rives import aiguille
from gradins_blender import gradins,parcours,balustrade
from fabrique_blender import SILEX
from rovia_canopee import feuillage
import friben_rameaux_plan as plan

GRÈGE,BRUN,OCRE,BRAISE="dfc89f","57342d","a86942","9a4732"
AZUR,NUIT,LUNE,JADE,LIERRE="40738a","1c394b","fde6a5","1f6855","326242"
RAMURES=(("29563c","428250","669535","8eb145"),("386963","448559","75994d","96b568"),
         ("61712f","b4b73e","8eae49","7ba056"))
ARDOISE="446576"
BANQUE="rameaux_plants"
FINITION="rameaux_feuilles"
NOMS=("GrappeDuFaitage","GrappeDuReplat","GrappeDesPierres","HouppeDuFeu","HouppeDuVent",
      "MousseAuxBonnets","LierreDuTrou")


def ici(i,x,y,z):return P(*plan.monde(i,x,y,z))


def solnu(sol,i,x,z,t=0.):
    p=ici(i,x,0.,z)
    p.y=sol.hauteur(p.x,p.z)+t
    return p


def dalle(l,p,w,h,e,t=GRÈGE,mat=BLOC):
    l.bloc(p-Y*e*.5,(w,e,h),t,mat)


def spécimen(g,k):
    n=NOMS[k]
    r=Random(83001+29*k)
    o=g.lot(BANQUE,n,modele=True)
    c=g.contact(BANQUE,n)
    f=g.lot(BANQUE,"Canop"+n,modele=True)
    d=g.lot(FINITION,"Proche"+n,modele=True)
    tons=RAMURES[k%3]
    if k<5:
        if k>=3:
            ps=[-Y*1.521,P(.14,.223,-.19),P(-.315,3.023,-.01),P(-.24,6.718,.231),Y*9.728]
            c.courbe(ps,[.814,.695,.461,.366,.15],BRUN,PLEIN,7)
            o.courbe(ps,[.771,.638,.493,.337,.119],BRUN,TRONC,10,lisser=True)
            racines(o,d,ORIGINE,1.31,k,r)
        for i in range(13):
            u=radial(i*2.399+k*1.173)
            a=(ps[2+i//6] if k>=3 else ORIGINE)
            v=u.cross(Y)
            rayon=2.729 if k>=3 else 1.49
            t=Y*(6.09+i*.46 if k>=3 else i*.139-.86)+u*rayon*(1.+.209*sin(i*1.44)-i*.029)
            m=a.lerp(t,.663)+v*.326-Y*.334
            e=r.uniform(1.42,2.38) if k>=3 else r.uniform(.637,.96)
            o.courbe([a,m,t],[e*.075,e*.036,e*.013],BRUN,TRONC,5)
            brassee(f,t,e,tons,r,h=.66,nb=12)
            for s in (-1,1):
                q=t+v*(.369*s)+Y*.099
                feuillage(f,q,(u+Y*.643).normalized(),v,(Y-u*.316).normalized(),e*.782,r.choice(tons),1,.14)
                d.fut(m,q,.036,.014,BRUN,TRONC,4)
                toupet(d,q,u,r,tons,False)
            if k in (0,4) and i%2==0:brassee(f,t,e*.581,("daa35a","ffcea7","e9ba8b"),r,h=.56,nb=4)
    elif k==5:
        o.boule(-Y*.081,(.955,.332,.784),"526634",MOUSSE,9,4)
        brassee(f,Y*.119,.471,tons,r,nb=8,bas=True)
        for j in range(8):
            u=radial(j*2.399)
            p=u*r.uniform(.161,.628)+Y*.136
            t=p+Y*r.uniform(.124,.453)+u*.042
            o.fut(p,t,.031,.023,CREME,TRONC,6)
            a=r.uniform(.064,.161)
            o.fut(t-Y*.007,t+Y*a*.523,a,a*.529,("bd6544","edb567","d5934b")[j%3],FRUIT,8)
            disque(d,t-Y*.001,Y,a*.88,.013,SEL,GRÈS,8)
            for i in range(4):d.boule(t+radial(i*2.399)*a*.441+Y*a*.518,(.013,.018,.013),LIN,FRUIT,5,3)
            toupet(d,p-Y*.163,u,r,tons,False)
    else:
        for i in range(8):
            t=X*(i-3.5)*.546
            l=r.uniform(2.216,5.118)
            ps=[t-Z*.799+Y*.21,t,t+Z*.193-Y*.48,t+X*.261-Y*l*.561,t+Z*.173-Y*l]
            o.courbe(ps,[.052,.049,.043,.028,.012],LIERRE,TRONC,5)
            for j in range(15):
                q=ps[2+j//8].lerp(ps[3+j//8],(j%8)/8)
                v=(X*(-1)**j+Z*.271).normalized()
                feuille(d,q,v*.494-Y*.198,v.cross(Y)*.226,r.choice(tons))
                if j%2==1:brassee(f,q,.356,tons,r,nb=4)
    g.ajouter(BANQUE,o,c,f)
    g.ajouter(FINITION,d)


def pousse(g,k,p,a=0.,e=1.,limite=0):
    n=NOMS[k]
    g.pose(BANQUE,n,p,a,e,limite)
    g.pose(BANQUE,"Canop"+n,p,a,e,limite)
    g.pose(FINITION,"Proche"+n,p,a,e,72)


def versants(g,sol,i):
    r=Random(8803+i)
    x,z=plan.CENTRES[i]
    traces=[p for j in plan.SENTIERS[i] for p in sol.plan["voies"][j]
            if abs(p[0]-x)+abs(p[1]-z)<201.]
    r0={11:39.,19:60.,20:56.,27:71.,29:65.}[i]
    for j in range(37):
        a=j*tau/37.+r.uniform(-.041,.041)
        p=solnu(sol,i,(r0+r.uniform(-4.,2.))*cos(a), (r0+r.uniform(-3.,3.))*sin(a))
        if (i==11 and sin(a)>.366) or (i==29 and cos(a)<-.58) or min((x-p.x)**2+(z-p.z)**2 for x,z in traces)<134.:continue
        pousse(g,3+j%2,p,j*.741,r.uniform(.824,1.261))
        for t in range(4):
            q=p+radial(j+2.399*t)*r.uniform(1.184,3.572)
            q.y=sol.hauteur(q.x,q.z)
            pousse(g,5,q,t*.823,r.uniform(.716,1.362),133)


def palissade(l,a,b,couleur=JADE):
    positions=balustrade(l.o,l.c,list(parcours([a,b])),0.,pierre=GRÈGE,metal=couleur,main=OCRE,
                         hauteur=1.071,rythme=2.673,colonnes=False,bornes=False)
    if not hasattr(l,"angles"):l.angles=set()
    for p,_ in positions+[(b,None)]:
        repère=tuple(round(t,2) for t in p)
        if repère in l.angles:continue
        l.angles.add(repère)
        l.o.fut(p-Y*.081,p+Y*1.126,.119,.087,couleur,FER,8)
        disque(l.d,p+Y*1.162,Y,.147,.086,OR,LAITON,8)


def volée(l,pts,largeur,teinte=GRÈGE,bardage=NUIT,bas=None):
    v=gradins(l.o,l.c,[P(*q) for q in pts],largeur,teinte=teinte,socle=bardage,
              nez=LUNE,bas=bas,hauteur=.156,bord=.136)
    for s in (-1,1):
        balustrade(l.o,l.c,v,largeur*.5*s,pierre=teinte,metal=bardage,
                   main=BRUN,hauteur=1.053,rythme=2.647,colonnes=False)
    return v
