"""E00190 Maison des pas sûrs — foyer d'aventuriers en exercice, non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos,sqrt,exp,atan2
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from maillage import BOIS,GRÈS,BLOC,CHAUX,ROC,FEU,FER,LAITON,ÉTOFFE,ÉMAIL,PATE,FRUIT,VITRE,melange,rgb
KEY="e00190";ID=100190;SCENE="E00190";NOM="Maison des pas sûrs"
W,D=19.588978218,11.096275532;H,H2=4.648769887,3.586622264
ANCHOR=(3179.473732300,1292.325823364);NORMAL=(-.325568143,.945518580)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
A,B,ZA,E=-5.50,5.50,-9.01,.92
IV="d4cabc";MIEL="bcb08b";NOYER="5c574e";AZUR="94a4ad";BLEU="48586b";CUIVRE="a48b56";OCRE="bbaa78";LIN="ded7be";FERNOIR="45494d";PIERRES=("b7b1a3","abaeae","a29f98","b8b9b3","9eadae")
PLANCHES=("b3a17e","ac9f85","bdb08f","bca985","b2a589");DALLES=("a1a8ad","afb2ad","b5b1a9","a7acab","b8b9b5")
def mix(a,b,q):return tuple(x*(1-q)+y*q for x,y in zip(rgb(a),rgb(b)))
class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:super().verifier()
        finally:self.plan["id"]=ID

def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f3dfb1",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)
def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/4.031
    u=-span*((i+.5)/nb-.5);w=min(1.37*(sx if cote%2==0 else sz),span/nb*.426)
    typ="clos" if (i+2*4+cote*5+n*3)%11==3 else "journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",BLEU if n==0 else NOYER)
def recipient(m,x,y,z,prof,ton,mat=ÉMAIL,n=44):
    rows=[[(x+r*cos(tau*k/n),y+yy,z+r*sin(tau*k/n))for k in range(n)]for yy,r in prof]
    normals=[]
    for i,(yy,r) in enumerate(prof):
        a,b=prof[max(0,i-1)],prof[min(len(prof)-1,i+1)];dy=b[0]-a[0];dr=b[1]-a[1];l=sqrt(dy*dy+dr*dr) or 1
        normals.append([(dy*cos(tau*k/n)/l,-dr/l,dy*sin(tau*k/n)/l)for k in range(n)])
    for i,(a,b)in enumerate(zip(rows,rows[1:])):
        for k in range(n):
            j=(k+1)%n;ps=[a[k],b[k],b[j],a[j]];ns=[normals[i][k],normals[i+1][k],normals[i+1][j],normals[i][j]]
            m.face(ps,melange(ton,.91+.048*sin(i*.36)),mat,normales=ns)
    m.face(rows[0],melange(ton,.8),mat);m.face(rows[-1][::-1],melange(ton,.84),mat)

def coussin(m,x,y,z,w,l,h,tone):
    N,M=40,20
    def p(t,a):
        r=max(0.,sin(t));c,si=cos(a),sin(a);u=w*.5*(1 if c>=0 else -1)*abs(c)**.63*r**.75
        v=l*.5*(1 if si>=0 else -1)*abs(si)**.65*r**.73
        return x+u,y+h*.5*cos(t)*(1-.13*cos(3*a)*r**2)+.007*sin(a*5)*r,z+v
    def data(t,a):
        q=p(t,a);eps=.0005
        a1,a2=p(t,a-eps),p(t,a+eps);b1,b2=p(max(0,t-eps),a),p(min(pi,t+eps),a)
        u=tuple(a2[i]-a1[i]for i in range(3));v=tuple(b2[i]-b1[i]for i in range(3));N0=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l2=sqrt(sum(c*c for c in N0))
        return q,tuple(c/l2 for c in N0)if l2>1e-10 else (0,1 if t<pi/2 else -1,0),(a/tau,t/pi*.6)
    rings=[[data(pi*j/M,tau*k/N)for k in range(N)]for j in range(1,M)]
    def face(ps,col):
        m.face([q[0]for q in ps],col,ÉTOFFE,normales=[q[1]for q in ps],uv=[q[2]for q in ps])
    for i,(r,s)in enumerate(zip(rings,rings[1:])):
        for k in range(N):j=(k+1)%N;face([r[k],r[j],s[j],s[k]],melange(tone,.84 if i==M//2-2 else .97+.024*sin(i)))
    for k in range(N):
        j=(k+1)%N;face([data(0,tau*(k+.5)/N),rings[0][j],rings[0][k]],tone);face([data(pi,tau*(k+.5)/N),rings[-1][k],rings[-1][j]],melange(tone,.84))



def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H)):
        ht=H if n==0 else H2
        for c in range(4):
            span=W if c%2==0 else D;nb=(5,2,4,2)[c]
            baies=[fenetre(n,c,i,span,nb)for i in range(nb)if not(c==0 and n==0 and i==2)]
            if c==0 and n==0:baies.append(huis(0,2.660522282,3.162224517,ferme=True,modele="PasSurs",couleur=BLEU))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[c]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IV,bois=BLEU if n==0 else NOYER,lambris=.98 if n==0 else .78,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=PLANCHES)
    sol(d,0,X1,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.69,.55))
    for x0,x1,z0,z1 in ((X0,X1,ZA+E,Z0),(X0,A,ZA-E,ZA+E),(B,X1,ZA-E,ZA+E),(X0,X1,Z1,ZA-E)):
        sol(d,x0,x1,z0,z1,y=H,teintes=PLANCHES)
    m=d.lot("GardePasSurs","Charpente")
    for z in (ZA-E,ZA+E):
        with m.repere((A+B)/2,H,z):garde(m,B-A,haut=1.02,barre=NOYER,ornes=True)
        d.bloc(((A+B)/2,H+.49,z),(B-A,.96,.095),plan=False)
    with m.repere(A,H,ZA,pi/2):garde(m,2*E-.22,haut=1.02,barre=NOYER,ornes=True)
    d.bloc((A,H+.49,ZA),(.10,.96,2*E),plan=False)
    escalier(d,A,B,ZA,1.70,H,n=25,ouvert=False,retour=None,couleur=BLEU)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=2.02,aisseliers=True)
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.88,aisseliers=False)
    mur(d,0,-2.16,4.0,H2-.20,y=H,a=pi/2,cloison=True,ep=.18,bois=NOYER,lambris=.82,baies=[huis(.13,1.56,2.35,modele="ChambresPasSurs")])
    m=d.lot("FrisePaliersPasSurs","Ornement")
    for i in range(6):
        x=A+.92+i*1.77;yy=.31+.23*i
        with m.repere(x,yy,ZA+.947):
            m.taille_douce((0,0,0),(.72,.42,.040),NOYER,BOIS,coupe=.019)
            m.bloc((0,0,.025),(.62,.34,.014),AZUR,BOIS)
            m.courbe([(-.22,-.12,.039),(-.08,.06,.039),(.04,-.04,.039),(.22,.15,.039)],.009,LIN,BOIS,8)

def mat_training(d,x,z,y,w,l,v):
    # Woven broad exercise mat, rounded corners and genuinely raised edges with stitched lines.
    m=d.lot("TapisPasSurs","Textiles")
    with m.repere(x,y+.008,z):
        N,M=28,34;rows=[]
        for j in range(M+1):
            t=2*j/M-1
            row=[]
            for i in range(N+1):
                u=2*i/N-1
                rx=u*w*.5*(1-.043*abs(t)**10);rz=t*l*.5*(1-.043*abs(u)**10)
                yy=.011+.008*abs(u)**8+.008*abs(t)**8+.003*sin(u*13+t*17)
                row.append((rx,yy,rz))
            rows.append(row)
        for j in range(M):
            for i in range(N):
                q=[rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]]
                col=mix(BLEU if not v else AZUR,LIN,.59 if j in (2,3,M-4,M-3) or i in (2,N-3) else .075*sin(i*.36+j*.57)**2)
                m.face(q,col,ÉTOFFE,uv=[(a[0]/.75,a[2]/.75)for a in q])
        for edge in (rows[0],rows[-1],[r[0]for r in rows],[r[-1]for r in rows]):
            m.courbe(edge,.012,NOYER,ÉTOFFE,8)
        # Repeated woven edge accents; not game instructions, no text.
        for j in range(8):
            zz=-l*.39+j*l*.78/7
            for u in (-w*.40,w*.40):m.poutre((u-.031,.025,zz),(u+.031,.025,zz),.007,OCRE,ÉTOFFE)

def beam_equilibre(d,x,z,y,a):
    # Decorative balance beam with turned joinery, no training or real-world dimensions prescribed.
    m=d.lot("PoutreEquilibreOriginale","Mobilier")
    with place(d,m,x,z,y,3.67,.88,.54,a):
        for u in (-1.36,1.36):
            m.taille_douce((u,.11,0),(.33,.22,.85),NOYER,BOIS,coupe=.052)
            m.taille_douce((u,.25,0),(.23,.30,.32),MIEL,BOIS,coupe=.041)
            for s in (-1,1):
                m.poutre((u,.13,s*.29),(u,.37,s*.12),.10,NOYER,BOIS)
                m.boule((u,.24,s*.16),(.029,.031,.023),CUIVRE,FER,20,10)
        m.taille_douce((0,.405,0),(3.67,.209,.31),MIEL,BOIS,coupe=.048)
        # Scuffed rounded upper timber with inset tread texture from vertex color, not external decal.
        for u in (-1.63,-.82,0,.82,1.63):
            m.taille_douce((u,.517,0),(.09,.012,.22),NOYER,BOIS,coupe=.004)
        for i in range(13):
            u=-1.52+i*.25
            m.poutre((u,.513,-.10),(u+.09,.513,-.082),.003,melange(MIEL,.70),BOIS)
        for u in (-1.55,1.55):
            m.boule((u,.375,.159),(.024,.024,.016),FERNOIR,FER,20,10)

def training_plank(m,x,h,z,w,l,ton,seed):
    # End-grain reveal, bevel and shallow cross-tread flutes in the solid top.
    # No overlay strip or duplicated face: the colored grid is the surface.
    e=.012;bot=h-.13
    rings=[]
    for y,k in ((bot,e),(bot+e,0),(h-e,0),(h,e)):
        a=w/2-k;b=l/2-k
        rings.append([(x+a0*a,y,z+b0*b) for a0,b0 in ((-1,-1),(-1,1),(1,1),(1,-1))])
    m.face(rings[0][::-1],melange(ton,.70),BOIS)
    for i,(r,t) in enumerate(zip(rings,rings[1:])):
        for j in range(4):
            q=(j+1)%4
            m.face([r[j],r[q],t[q],t[j]],melange(ton,(.76,.88,.96)[i]*(.95+.025*j)),BOIS)
    ux=[-1+2*i/20 for i in range(21)]
    vz=[-1,-.82,-.61,-.53,-.44,-.20,0,.20,.44,.53,.61,.82,1]
    def pt(i,j):
        u,v=ux[i],vz[j]
        dip=.0045 if j in (3,9) else 0
        # The flute fades into the end bevel, exactly touching at grid boundary.
        return (x+u*(w/2-e),h-dip*min(1,(1-abs(u))*5),z+v*(l/2-e))
    for j in range(len(vz)-1):
        for i in range(len(ux)-1):
            # Longitudinal grain: correlated slender lines, broad wear in center.
            u=(ux[i]+ux[i+1])*.5;v=(vz[j]+vz[j+1])*.5
            q=.93+.045*sin(v*15+seed*2+.38*sin(u*6))+.032*sin(v*32+seed+u*.44)+.023*sin(u*11+seed)+.035*(1-u*u)
            if j in (2,3,8,9):q-=.045
            uv=[((ux[ii]+1)*w*1.5,(vz[jj]+1)*l*.8)for ii,jj in ((i,j),(i,j+1),(i+1,j+1),(i+1,j))]
            m.face([pt(i,j),pt(i,j+1),pt(i+1,j+1),pt(i+1,j)],melange(ton,q),BOIS,uv=uv)
def steps(d,x,z,y,a):
    # Three low, hand-joined solid timber step stools. Same envelopes and use.
    m=d.lot("PlotsExercicePasSurs","Mobilier")
    with place(d,m,x,z,y,2.31,.84,.53,a):
        palettes=(("8d7048","987b50","8a6b45"),("a08b65","a9946a","9a8058"),("7d6248","8d6b4d","806148"))
        for j,h in enumerate((.27,.39,.51)):
            u=(j-1)*.745
            for sign in (-1,1):
                m.taille_douce((u+sign*.265,.06,0),(.11,.12,.65),NOYER,BOIS,coupe=.019)
                # Pegged uprights and a structural cross rail, not a plastic riser.
                m.taille_douce((u+sign*.23,h*.46,0),(.13,h*.65,.56),("937c58","a39167","816849")[j],BOIS,coupe=.020)
                for zz in (-.17,.13):
                    m.fut((u+sign*.292,h*.49,zz),(u+sign*.302,h*.49,zz),.023,.020,NOYER,BOIS,12)
            for sign in (-1,1):
                m.poutre((u-.27,h*.46,sign*.292),(u+.27,h*.46,sign*.292),.072,NOYER,BOIS)
            # Widthwise boards, true small gaps and routed tread instead of white tape.
            widths=((.246,.258,.248),(.215,.311,.226),(.287,.210,.255))[j]
            edge=-.376
            for k,depth in enumerate(widths):
                training_plank(m,u,h,edge+depth/2,.65,depth,palettes[j][k],j*3+k)
                edge+=depth+.005

def weight_head(m,x,y,z,r,ton,v,sign):
    # Compact forged iron or carved faceted stone blocks, no polished cylinders.
    # Maximum support radius is unchanged; faceting changes silhouette, not placement.
    N=(8,12,8)[v]
    # Base and top include exact extrema; retain shelf contact at y-r.
    exponents=(.35,.88,.62)
    shape=exponents[v]
    mat=FER if v==0 else ROC
    tones=("706962","a49a87","837566")
    tone=tones[v]
    offsets=(-.055,-.044,.004,.044,.055)
    scales=((.68,.96,1.,.95,.68),(.62,.95,1.,.90,.73),(.73,.88,1.,.96,.79))[v]
    rows=[]
    for i,(xx,f) in enumerate(zip(offsets,scales)):
        out=[]
        for k in range(N):
            t=tau*k/N
            c,si=cos(t),sin(t)
            # Angular hand-dressed corners and unequal but bounded shoulders.
            fac=1-(.035,.09,.055)[v]*(sin(k*2.7+v*.8+i*.35)**2)
            if k in (0,N//2):fac=1
            yy=r*f*fac*(1 if c>=0 else -1)*abs(c)**shape
            zz=r*f*fac*(1 if si>=0 else -1)*abs(si)**shape
            out.append((x+xx,y+yy,z+zz))
        rows.append(out)
    m.face(rows[0][::-1],melange(tone,.78),mat)
    m.face(rows[-1],melange(tone,.82),mat)
    for j,(aa,bb) in enumerate(zip(rows,rows[1:])):
        for k in range(N):
            q=(k+1)%N
            col=melange(tone,.84+.19*(.5+.5*sin(k*2.1+j*.9+v*1.2))+(0.07 if j in (1,2) else -.02))
            m.face([aa[k],aa[q],bb[q],bb[k]],col,mat)

def weight(m,x,y,z,r,ton,v):
    # Decor: sculpted stone/forged iron hand weight with dark oiled wood and flax grip.
    for sign in (-1,1):
        cx=x+sign*.17
        weight_head(m,cx,y,z,r,ton,v,sign)
        # Shaft shoulder seated in the inner head; dark wrought ferrule at joint.
        m.fut((x+sign*.075,y,z),(x+sign*.142,y,z),.039,.050,"6f5438",BOIS,24)
        m.fut((x+sign*.104,y,z),(x+sign*.119,y,z),.049,.048,"504c44",FER,24)
    m.fut((x-.095,y,z),(x+.095,y,z),.035,.035,"775638",BOIS,26)
    # Three visibly different bindings: short central leathered flax, two
    # shoulder lashings over exposed wood, and a coarse longer hemp wrap.
    # Each fiber is continuous and lies into its wooden core.
    spans=(((-.040,.040,3.0),),((-.081,-.037,2.0),(.037,.081,2.0)),((-.073,.073,5.5),))[v]
    for k,(lo,hi,turns) in enumerate(spans):
        n=round(turns*25);pts=[]
        for i in range(n+1):
            t=i/n;ang=tau*turns*t+.7*k
            rad=.0365+.0009*sin(ang*1.5+v)
            pts.append((x+lo+(hi-lo)*t,y+rad*cos(ang),z+rad*sin(ang)))
        m.courbe(pts,.0048,("947a58","b39b74","897353")[v],ÉTOFFE,8)

def sac_leste(m,x,y,z,w,l,h,tone):
    # Weighted sack shaped from a superellipse, seam, folded mouth and tether.
    n=48;M=24
    def pos(t,a):
        r=max(0.,sin(t))**.67;c,si=cos(a),sin(a);amp=r*(1+.035*sin(5*a+2*t))
        return x+w*.5*(1 if c>0 else -1)*abs(c)**.75*amp,y+h*.5*cos(t),z+l*.5*(1 if si>0 else -1)*abs(si)**.75*amp
    def normal(t,a):
        eps=.0005;u0,u1=pos(t,a-eps),pos(t,a+eps);v0,v1=pos(max(0,t-eps),a),pos(min(pi,t+eps),a)
        u=tuple(u1[i]-u0[i]for i in range(3));v=tuple(v1[i]-v0[i]for i in range(3))
        q=u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0];ll=sqrt(sum(c*c for c in q))
        return tuple(c/ll for c in q) if ll>1e-10 else (0,1 if t<pi/2 else -1,0)
    rows=[[pos(pi*j/M,tau*k/n)for k in range(n)]for j in range(1,M)]
    for j,(aa,bb) in enumerate(zip(rows,rows[1:]),1):
        for k in range(n):
            q=(k+1)%n;t0,t1=pi*j/M,pi*(j+1)/M;a0,a1=tau*k/n,tau*(k+1)/n
            m.face([aa[k],aa[q],bb[q],bb[k]],melange(tone,.82+.16*sin(pi*j/M)+.036*sin(k*.49+j*.38)),ÉTOFFE,normales=[normal(t0,a0),normal(t0,a1),normal(t1,a1),normal(t1,a0)],uv=[(k/n,j/M),((k+1)/n,j/M),((k+1)/n,(j+1)/M),(k/n,(j+1)/M)])
    for k in range(n):
        q=(k+1)%n;a0,a1=tau*k/n,tau*(k+1)/n
        m.face([(x,y+h*.5,z),rows[0][q],rows[0][k]],tone,ÉTOFFE,normales=[(0,1,0),normal(pi/M,a1),normal(pi/M,a0)])
        m.face([(x,y-h*.5,z),rows[-1][k],rows[-1][q]],melange(tone,.80),ÉTOFFE,normales=[(0,-1,0),normal(pi*(M-1)/M,a0),normal(pi*(M-1)/M,a1)])
    m.courbe([rows[j][n//4]for j in range(M-1)],.006,LIN,ÉTOFFE,8)
    m.courbe([(x-.14*w,y+h*.43,z),(x-.10*w,y+h*.55,z),(x+.1*w,y+h*.55,z),(x+.14*w,y+h*.43,z)],.018,NOYER,ÉTOFFE,10)

def rack_weights(d,x,z,y,a):
    m=d.lot("RatelierPoidsPasSurs","Mobilier")
    with place(d,m,x,z,y,2.70,.83,1.93,a):
        for u in (-1.23,1.23):
            m.taille_douce((u,.94,0),(.19,1.88,.75),NOYER,BOIS,coupe=.044)
            m.taille_douce((u,.08,0),(.27,.16,.82),MIEL,BOIS,coupe=.034)
        for yy in (.24,.92,1.60):
            m.taille_douce((0,yy,0),(2.47,.15,.70),MIEL,BOIS,coupe=.038)
            m.taille_douce((0,yy+.065,.36),(2.47,.052,.045),BLEU,BOIS,coupe=.012)
        for j,r in enumerate((.105,.13,.157)):
            weight(m,(j-1)*.78,.995+r,0,r,("a3a6a4","93989c","9a9690")[j],j)
        for j,(w,h,ton) in enumerate(((.68,.46,"a89e86"),(.58,.42,"8e9ba8"),(.45,.37,"b6ab8e"))):
            sac_leste(m,(j-1)*.78,.315+h*.5,0,w,.57,h,ton)
        for i in range(3):
            cx=(i-1)*.74
            m.taille_douce((cx,1.704,0),(.55,.054,.45),("b6ae98","9faab0","bdb79f")[i],ÉTOFFE,coupe=.024)
            for t in (-.10,.10):m.courbe([(cx-.24,1.713,t),(cx,1.737,t+.015),(cx+.24,1.714,t)],.005,LIN,ÉTOFFE,8)

def rack_towel(d,x,z,y,a):
    m=d.lot("PorteLingePasSurs","Mobilier")
    with place(d,m,x,z,y,1.75,.65,1.85,a):
        for u in (-.72,.72):
            m.taille_douce((u,.92,-.10),(.15,1.84,.14),NOYER,BOIS,coupe=.032)
            m.taille_douce((u,.085,0),(.23,.17,.63),MIEL,BOIS,coupe=.032)
        for yy in (.80,1.43):m.poutre((-.72,yy,.045),(.72,yy,.045),.065,MIEL,BOIS)
        # Towels drape both sides of horizontal bar; fold volume and selvedge.
        for i,(cx,w,col) in enumerate(((-.39,.46,LIN),(.30,.49,"98a8ad"))):
            N,M=28,28;rows=[]
            for j in range(M+1):
                t=j/M;q=max(0.,min(1.,(t-.22)/.56));theta=-pi*.5+pi*q
                contact=.0325/max(abs(cos(theta)),abs(sin(theta)))+.002
                tail=max(0.,(abs(t-.5)-.28)/.22)
                row=[]
                for k in range(N+1):
                    u=2*k/N-1;xx=cx+w*.5*u
                    z0=.045+contact*sin(theta)+.017*cos(u*12+t*7)*tail
                    yy=1.43+contact*cos(theta)-.46*tail
                    row.append((xx,yy+.008*sin(u*14)*tail,z0))
                rows.append(row)
            for j in range(M):
                for k in range(N):
                    q=[rows[j][k],rows[j+1][k],rows[j+1][k+1],rows[j][k+1]]
                    m.face(q,mix(col,BLEU,.45 if j in (1,2,M-3,M-2) or k in (1,N-2) else .045*sin(k*.45+j*.45)**2),ÉTOFFE,uv=[(q[0][0]/.65,j/M),(q[1][0]/.65,(j+1)/M),(q[2][0]/.65,(j+1)/M),(q[3][0]/.65,j/M)])
        m.taille_douce((0,.19,.02),(1.60,.14,.53),BLEU,BOIS,coupe=.033)


def bassin(d,x,z,y,a):
    m=d.lot("MeubleEauPasSurs","Mobilier")
    with place(d,m,x,z,y,2.13,.91,1.42,a):
        # Water jug and actual hollow basin sit on grooved stone counter.
        for u in (-.90,.90):
            for t in (-.30,.30):m.taille_douce((u,.32,t),(.14,.64,.15),NOYER,BOIS,coupe=.030)
        m.taille_douce((0,.63,0),(2.09,.22,.85),BLEU,BOIS,coupe=.044)
        for u in (-.65,0,.65):
            m.taille_douce((u,.63,.443),(.51,.15,.045),MIEL,BOIS,coupe=.018)
            m.boule((u,.63,.471),(.027,.027,.02),CUIVRE,LAITON,20,10)
        m.taille_douce((0,.80,0),(2.13,.16,.91),"b4b8b2",GRÈS,coupe=.038)
        recipient(m,-.30,.883,.03,[(0,.16),(.025,.25),(.115,.36),(.19,.42),(.21,.41),(.20,.38),(.14,.321),(.043,.20),(.035,.035)],"b3b0a0",ÉMAIL,54)
        recipient(m,.62,.883,-.14,[(0,.076),(.028,.127),(.135,.20),(.36,.178),(.49,.088),(.515,.091),(.524,.077),(.505,.059),(.37,.151),(.133,.178),(.055,.014)],"7b919b",ÉMAIL,52)
        m.courbe([(.78,1.07,-.14),(.87,1.13,-.14),(.91,1.27,-.14),(.74,1.35,-.14),(.72,1.37,-.14)],.021,"7b919b",ÉMAIL,14)
        # Stack folded towel and soap token near the remaining bowl edge.
        for i in range(3):
            m.taille_douce((-.82,.92+i*.043,-.19+.005*i),(.30-.01*i,.045,.36-.009*i),("9faeb0","c9c7b5","c1cdbf")[i],ÉTOFFE,coupe=.022)
        m.taille_douce((.48,.91,.29),(.26,.061,.17),MIEL,BOIS,coupe=.033)
        m.taille_douce((.48,.958,.29),(.15,.06,.10),"cfc3a2",ÉMAIL,coupe=.025)

def banc_repos(d,x,z,y,a,v):
    m=d.lot("BancReposPasSurs","Mobilier")
    w,l=(2.65,.71) if v==0 else (1.66,.68)
    hh=.90 if v==0 else .69
    with place(d,m,x,z,y,w,l,hh,a):
        for u in (-w*.397,w*.397):
            for t in (-l*.31,l*.31):
                m.taille_douce((u,.235,t),(.15,.47,.14),NOYER,BOIS,coupe=.030)
        for t in (-l*.32,l*.32):m.taille_douce((0,.27,t),(w-.17,.13,.115),BLEU,BOIS,coupe=.024)
        m.taille_douce((0,.54,0),(w,.14,l),MIEL,BOIS,coupe=.049)
        if v==0:
            for u in (-w*.397,w*.397):m.taille_douce((u,.69,-l*.34),(.13,.41,.13),NOYER,BOIS,coupe=.025)
            for yy in (.70,.84):m.taille_douce((0,yy,-l*.34),(w-.12,.10,.118),BLEU,BOIS,coupe=.031)
            for i in range(2):
                coussin(m,(i-.5)*w*.42,.66,.014,w*.31,l*.68,.105,("8e9ba8","c3c0aa")[i])
        else:
            for i in range(2):m.taille_douce(((i-.5)*w*.45,.647,0),(w*.38,.073,l*.84),("94a4ad","c6baa0")[i],ÉTOFFE,coupe=.034)

def table_repas(d,x,z,y,a):
    m=d.lot("TableHydratationRepas","Mobilier")
    with place(d,m,x,z,y,2.46,1.28,1.36,a):
        for u in (-.99,.99):
            for t in (-.44,.44):
                profil(m,u,0,t,[(0,.084),(.12,.068),(.28,.071),(.42,.055),(.61,.074),(.735,.065)],NOYER,BOIS,n=20)
            m.taille_douce((u,.52,0),(.16,.14,.95),BLEU,BOIS,coupe=.033)
        m.taille_douce((0,.76,0),(2.46,.17,1.28),MIEL,BOIS,coupe=.046)
        for zz in (-.34,.34):m.poutre((-1.12,.847,zz),(1.12,.847,zz),.004,NOYER,BOIS)
        for i,(u,t) in enumerate(((-.69,.32),(.69,-.32))):
            recipient(m,u,.847,t,[(0,.113),(.026,.16),(.054,.187),(.070,.183),(.056,.159),(.034,.12),(.025,.014)],("a0aaad","b5aa92")[i],ÉMAIL,48)
            for k in range(3):
                phi=k*tau/3;m.boule((u+.066*cos(phi),.900,t+.071*sin(phi)),(.05,.038,.057),("856e49","b59056","948d50")[k],FRUIT,24,10)
            recipient(m,u-.24,.847,t-.11,[(0,.05),(.022,.071),(.14,.079),(.16,.075),(.15,.059),(.038,.05),(.027,.012)],LIN,ÉMAIL,34)
            m.courbe([(u-.31,.89,t-.11),(u-.37,.92,t-.11),(u-.38,.98,t-.11),(u-.31,.99,t-.11)],.014,LIN,ÉMAIL,12)
        # Shared bread and jug after exercise, asymmetric cloth and dish.
        m.taille_douce((0,.864,.12),(.69,.038,.40),NOYER,BOIS,coupe=.046)
        for i in range(2):
            u=(i-.5)*.25;m.boule((u,.944,.11),(.112,.07,.131),"b89a5c",PATE,34,14)
        recipient(m,.0,.847,-.32,[(0,.086),(.035,.145),(.13,.176),(.25,.137),(.29,.103),(.296,.09),(.28,.073),(.18,.14),(.056,.026)],"84939d",ÉMAIL,42)
        m.courbe([(.16,.94,-.32),(.25,.96,-.32),(.25,1.10,-.32),(.13,1.13,-.32)],.018,"84939d",ÉMAIL,14)

def sieges(d,x,z,y,a,v):
    m=d.lot("SiegesRepasPasSurs","Mobilier")
    w,l=(.79,.67) if v else (.69,.65);hh=1.09 if v else .67
    with place(d,m,x,z,y,w,l,hh,a):
        for u in (-w*.38,w*.38):
            for t in (-l*.35,l*.35):
                m.taille_douce((u,.245,t),(.13,.49,.14),NOYER,BOIS,coupe=.029)
        m.taille_douce((0,.55,0),(w,.14,l),MIEL,BOIS,coupe=.046)
        if v:
            for u in (-w*.38,w*.38):m.taille_douce((u,.79,-l*.34),(.113,.55,.13),NOYER,BOIS,coupe=.029)
            for yy in (.78,.99):m.taille_douce((0,yy,-l*.34),(w-.07,.10,.105),BLEU,BOIS,coupe=.026)
        coussin(m,0,.664,0,w-.12,l-.13,.09,"a3b1b1" if v else "b8ac92")

def rangement(d,x,z,y,a,v):
    m=d.lot("CommodePasSursPersonnelle","Mobilier")
    w,l=(1.74,.72) if v==0 else (1.35,.67)
    with place(d,m,x,z,y,w,l,1.28,a):
        for u in (-w*.4,w*.4):
            for t in (-l*.31,l*.31):
                m.taille_douce((u,.11,t),(.13,.22,.14),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,.52,0),(w-.06,.72,l-.07),BLEU if v==0 else AZUR,BOIS,coupe=.043)
        for j in range(3):
            yy=.32+j*.20
            m.taille_douce((0,yy,l*.5),(.86*w,.17,.052),MIEL,BOIS,coupe=.020)
            for u in (-w*.23,w*.23):
                m.courbe([(u-.065,yy,l*.5+.030),(u-.04,yy-.026,l*.5+.06),(u+.04,yy-.026,l*.5+.06),(u+.065,yy,l*.5+.030)],.011,CUIVRE,LAITON,10)
        m.taille_douce((0,.945,0),(w,.14,l),NOYER,BOIS,coupe=.033)
        if not v:
            # Personal journal, two smooth polished travel stones and cup.
            m.taille_douce((-.39,1.033,.03),(.51,.037,.39),BLEU,BOIS,coupe=.014)
            for j in range(4):m.taille_douce((-.39,1.057+j*.006,.03),(.47,.005,.35),LIN,ÉTOFFE,coupe=.002)
            for k in range(4):m.poutre((-.59,1.085,-.10+k*.067),(-.20-.025*(k%2),1.085,-.10+k*.067),.004,NOYER,BOIS)
            m.boule((.07,1.058,-.08),(.092,.044,.073),"82939b",ROC,30,12)
            recipient(m,.49,1.02,.08,[(0,.049),(.015,.062),(.15,.079),(.17,.072),(.16,.058),(.03,.04),(.022,.008)],IV,ÉMAIL,34)
        else:
            # Linen wrapped around a small personal medal-shaped token, not a game reward.
            m.taille_douce((-.28,1.053,0),(.40,.062,.36),LIN,ÉTOFFE,coupe=.025)
            m.fut((-.28,1.086,.0),(-.28,1.101,.0),.082,.082,CUIVRE,LAITON,38)
            m.courbe([(-.35,1.096,.04),(-.45,1.076,.12),(-.30,1.06,.20),(-.15,1.071,.13)],.007,NOYER,ÉTOFFE,8)
            recipient(m,.34,1.02,0,[(0,.044),(.018,.064),(.17,.079),(.19,.071),(.18,.056),(.045,.037),(.029,.008)],"9eaaae",ÉMAIL,34)

def lit(d,x,z,y,a,v):
    m=d.lot("LitsPasSursDistincts","Mobilier")
    w,l=(1.79,2.22) if v==0 else (1.31,2.18); tb=BLEU if v==0 else "9fa8a6"
    with place(d,m,x,z,y,w,l,1.18,a):
        if not v:
            for u in (-w*.42,w*.42):
                for t in (-l*.42,l*.42):
                    m.taille_douce((u,.35,t),(.15,.70,.13),NOYER,BOIS,coupe=.031)
                    m.boule((u,.715,t),(.074,.05,.074),MIEL,BOIS,24,12)
            for u in (-w*.42,w*.42):m.taille_douce((u,.52,0),(.13,.21,l-.14),NOYER,BOIS,coupe=.031)
            for t in (-l*.42,l*.42):m.taille_douce((0,.505,t),(w*.84-.09,.21,.117),AZUR,BOIS,coupe=.028)
            m.taille_douce((0,.86,-l*.45),(w-.12,.37,.11),BLEU,BOIS,coupe=.044)
            for u in (-w*.27,0,w*.27):
                m.taille_douce((u,.86,-l*.45+.066),(w*.21,.19,.021),MIEL,BOIS,coupe=.019)
            coussin(m,-.40,.827,-l*.26,.70,.46,.14,LIN);coussin(m,.40,.827,-l*.26,.70,.46,.14,"bdbdaa")
        else:
            for t in (-l*.35,l*.35):m.taille_douce((0,.24,t),(w-.09,.48,.18),NOYER,BOIS,coupe=.043)
            for u in (-w*.42,w*.42):m.taille_douce((u,.51,0),(.125,.19,l-.14),MIEL,BOIS,coupe=.032)
            for u in (-w*.34,0,w*.34):m.taille_douce((u,.86,-l*.44),(.13,.39,.102),AZUR,BOIS,coupe=.028)
            m.taille_douce((0,1.04,-l*.44),(w-.08,.09,.12),NOYER,BOIS,coupe=.028)
            coussin(m,0,.829,-l*.27,.79,.48,.15,"c5c6b8")
        m.taille_douce((0,.6675,0),(w-.10,.18,l-.10),LIN,ÉTOFFE,coupe=.055)
        N,M=34,40;rx=(w-.10)*.5+.013;z0=-.22;z1=(l-.10)*.5+.013;rows=[]
        for j in range(M+1):
            t=j/M;row=[]
            for i in range(N+1):
                u=2*i/N-1;z=z0+(z1-z0)*t+.036*cos(3*u+v)*(1-t)**3
                taper=max(0.,min(1.,(z-(.42*l-.27))/.18));xx=u*rx*(1-(.24 if not v else .06)*taper*taper*(3-2*taper))
                env=sin(pi*i/N)**.62
                yy=max(.765,.772+.062*exp(-((u-.24+v*.17)/.54)**2-((t-.53)/.29)**2)+.033*(.5+.5*sin(u*(7+v)+t*10.4))**2*env*sin(pi*t)**.5+.012*cos(u*(13+2*v)-t*12)*env)
                row.append((xx,yy,z))
            rows.append(row)
        for j in range(M):
            for i in range(N):
                q=[rows[j][i],rows[j+1][i],rows[j+1][i+1],rows[j][i+1]]
                flag=(j in (2,3,M-5,M-4) and not v) or (i in (2,N-3) and v)
                m.face(q,mix(tb,LIN,.47 if flag else .10*sin(i*.5+j*.7+v)**2),ÉTOFFE,uv=[(a[0]/.75,a[2]/.75)for a in q])
        m.courbe(rows[0],.011,LIN,ÉTOFFE,10)
        for edge,sgn in ((rows[-1],-1),([r[-1]for r in rows],1),([r[0]for r in rows],-1)):
            for k in range(len(edge)-1):
                aa,bb=edge[k:k+2]
                def low(q,kk):return .676+.023*sin(kk*.37+v) if (abs(q[0])>(w-.10)*.5 or q[2]>(l-.10)*.5) and abs(q[2]-z0)>.08 else .759
                q=[aa,bb,(bb[0],low(bb,k+1),bb[2]),(aa[0],low(aa,k),aa[2])]
                m.face(q if sgn>0 else q[::-1],tb,ÉTOFFE)


def panneau(d,x,z,y,a,v):
    # Illustrated symbolic personal exercise notes, non-textual invented decorative panels.
    m=d.lot("PanneauxPasSurs","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.015),(1.16,.83,.058),NOYER,BOIS,coupe=.033)
        m.bloc((0,0,.024),(1.05,.72,.017),LIN,ÉTOFFE)
        for k in range(3):
            u=(k-1)*.27
            if v%3==0:
                # Abstract stepping diamonds and curved path, not real exercise instruction.
                m.face([(u-.071,-.06,.037),(u,.075,.037),(u+.071,-.06,.037),(u,-.195,.037)],AZUR,ÉTOFFE)
                m.boule((u,.19,.038),(.038,.037,.006),BLEU,ÉTOFFE,18,8)
            elif v%3==1:
                m.face([(u-.12,-.22,.037),(u,.15+.04*cos(k),.037),(u+.12,-.22,.037)],AZUR,ÉTOFFE)
            else:
                m.courbe([(u-.02,-.24,.037),(u+.047,-.02,.037),(u-.011,.22,.037)],.012,NOYER,ÉTOFFE,8)
                for s in (-1,1):m.face([(u,-.02,.038),(u+s*.083,.10,.038),(u+s*.024,.16,.038)],AZUR,ÉTOFFE)

def coffre(d,x,z,y,a,v):
    # Two distinct storage uses: footwear/linen and travel gear.
    m=d.lot("CoffresPasSurs","Mobilier");w,l,h=((1.86,.75,.66),(1.35,.67,.91))[v]
    with place(d,m,x,z,y,w,l,h+.20,a):
        for u in (-w*.40,w*.40):
            for t in (-l*.35,l*.35):m.taille_douce((u,.085,t),(.14,.17,.14),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,h*.53,0),(w-.035,h*.75,l-.031),BLEU if v==0 else "a99b82",BOIS,coupe=.044)
        m.taille_douce((0,h-.065,0),(w,.13,l),NOYER,BOIS,coupe=.038)
        for u in (-w*.36,w*.36):
            m.taille_douce((u,h*.53,l*.5),(.074,h*.63,.034),CUIVRE,LAITON,coupe=.014)
            for yy in (h*.38,h*.61):m.boule((u,yy,l*.5+.023),(.012,.012,.010),FERNOIR,FER,16,8)
        m.taille_douce((0,h*.69,l*.5),(.17,.11,.041),FERNOIR,FER,coupe=.018)
        m.boule((0,h*.69,l*.5+.028),(.024,.024,.016),CUIVRE,FER,16,8)
        if not v:
            # Folded stacked cloth with one curl, not a row of false blocks.
            for j in range(3):
                u=-.40+.006*sin(j*1.6);t=.01+.008*cos(j)
                m.taille_douce((u,h+.043+j*.077,t),(.71-.012*j,.082,.51-.014*j),("b0b9b5","c7c1aa","94a6aa")[j],ÉTOFFE,coupe=.038)
                for t0 in (-.20,.20):m.courbe([(u-.30,h+.048+j*.077,t+t0),(u,h+.065+j*.077,t+t0),(u+.30,h+.049+j*.077,t+t0)],.005,LIN,ÉTOFFE,8)
            m.taille_douce((.53,h+.022,0),(.38,.044,.31),MIEL,BOIS,coupe=.015)
            recipient(m,.53,h+.049,0,[(0,.041),(.02,.060),(.13,.074),(.15,.068),(.14,.054),(.04,.04),(.028,.008)],IV,ÉMAIL,34)
        else:
            sac_leste(m,0,h+.164,-.03,.60,.45,.32,"a7a48d")

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des pas sûrs, E00190",ANCHOR,NORMAL,ambiance="logis",recul=2.18)
    d.plan.update(court=NOM,superpose=True,largeur_entree=1.28,largeur_sortie=1.24,portee=3.0,accueil=2.16,orientation_accueil=1.235,
      axe=[[0,0],[0,-2.16],[0,-4.75]],eclairage={"fond":"d6dbdb","ambiant":"d6dcd8","energie":.38,"brume":"d0d6d4","densite":.0022,"lueur":.35})
    architecture(d)
    mat_training(d,-5.30,-3.95,0,4.7,2.52,0);beam_equilibre(d,-5.30,-3.95,0,0)
    steps(d,-5.12,-6.48,0,0);rack_weights(d,-8.70,-2.12,0,-pi/2);rack_towel(d,-8.72,-5.56,0,-pi/2)
    banc_repos(d,-8.0,-7.46,0,0,1);coffre(d,-4.75,-.87,0,pi,0)
    table_repas(d,4.80,-3.92,0,0);sieges(d,4.8,-2.69,0,pi,0);sieges(d,4.8,-5.13,0,0,1)
    bassin(d,8.52,-2.79,0,pi/2);rack_towel(d,8.66,-5.70,0,pi/2);banc_repos(d,7.63,-7.12,0,0,0);coffre(d,5.08,-.85,0,pi,0)
    panneau(d,-5.57,-.32,2.13,pi,0);panneau(d,5.57,-.32,2.18,pi,1)
    panneau(d,-9.43,-4.49,2.13,-pi/2,0);panneau(d,9.43,-4.59,2.17,pi/2,2)
    panneau(d,-W/4,-D+.39,2.10,0,1);panneau(d,W/4,-D+.39,2.10,0,2)
    mat_training(d,1.30,-2.2,0,2.1,2.5,1)
    lit(d,-6.57,-2.02,H,pi,0);rangement(d,-8.18,-3.64,H,-pi/2,0);coffre(d,-8.62,-6.14,H,-pi/2,1);banc_repos(d,-6.78,-5.40,H,0,0)
    lit(d,6.53,-2.08,H,pi,1);rangement(d,8.19,-3.65,H,pi/2,1);coffre(d,8.46,-6.16,H,pi/2,0);banc_repos(d,6.18,-5.55,H,0,1)
    panneau(d,-9.42,-4.49,H+2.10,-pi/2,2);panneau(d,9.42,-4.59,H+2.10,pi/2,1)
    panneau(d,-5.57,-.32,H+2.04,pi,1);panneau(d,5.57,-.32,H+2.04,pi,0)
    panneau(d,-W/4,-D+.39,H+1.91,0,2);panneau(d,W/4,-D+.39,H+1.91,0,1)
    mat_training(d,-3.6,-4.8,H,2.25,2.7,1);mat_training(d,3.8,-4.8,H,2.2,2.65,0)
    for x,z,p,t,r,e in [(0,-2.35,H,"e8e7db",4.55,1.24),(-5.3,-3.95,H,"ebe4d8",4.45,1.38),(-8.25,-2.18,H,"e3e7df",4.25,1.26),(-5.32,-6.43,H,"dce8e7",4.5,1.26),(4.80,-3.92,H,"f4e3bf",4.6,1.44),(8.3,-2.79,H,"dce8e5",4.4,1.19),(8.1,-6.3,H,"e3e5db",4.1,1.18),(-6.3,-2.0,H+H2,"f3ddbd",4.3,1.29),(-6.6,-5.4,H+H2,"e4e6d9",4.2,1.18),(6.3,-2.1,H+H2,"ece7d7",4.4,1.26),(6.2,-5.5,H+H2,"e0e6dc",4.2,1.18),(0,-5.15,H+H2,"dce3db",4.2,1.17)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Arrivée",0,-2.16,0),("Équilibre",-5.30,-2.76,0),("Poids",-7.35,-2.12,0),("Plots",-5.12,-5.34,0),("Linges",-7.30,-5.56,0),("Repos",-8.0,-6.55,0),("Repas",3.22,-3.92,0),("Eau",7.22,-2.79,0),("Linge",7.25,-5.70,0),("Banc",7.63,-6.06,0),("Pied de volée",-6.06,ZA,0),("Palier",6.06,ZA,H),("Galerie",3.30,-6.91,H),("Chambre ouest",-4.92,-2.02,H),("Journal",-6.86,-3.64,H),("Rangement",-7.27,-6.14,H),("Chambre est",4.95,-2.08,H),("Souvenir",6.84,-3.65,H)]
    for n,x,z,y in stations:d.repere(n,x,z,y)
    vues=[("entree",(0,1.67,-2.16),(-5.65,1.04,-4.12),73),("equilibre",(-5.30,1.67,-2.76),(-5.30,.53,-3.95),73),("poids",(-7.35,1.67,-2.12),(-8.70,1.0,-2.12),73),("plots",(-5.12,1.67,-5.34),(-5.12,.42,-6.48),73),("linges",(-7.30,1.67,-5.56),(-8.72,1.18,-5.56),73),("repos",(-8.0,1.67,-6.55),(-8.0,.62,-7.46),73),("repas",(3.22,1.67,-3.92),(4.80,.92,-3.92),73),("eau",(7.22,1.67,-2.79),(8.52,.98,-2.79),73),("linge",(7.25,1.67,-5.70),(8.66,1.19,-5.70),73),("banc",(7.63,1.67,-6.06),(7.63,.65,-7.12),73),("montee",(-6.06,1.67,ZA),(0,2.1,ZA),72),("galerie",(3.30,H+1.67,-6.91),(0,H+1.13,-3.8),73),("chambre-ouest",(-4.92,H+1.67,-2.02),(-6.57,H+.84,-2.02),73),("journal",(-6.86,H+1.67,-3.64),(-8.18,H+1.05,-3.64),73),("rangement",(-7.27,H+1.67,-6.14),(-8.62,H+1.0,-6.14),73),("chambre-est",(4.95,H+1.67,-2.08),(6.53,H+.84,-2.08),73),("souvenir",(6.84,H+1.67,-3.65),(8.19,H+1.05,-3.65),73),("sortie",(0,1.67,-5.62),(0,1.25,-.1),73),
        ("detail-equilibre",(-5.30,1.67,-2.76),(-5.30,.43,-3.95),46),("detail-poids",(-7.35,1.67,-2.12),(-8.58,1.12,-2.12),46),("detail-sac",(-7.35,1.67,-1.78),(-8.58,.59,-1.78),46),("detail-plots",(-5.12,1.67,-5.34),(-5.12,.43,-6.48),46),("detail-serviette",(-7.30,1.67,-5.56),(-8.59,1.22,-5.56),46),("detail-bassin",(7.22,1.67,-2.79),(8.39,1.0,-2.79),46),("detail-repas",(3.22,1.67,-3.92),(4.6,.95,-3.92),46),("detail-repos",(7.63,1.67,-6.06),(7.63,.65,-7.12),46),("detail-lits",(-4.92,H+1.67,-2.02),(-6.57,H+.84,-2.02),46),("detail-lit-est",(4.95,H+1.67,-2.08),(6.53,H+.83,-2.08),46),("detail-journal",(-6.86,H+1.67,-3.64),(-8.02,H+1.08,-3.64),46),("detail-souvenir",(6.84,H+1.67,-3.65),(8.04,H+1.07,-3.65),46)]
    for n,e,t,f in vues:d.vue(n,e,t,f)
    d.plan["parcours"]=[[0,-2.16],[-5.30,-2.76],[-7.35,-2.12],[-7.92,-3.42],[-7.92,-5.34],[-7.30,-5.56],[-5.12,-5.34],[-7.30,-5.34],[-7.30,-6.55],[-8.0,-6.55],[-7.30,-6.55],[-6.70,-6.64],[-6.70,-7.10],[-6.70,-8.05],[-6.06,-8.05],[-6.06,-7.55],[0,-7.55],[3.22,-3.92],[3.22,-1.64],[7.22,-1.64],[7.22,-2.79],[7.22,-5.70],[7.22,-6.06],[7.63,-6.06],[7.22,-6.06],[7.22,-2.79],[7.22,-1.64],[3.22,-1.64],[0,-1.64],[0,-7.55],[-6.06,-7.55],[-6.06,ZA],[A,ZA,0],[B,ZA,H],[6.06,ZA,H],[6.06,-7.49,H],[3.30,-6.91,H],[4.95,-2.08,H],[4.95,-3.65,H],[6.84,-3.65,H],[4.95,-3.65,H],[4.95,-4.70,H],[-4.92,-4.70,H],[-4.92,-2.02,H],[-4.92,-3.64,H],[-6.86,-3.64,H],[-4.92,-3.64,H],[-4.92,-6.44,H],[-7.27,-6.44,H],[-7.27,-6.14,H],[-7.27,-6.44,H],[-4.92,-6.44,H],[-4.92,-6.91,H],[3.30,-6.91,H],[6.06,-7.49,H],[6.06,ZA,H],[B,ZA,H],[A,ZA,0],[-6.06,ZA],[-6.06,-7.55],[0,-7.55],[0,-2.16]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00190");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie);q=sortie/"jeu/monde/interieurs_001_additions";q.mkdir(parents=True,exist_ok=True)
    (q/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()

