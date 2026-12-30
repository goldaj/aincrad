"""Objets et ébénisteries propres aux trois pièces de l'aile orientale."""
from rovia_bureau import *

SAUGE="6d9777"
PRUNE="55344f"
INDIGO="263952"
CREME="ffe7b0"
MIEL="da873b"


def coffret(o,p,u,r,teinte=PRUNE):
    """Petit coffret bombé en lattes, serrure à entrée en goutte."""
    v=u.cross(Y)
    axes=equerre(u)
    o.taille_douce(p+Y*.143,(.618,.271,.377),teinte,BOIS,axes,coupe=.033)
    o.bloc(p+Y*.041,(.633,.041,.392),NOYER,BOIS,axes)
    for i in range(10):
        a,b=i*pi*.1,(i+1)*pi*.1
        q=p+Y*.267+v*(.194*cos(a))+Y*(.114*sin(a))
        t=p+Y*.267+v*(.194*cos(b))+Y*(.114*sin(b))
        ruban(o,q,t,u,.606,melange(teinte,r.uniform(.79,1.173)),BOIS)
        for k in (-1,1):
            o.face([q+u*.303*k,t+u*.303*k,p+Y*.264+u*.303*k],teinte,BOIS)
            o.poutre(q+u*.233*k,t+u*.233*k,.018,FER_DORE,LAITON,.031)
    for s in (-1,1):
        for j in (-1,1):
            a=p+u*.233*s+v*.193*j
            o.bloc(a+Y*.143,(.032,.256,.013),FER_DORE,LAITON,axes)
            disque(o,a+Y*.204,v,.014,.032,OR,LAITON,6)
    disque(o,p+v*.201+Y*.197,v,.067,.027,OR,LAITON,8)
    disque(o,p+v*.222+Y*.207,v,.012,.014,EBENE,BOIS,8)
    o.bloc(p+v*.226+Y*.184,(.012,.037,.008),EBENE,BOIS,axes)


def herbier(o,p,u,w,h,k,r):
    """Planche sur panneau à fond bleu. Inflorescence ou voûte étoilée."""
    v=u.cross(Y)
    axes=equerre(u)
    ton=("31554c","283c5a","734152")[k%3]
    for bord,d,t,mat in [(.216,.0,EBENE,BOIS),(.168,.038,FER_DORE,LAITON),
                          (.101,.079,NOYER,BOIS),(.034,.091,OR,LAITON),(.0,.109,ton,ÉTOFFE)]:
        o.taille_douce(p+v*d,(w+bord,h+bord,.046),t,mat,axes,coupe=.017)
    e=min(w,h)
    f=p+v*.142
    if k==1:
        for i in range(47):
            q=f+u*r.uniform(-w*.455,w*.455)+Y*r.uniform(-h*.451,h*.451)
            disque(o,q,v,r.uniform(.0028,.0086)*e,.011,CREME,LAITON,6)
        for rayon in (.197,.338,.412):anneau(o,f+v*.014,u,Y,e*rayon,.008,FER_DORE,LAITON,36)
        for j in range(9):
            a=j*.697
            t=u*cos(a)+Y*sin(a)
            b=-u*sin(a)+Y*cos(a)
            q=f+v*.024+t*.335*e
            disque(o,q,v,.026*e,.016,MIEL if j%2 else CREME,LAITON,12)
            disque(o,q+v*.011+b*(.013*e),v,.021*e,.015,INDIGO,ÉTOFFE,12)
            o.poutre(f+v*.022+t*.172*e,q,.009,OR,LAITON)
        rosace(o,f+v*.034,u,Y,e*.186,CREME,ÉTOFFE,18)
    else:
        for j in range(3):
            s=j-1
            q=f-Y*h*.427+u*s*w*.058+v*.013*j
            cible=f+Y*h*(.334-abs(s)*.199)+v*.013*j+u*w*.264*s
            o.courbe([q,q+Y*h*.182,cible-Y*h*.14-u*w*.049*s,cible],.012,OR,LAITON,5)
            for i in range(6):
                a=q.lerp(cible,.182+i*.109)-u*w*.042*s
                b=(u*(-1.)**i+Y*r.uniform(.407,1.438)).normalized()
                feuille_dor(o,a,v.cross(b),b,e*.173,e*.041,SAUGE if i%2 else "b5cc90",ÉTOFFE)
            rosace(o,cible+v*.026,u,Y,e*(.102 if s else .138),r.choice([CREME,"ebad8f","eac689"]),ÉTOFFE,9)
            disque(o,cible+v*.039,v,.022*e,.018,MIEL,LAITON,9)
    for sx in (-1,1):
        for sy in (-1,1):
            a=f+u*sx*(w*.449)+Y*sy*h*.441
            rosace(o,a,u,Y,.031*e,FER_DORE,LAITON,6)


