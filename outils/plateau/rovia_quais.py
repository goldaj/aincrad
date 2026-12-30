"""Les seize îlots et les quatre bras de Rovia. Mètres et orientation de 004-v1."""
from fabrique_blender import *
from rovia_palais import *
from rovia_ponts import paves, duc, cale, PAVES, BAS, IVOIRE_PONT, CENTRE, PLACE, RETRAIT

X_LIMITES=[(732,881),(891,1031),(1049,1189),(1199,1348)]
Z_LIMITES=[(-3228,-3079),(-3069,-2929),(-2911,-2771),(-2761,-2612)]


def digue(o,c,gauche,droite,haut,bas,h=3.,col=PAVES):
    """Assise en pierre sous la cote de navigation, dessus en bandes de grès."""
    w=droite-gauche
    l=bas-haut
    if w<.02 or l<.02: return
    q=point((gauche+droite)*.5,h,(haut+bas)*.5)
    c.bloc(q-Y*1.824,(w,3.648,l),PLINTHE)
    o.bloc(q-Y*1.869,(w,3.678,l),"b9b6a8",BLOC)
    paves(o,q,X,w,l,col,1.817)


def rebord(o,a,b,r):
    u=(b-a).normalized()
    v=u.cross(Y)
    d=(b-a).length
    t=(a+b)*.5
    axes=(u,Y,v)
    for h,l,w,teinte,mat in [(.114,.205,.474,"d4ccb9",GRÈS),(.238,.099,.232,PLINTHE,GRÈS),
                        (1.07,1.581,.187,"b6a498",BLOC),(1.967,.377,.266,"69736a",BLOC),
                        (2.577,1.16,.124,"706459",BLOC)]:
        o.bloc(t-Y*h+v*.028,(d,l,w),teinte,mat,axes)
    nb=max(1,int(d/1.76))
    for k in range(nb):
        p=a.lerp(b,(k+.5)/nb)
        o.bloc(p+v*.063-Y*.023,(d/nb-.013,.112,.419),r.choice(PIERRES),GRÈS,axes)
        if k%4==0:
            o.bloc(p+v*.086-Y*1.14,(.471,2.139,.249),"b7b3a5",GRÈS,axes)
        if k%5==1:
            p+=v*.187-Y*.569
            disque(o,p,v,.089,.147,FONTE,FER,10)
            anneau(o,p+v*.117-Y*.128,u,Y,.174,.031,FONTE,FER,12)


def galerie(g,index):
    """Loggia donnant de plain-pied sur le quai. Au-dessus, terrasse et baies."""
    o=g.lot("loggias","Arcade%d"%index,"Loggias",True)
    p=X*0.
    r=Random(471+index*10)
    cl=PIERRES[2+index%4]
    l=3.669
    h=3.128
    b=5.13
    ton=VOLETS[index]
    for i in range(4):
        q=p+X*(i-1.5)*l
        colonne(o,q,h,.242,cl,luxe=index%2==0)
        o.bloc(q+Y*(h-.021),(.943,.212,.928),cl,GRÈS)
        o.bloc(q+Y*(h+.341),(.659,.736,.656),cl,GRÈS)
        if i in (0,3):
            lanterne(o,q+Y*2.636+Z*.736,X,1.199)
            o.courbe([q+Y*3.085,q+Y*3.35+Z*.423,q+Y*3.24+Z*.723,q+Y*2.934+Z*.736],
                     .039,FONTE,FER,6)
    for j in (-1,0,1):
        q=p+X*j*l+Y*(h+.056)
        cintre(o,q,X,Z,l*.5-.234,1.453,.361,.673,cl,GRÈS,19,claveaux=True,cle=.046)
        cintre(o,q+Z*.01,X,Z,l*.5-.273,1.419,.071,.726,LIN,GRÈS,24)
        for k in range(16):
            def extrados(a):
                return q+X*(l*.5+.092)*cos(a)+Y*1.787*sin(a)
            a,b0=extrados(k*pi/16),extrados((k+1)*pi/16)
            for s in (-1,1):
                f=Z*s*.221
                o.face([a+f,b0+f,b0+f+Y*(b-b0.y),a+f+Y*(b-a.y)],cl,GRÈS)
        rosace(o,q+Y*1.721+Z*.471,X,Y,.184,JADE,ÉMAIL,8)
    for i in (-1,1):
        q=p+X*i*1.5*l-Y*.0
        for z in (-3.81,-7.411):
            colonne(o,q+Z*z,h,.222,cl,False)
        for z in (-1.906,-5.612):
            cintre(o,q+Z*z+Y*h,Z,X,1.697,1.516,.323,.592,cl,GRÈS,17)
    for h0,w,d,ep,teinte in [(4.816,11.67,8.361,.298,cl),(5.07,11.828,8.537,.193,LIN),
                             (5.217,11.741,8.443,.112,PLINTHE)]:
        o.bloc(p+Y*h0-Z*3.643,(w,ep,d),teinte,GRÈS)
    for i in range(12):
        o.bloc(p+Y*4.613-Z*3.619+X*(i-5.5)*.939,(.158,.213,7.644),NOIRCI,BOIS)
    if index in (0,1):
        o.bloc(Y*7.319-Z*3.6,(11.376,4.114,7.672),MURS[index],CHAUX)
        for j in [-2,-1,0,1,2]:
            q=p+X*j*2.094+Y*6.112+Z*.236
            lucarne(o,q,X,1.158,2.347,ton,r,1 if index==0 else 0,o)
            caisse_fleurs(o,q+Z*.359+Y*.113,X,FLEURS[(j+3)%5],r,9)
        for s in (-1,1):
            u=-Z*s
            for k in range(3):
                q=p+X*5.688*s+Z*(-1.-k*2.443)+Y*6.115
                lucarne(o,q,u,1.19,2.36,ton,r,1,o)
        toit(o,o,p+Y*9.382-Z*3.6,X,11.38,7.734,1.796,r,COUVERTS[index])
    else:
        for i in range(5): balconnet(o,o,p+Y*5.311-Z*.271+X*(i-2)*2.192,X,2.213,r,index)
        if index==2:
            for i in range(6):
                q=p+X*(i-2.5)*2.141+Z*.134+Y*5.242
                o.bloc(q+Y*1.483,(.181,3.038,.169),FONCE,BOIS)
                o.poutre(q+Y*2.712,q+Y*3.19-Z*5.573,.146,FONCE,BOIS)
            stores(o,p+Y*3.242-Z*4.92+Y*5.241,X,11.17,5.451,"cc9550",r,.652)
    g.ajouter("loggias",o)


def ilot(g,plan,i,j):
    cle="rovia_%d%d"%(i,j)
    o=g.lot(cle,"Quais%d%d"%(i,j))
    c=g.contact(cle,"Quais%d%d"%(i,j))
    r=Random(44351+i*2579+j*91)
    x1,x2=X_LIMITES[i]
    z1,z2=Z_LIMITES[j]
    # Interrompre les quatre angles à l'aplomb du bassin central.
    interieur=i in (1,2) and j in (1,2)
    if interieur:
        a,b=(x1,1004) if i==1 else (1076,x2)
        f,h=(1004,x2) if i==1 else (x1,1076)
        k,l=(z1,-2956) if j==1 else (-2884,z2)
        digue(o,c,a,b,z1,z2)
        digue(o,c,f,h,k,l)
        x=1004 if i==1 else 1076
        z=-2956 if j==1 else -2884
        x3=1031 if i==1 else 1049
        z3=-2929 if j==1 else -2911
        q=point(x,3.,z)
        rebord(o,q,point(x3,3.,z),r)
        rebord(o,point(x,3.,z3),q,r)
    elif i==1 and j==3:
        # Laisser le chenal et la fosse de mise à l'eau ouverts.
        for a,b,h,k in [(x1,947.,z1,z2),(979.,x2,z1,z2),(947.,979.,-2669.,z2),
                        (947.,960.7,z1,-2716.),(965.3,979.,z1,-2716.)]:
            digue(o,c,a,b,h,k)
        for x in (960.7,965.3):
            rebord(o,point(x,3.,z1),point(x,3.,-2716),r)
    else: digue(o,c,x1,x2,z1,z2)
    for s in (1,-1):
        x=x2 if s==1 else x1
        z=z2 if s==1 else z1
        fin_z=interieur and x in (1031,1049)
        fin_x=interieur and z in (-2929,-2911)
        a,b=(z1,-2956) if j==1 and fin_z else ((-2884,z2) if j==2 and fin_z else (z1,z2))
        aa,bb=point(x,3.,a),point(x,3.,b)
        rebord(o,aa,bb,r)
        a,b=(x1,1004) if i==1 and fin_x else ((1076,x2) if i==2 and fin_x else (x1,x2))
        if i==1 and j==3 and z==z1:
            rebord(o,point(a,3.,z),point(960.7,3.,z),r)
            a=965.3
        rebord(o,point(a,3.,z),point(b,3.,z),r)
    for indice,(motif,x,z,w,d,a) in enumerate(plan["batiments"]):
        if indice==159 or motif!="toit" or x<x1 or x>x2 or z<z1 or z>z2: continue
        q=point(x,3.,z)
        if (q-point((x1+x2)*.5,3.,(z1+z2)*.5)).dot(radial(a).cross(Y))<0.: a+=pi
        u=radial(a)
        v=u.cross(Y)
        k=(indice*7+r.randrange(2,7))%12
        if abs(x-1040.)<44.: k=r.choice([1,2,3,4,6,9,10,11])
        e=r.uniform(.933,1.111)
        g.pose("palazzi","Palazzo%d"%k,q,a,(w/11.,e,d/12.))
        g.pose("parures","Finition%d"%k,q,a,(w/11.,e,d/12.),142)
        h=3.17*e
        c.bloc(q+Y*h,(w+.161,h*2,d+.161),PLINTHE,BLOC,(u,Y,v))
        if r.random()<.444:
            g.pose("treilles","Glycine%d"%r.randrange(5),q-u*(w*.235)+v*(d*.5+.21)+Y*4.634*e,
                   a,r.uniform(.81,1.176),116)
        if r.random()<.553:
            for s in (-1.,1.):
                g.pose("treilles","Vasque%d"%r.randrange(5),q+u*s*w*.295+v*(d*.5+.318)+Y*.885*e,a,1.,97)
        if r.random()<.146:
            g.eclairer(q+v*(d*.5+.97)+Y*2.71,"ffd281",5.,1.13,.061)
    g.ajouter(cle,o,c)