def harpe(o,c,p,u):
    """Une harpe de chambre et ses chevilles s'appuient sur le même patin."""
    v=u.cross(Y)
    axes=equerre(u)
    q=p+u*.362+Y*.186
    s=p-u*.516+Y*1.854
    h=p+u*.411+Y*2.087
    o.taille_douce(p+u*.277+Y*.082,(.747,.165,.564),NOYER,BOIS,axes,coupe=.04)
    o.fut(q,h,.061,.079,CERISE,BOIS,13)
    for y in (.022,.106,.167,1.651,1.736,1.79,1.933):
        disque(o,q.lerp(h,y/1.912),Y,.097,.043,FER_DORE,LAITON,10)
    o.fut(q,s,.228,.088,AMBRE,BOIS,10)
    o.poutre(q+v*.192,s+v*.078,.041,OR,LAITON)
    cou=[]
    for i in range(24):
        t=i/23.
        a=h.lerp(s,t)-Y*(.132*sin(t*tau*.994)+.047*cos(tau*t))
        cou.append(a)
        if i in (0,23):continue
        b=q.lerp(s,(.411-(a-p).dot(u))/.927)
        b.x,b.z=a.x,a.z
        o.fut(a,b,.006,.003,CREME if i%4 else MOYEU,LAITON,4)
        disque(o,a,v,.019,.212,FER_DORE,LAITON,7)
    for i in range(23):o.poutre(cou[i],cou[i+1],.091,CERISE,BOIS,.134)
    o.boule(h+Y*.083,(.107,.11,.105),FER_DORE,LAITON,9,6)
    o.courbe([a-v*.064+Y*.047 for a in cou],.013,OR,LAITON,6)
    o.courbe([a+v*.064+Y*.047 for a in cou],.013,OR,LAITON,6)
    c.bloc(p+Y*1.087,(1.111,2.179,.547),AMBRE,PLEIN,axes)
    t=p+v*1.081-u*.096
    meuble(o,c,t,u,.791,.499,.486,CERISE,tablette=False)
    o.taille_douce(t+Y*.556,(.786,.131,.513),LAPIS,ÉTOFFE,axes,coupe=.04)


def boiseries_chambre(g,o,c,p,ton,orient,r):
    """Le mur mitoyen et les embrasures se lisent sur les quatre côtés du lit."""
    u=-Z*orient
    v=X*orient
    # Une cimaise continue révèle le gabarit des chambres depuis le seuil.
    for s in (-1,1):
        a=p(s*4.59,-25.695)
        for h,ep,d,col,mat in [(.109,.201,.172,NOYER,BOIS),(.226,.038,.193,OR,LAITON),
                              (3.712,.071,.241,FER_DORE,LAITON),(3.835,.203,.278,NOYER,BOIS),
                              (3.948,.053,.359,OR,LAITON)]:
            o.bloc(a+Y*h,(d,ep,23.684),col,mat)
        if s!=orient:
            panneaux(o,a,Z*s,23.596,.0)
            for i,z in enumerate((-16.197,-19.831,-30.763,-34.909)):
                f=p(s*4.511,z,2.447)
                herbier(o,f,Z*s,1.411 if i%2 else 1.862,1.453,(i+orient)%3,r)
            for z in (-22.127,-28.631,-32.894):
                b=p(s*4.451,z)
                veilleuse(g,o,b+Y*2.546,Z*s,.847)
                for k in (-1,1):
                    o.bloc(b+Z*k*.391+Y*2.511,(.055,2.287,.039),FER_DORE,LAITON)
        else:
            for z,w in [(-20.037,12.411),(-34.312,6.011)]:
                panneaux(o,p(s*4.618,z),Z*s,w,.0)
            for z in (-16.071,-23.267,-34.418):
                b=p(s*4.487,z)
                veilleuse(g,o,b+Y*2.566,Z*s,.878)
            herbier(o,p(s*4.543,-35.943,2.51),Z*s,1.514,1.513,int(s==1),r)
            # Une banquette à coussins devant la fenêtre.
            b=p(s*3.897,-28.717)
            meuble(o,c,b,Z*s,3.519,.822,.384,CERISE)
            for k in range(3):
                o.taille_douce(b+Z*(k-1)*1.153+Y*.464,(.898,.141,1.132),
                               ton if k%2 else SAUGE,ÉTOFFE,coupe=.047)
            coffret(o,b+Y*.535-Z*1.249,Z*s,r)
            poterie(g,c,b+Z*2.354,.0,r,1.096,2 if s>0 else 0)
    # Les deux intérieurs restent reconnaissables sans compter les portes.
    b=p(-3.43*orient,-19.11)
    marqueterie(o,b,.138,1.661,16,[SAUGE,ton],FER_DORE,2)
    if orient<0:
        harpe(o,c,b,u)
        e=p(-3.812*orient,-30.647)
        meuble(o,c,e,u,1.592,.893,.732,CERISE)
        livre_ouvert(o,e+Y*.741,u,r,.891)
        poterie(g,c,e+u*.635+Y*.735,.0,r,.412,1)
    else:
        f=b+v*.214
        meuble(o,c,f,u,3.106,1.012,.824,AMBRE,tablette=False)
        chaise(o,c,f+v*1.134+u*.769,-u,ton,True)
        instrument(o,f-u*.774+Y*.827,u,1.143)
        livre_ouvert(o,f+u*.546+Y*.833,u,r,1.007)
        coffret(o,f+u*1.182+Y*.827,u,r)
        poterie(g,c,p(-3.62*orient,-30.543),.0,r,1.249,1)
    for i in (-1,1):
        a=p(i*2.738,-13.951)
        panneaux(o,a,-X,2.974,.0)
        if i==orient:
            herbier(o,a+Y*2.542,-X,1.791,1.628,0 if i<0 else 1,r)
        else:
            veilleuse(g,o,a+Y*2.661,-X,.749)
        a=p(i*3.641,-33.276)
        poterie(g,c,a,.0,r,1.303,3 if i>0 else 1)
    # Petit tapis quadrillé au pied des tours de lit et broderie centrale.
    q=p(0.,-34.139)
    tapis(o,q,X,6.201,5.044,ton,True)
    marqueterie(o,p(.0,-30.139),.031,.768,17,[CREME,SAUGE,ton],FER_DORE,2)
    for i in range(16):
        d=radial(tau*i/16.)
        a=p(.0,-30.139)+d*1.678+Y*.041
        rosace(o,a,Y.cross(d),d,.214,FER_DORE,ÉTOFFE,8)


def commode_du_salon(g,o,c,p,r):
    # Le mobilier bas sur le mur de retour ne gêne ni la porte du palier
    # ni la circulation entre les deux chambres et les quatre baies.
    q=p(60.917,10.471)
    panneaux(o,q,-X,10.948,.0)
    for i in range(3):
        a=q+X*3.483*(i-1)-Z*.115
        herbier(o,a+Y*2.516,-X,2.187,1.742,i,r)
    for i in (-1,1):
        veilleuse(g,o,q+X*1.734*i+Y*2.744-Z*.14,-X,.833)
        poterie(g,c,q+X*4.653*i-Z*.947,.0,r,1.298,1 if i<0 else 2)
    t=q-Z*.936
    meuble(o,c,t,-X,5.598,1.124,.858,NOYER)
    for s in (-1,1):
        a=t+X*s*2.166
        coffret(o,a+Y*.864,-X,r,PRUNE if s<0 else NOYER)
        for j in range(3):
            p0=a-X*s*1.013+Y*(.891+.076*j)
            o.taille_douce(p0,(.611,.073,.472),r.choice(VEAU),BOIS,coupe=.012)
            o.bloc(p0-Z*.014,(.578,.039,.461),PAPIER,ÉTOFFE)
    poterie(g,c,t+Y*.866,.0,r,.845,2)
    a=p(49.753,10.487)
    panneaux(o,a,-X,4.658,.0)
    herbier(o,a+Y*2.513,-X,2.818,1.63,0,r)
    t=p(50.303,8.261)
    marqueterie(o,t,.031,1.694,19,[CELADON,PRUNE],FER_DORE,2)
    harpe(o,c,t,-X)
    # Petits carreaux d'or sur les bords sous les pieds des baies.
    for i in range(15):
        a=p(65.428,8.69-i*1.431,.013)
        for k in (-1,1):
            o.bloc(a+X*.137*k,(.043,.014,1.429),FER_DORE,LAITON)
        o.face([a+Z*.247,a+X*.122,a-Z*.247,a-X*.122],LAPIS,ÉMAIL)
    for i in (-1,1):
        a=p(53.872+.17*i,2.297)
        o.bloc(a+Y*.013,(.039,.016,13.667),FER_DORE,LAITON)


def haut_du_perron(g,o,c,p,s,hauteur,r):
    # La retombée au-dessus de la porte marque le palier d'arrivée.
    u=X
    for i in (-1,1):
        t=p+X*i*2.728+Z*.252
        veilleuse(g,o,t+Y*2.711,u,.877)
        if s<0:
            colonne(o,t+X*.816*i,hauteur-.133,.203,NACRE,True)
        q=p+X*i*2.109+Y*3.741+Z*.216
        o.poutre(q,q+Y*.307,.127,NOYER,BOIS)
        o.boule(q+Y*.414,(.107,.194,.11),FER_DORE,LAITON,10,7)
    if s<0:
        herbier(o,p+Y*6.278+Z*.276,X,4.862,3.103,0,r)
    for dx in ((-4.33,4.217),(7.178,10.163)):
        a=p+X*dx[0]*s+Z*.232
        panneaux(o,a,X,dx[1],.0)
    for i in (-1,1):
        q=p+X*(3.032*s+i*9.614)+Z*15.846
        q.y=REZ_AILE
        u=Z*i
        herbier(o,q+Y*3.117,u,2.577,2.622,0 if i<0 else 1,r)
        if s>0:herbier(o,q+Y*11.487,u,2.577,2.622,2 if i<0 else 1,r)