def navire(g,o,c,p,n,modele,angle,r,nom=None):
    """Le dormant et la poupe forment un seul obstacle allongé."""
    u=radial(angle)
    v=u.cross(Y)
    g.pose("gondoles",modele,p,angle,1.,362)
    c.bloc(p+Y*.037+v*.266,(1.02,.76,4.031),IVOIRE_PONT,PLEIN,(u,Y,v))
    for t in (1.,-1.):
        q=p+v*1.791*t
        f=q+n*1.38+v*1.03*t
        g.pose("arches","Amarrage",f,angle,1.,317)
        c.fut(f-Y*.54,f+Y*1.68,.125,.125,BAS,PLEIN,7)
        cable(o,q+n*.362+Y*.411,f+Y*1.263,.39,.029,CORDAGE,11)
        if t==1. and r.random()<.473:
            o.fut(q+Y*.247,q+Y*1.263,.043,.039,NOIRCI,BOIS,7)
            lanterne(o,q+Y*1.422,u,.742,"fff2aa")
            g.eclairer(q+Y*1.482,"ffab62",3.9,.881,.28)


def commerces(g,plan):
    from rovia_negoces import COMBLES
    r=g.r
    cle="ripe"
    o=g.lot(cle,"GaleriesMarchandes")
    c=g.contact(cle,"GaleriesMarchandes")
    # Les arcades sont une extension des façades. Un passage libre demeure
    # entre les volets, l'accostage et les quatre colonnes du premier rang.
    for index,(motif,x,z,w,d,a) in enumerate(plan["batiments"]):
        if motif!="toit" or abs(x-1040.)>29. or z< -3197.: continue
        if abs(z+2920.)<44. or z> -2680: continue
        s=1 if x>1040 else -1
        u=Z*s
        v=-X*s
        angle=pi*.5*s
        if index not in (129,130,131,132,133,155,156,157,158,179,180,
                         203,224,225,226,228,229,251,252,253,254,255,276,279,280,303,304): continue
        p=point(1040.+s*11.286,3.,z)
        numero=3 if index in COMBLES else (index*3+1)%4
        profondeur=abs(x-1040.)-11.286-d*.5
        g.pose("loggias","Arcade%d"%numero,p,angle,(1.,1.,profondeur/7.666))
        for k in range(4):
            q=p+u*(k-1.5)*3.669
            c.fut(q,q+Y*3.189,.256,.256,LIN,PLEIN,8)
            if k in (0,3):
                q0=q-v*(profondeur*.5)
                c.fut(q0,q0+Y*3.127,.254,.254,LIN,PLEIN,8)
                if (index+k)%2==1:
                    g.pose("treilles","Glycine%d"%r.randrange(5),q+Y*5.237+v*.332,angle,r.uniform(.81,1.33),182)
        c.bloc(p-v*profondeur*.5+Y*4.932,(11.69,.728,profondeur+.741),"858585",PLEIN,(u,Y,v))
        if numero==0: g.eclairer(p-v*1.07+Y*3.031,"ffd58b",6.4,1.42,.197)
    # Quais publics de trente mètres. Laisser dégagée l'entrée de l'axe du nord.
    for s in (-1,1):
        for x in (1014.,1066.):
            a=point(x,3.,-2920.+s*308.)
            u=X*s
            v=Z*s
            cale(o,c,a-u*.522,u,True)
            for k in (-1.,1.):
                q=a+u*k*14.
                o.taille_douce(q-Y*.201,(.619,.471,.891),IVOIRE_PONT,GRÈS,coupe=.055)
                g.pose("arches","Lampadaire",q-v*.539,.0,1.141,268)
                c.fut(q-v*.539,q-v*.539+Y*3.52,.153,.104,BAS,PLEIN,8)
                g.eclairer(q-v*.539+Y*3.896,"ffe2a6",7.,1.63,.092)
            p=a+u*5.86+v*4.796-Y*2.
            navire(g,o,c,p,-v,"Ardoise",pi*.5*s,r)
    # Rampes à intervalles irréguliers sur les petits canaux et aux carrefours.
    for x,z,dir_x,dir_z in [(881,-3192,1,0),(891,-3111,-1,0),(1189,-3018,1,0),(1199,-3145,-1,0),
                            (1296,-3079,0,1),(1111,-3069,0,-1),(927,-3079,0,1),(771,-3069,0,-1),
                            (1031,-3180,1,0),(1049,-3113,-1,0),(1031,-3047,1,0),(1049,-2977,-1,0),
                            (1242,-2771,0,1),(830,-2761,0,-1),(881,-2694,1,0),(891,-2804,-1,0),
                            (1049,-2825,-1,0),(1031,-2701,1,0),(1199,-2664,-1,0),
                            (768,-2929,0,1),(949,-2911,0,-1),(1164,-2929,0,1),(1327,-2911,0,-1)]:
        v=point(dir_x,0.,dir_z)
        cale(o,c,point(x,3.,z),Y.cross(v))
    # Les amarrages ne sont pas dans l'axe des franchissements.
    for i,(z,s) in enumerate([(-3204,1),(-3185,-1),(-3176,-1),(-3147,1),(-3131,1),
                               (-3119,-1),(-3095,1),(-3043,1),(-3033,1),(-3029,-1),(-3014,-1),
                               (-3008,1),(-2984,-1),(-2867,1),(-2831,-1),(-2821,-1),(-2791,1),
                               (-2738,-1),(-2723,1),(-2711,1),(-2685,1),(-2656,-1),(-2642,1)]):
        p=point(1040+s*(6.587 if i!=1 else 5.2),1.,z)
        navire(g,o,c,p,X*s,["Ardoise","Cinabre","Nacre"][i%3],pi if i%2 else 0.,r)
    for i,(x,s) in enumerate([(748,1),(774,1),(824,-1),(849,1),(917,-1),(937,1),(985,-1),
                               (1092,1),(1136,-1),(1153,1),(1212,-1),(1248,-1),(1294,1),(1319,-1)]):
        navire(g,o,c,point(x,1.,-2920+s*6.663),Z*s,["Ardoise","Cinabre","Nacre"][(i+2)%3],pi*(.5 if s>0 else -.5),r)
    # La route forestière débute à l'est sur un ouvrage de bois.
    for s in (-1.,1.):
        q=point(1348.,3.,-2920.)+Z*s*8.01
        o.bloc(q+X*9.-Y*.184,(18.74,.35,4.083),FONCE,BOIS)
        for k in range(44):
            o.bloc(q+X*.42*(k+.5)-Y*.051,(.408,.101,4.287),r.choice(["97603c","a36f4a","875538"]),BOIS)
        c.bloc(q+X*9.-Y*.169,(18.66,.338,4.211),"acacac")
    # Le dernier tronçon sur l'eau relie l'axe aux deux quais de sortie.
    aile=point(1357.5,3.,-2920.)
    o.bloc(aile-Y*.219,(6.473,.429,15.82),CHENE,BOIS)
    c.bloc(aile-Y*.21,(6.52,.421,16.),CHENE,BOIS)
    for s in (1.,-1.):
        for k in (1,5,9):
            duc(o,aile+X*2.965*s+Z*k*.934,X,.79)
            duc(o,aile+X*2.965*s-Z*k*.934,X,.79)
    g.ajouter(cle,o,c)


def quais(sortie):
    g=Fabrique("Quais004","rovia",sortie)
    plan=json.loads((sortie/"jeu/monde/rovia.json").read_text(encoding="utf-8"))
    for index in range(4): galerie(g,index)
    for i in range(4):
        for j in range(4):
            ilot(g,plan,i,j)
    commerces(g,plan)
    g.finir(CENTRE,327.)
