"""Enriched Logette furnishings: coherent role stock, joins, craft tools and used household detail."""
from math import sin,cos,pi,tau
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,VITRE,PATE,FRUIT,melange
from architecture_publique_assets import wood_table,scenic_object
from architecture_publique_assets_v2 import _panel

FORMS={'cadres_miroir': ['cabinet', 3, 4, 0], 'attaches_livres': ['workbench', 3, 3, 1], 'bols_mouchetes': ['showcase', 4, 3, 2], 'perles_ornements': ['workbench', 3, 4, 3], 'etuis_cartes': ['cabinet', 4, 3, 4], 'ruban_panier': ['suspension', 3, 4, 0], 'plateaux_pieces': ['showcase', 3, 4, 1], 'vases_geo': ['showcase', 4, 4, 2], 'coussins_brodes': ['suspension', 3, 3, 3], 'recueils_relies': ['cabinet', 5, 3, 4], 'ferrures_coffres': ['workbench', 4, 3, 0], 'jetons_bois': ['cabinet', 4, 4, 1], 'tissus_table': ['suspension', 4, 4, 2], 'carafes_poche': ['showcase', 3, 5, 3], 'pochettes_jeu': ['workbench', 4, 4, 4], 'supports_vases': ['showcase', 5, 3, 0], 'brosses_table': ['workbench', 5, 3, 1], 'papiers_peints': ['suspension', 4, 3, 2], 'fils_etuis': ['cabinet', 3, 5, 3], 'boites_pieces': ['cabinet', 5, 4, 4], 'modeles_portes': ['workbench', 3, 5, 0], 'lanternes_bois': ['suspension', 5, 3, 1], 'cadres_recits': ['cabinet', 4, 5, 2], 'plateaux_fruits': ['showcase', 5, 4, 3], 'tapis_tresses': ['suspension', 3, 5, 4], 'pigments_boites': ['cabinet', 5, 5, 0], 'dessous_tasses': ['workbench', 5, 4, 1], 'etiquettes_motif': ['suspension', 5, 4, 2], 'mini_chaises': ['workbench', 4, 5, 3], 'coupelles_souvenir': ['showcase', 4, 5, 4]}

def toollet(m,x,y,z,k,col):
    """Inert miniature craft accessories, actual joints and support, no false play function."""
    n,mid,accent,cream,shadow=col;mode=k%5
    if mode==0:
        # Thread spool, flanges and winding modeled as real geometry.
        for yy,r in ((y+.009,.043),(y+.071,.043)):
            tour(m,(x,yy,z),[(0,r),(.012,r)],mid,BOIS,16,boucher=True)
        m.fut((x,y+.016,z),(x,y+.071,z),.026,.026,shadow,BOIS,12)
        for j in range(6):
            yy=y+.024+j*.0068;m.courbe([(x+.034*cos(tau*i/28),yy,z+.034*sin(tau*i/28))for i in range(29)],.0037,accent,ÉTOFFE,5)
    elif mode==1:
        # Small contour template with pinned sample. Distinct not a flat dyed box.
        m.taille_douce((x,y+.012,z),(.14,.024,.10),mid,BOIS,coupe=.012)
        for px in (-.045,.045):m.fut((x+px,y+.023,z),(x+px,y+.051,z),.010,.012,shadow,FER,8)
        m.courbe([(x-.05,y+.028,z-.025),(x,y+.029,z+.026),(x+.05,y+.027,z-.025)],.007,accent,ÉTOFFE,6)
    elif mode==2:
        # Compact soft folded swatch with curved edges and visible stitched hem.
        for j in range(2):
            m.taille_douce((x,y+.016+j*.026,z),(.135-j*.010,.031,.091-j*.008),accent if j else cream,ÉTOFFE,coupe=.015)
        for s in (-1,1):m.courbe([(x+s*.040,y+.052,z-.034),(x+s*.041,y+.055,z+.034)],.003,mid,ÉTOFFE,5)
    elif mode==3:
        # Tiny brush with timber body, bound groups of bristles, inert cleaning utensil.
        m.taille_douce((x,y+.026,z),(.125,.040,.060),mid,BOIS,coupe=.018)
        for j in range(5):
            for i in range(3):m.courbe([(x+(j-2)*.020,y+.007,z+(i-1)*.017),(x+(j-2)*.019,y+.025,z+(i-1)*.017)],.004,cream,ÉTOFFE,5)
        m.taille_douce((x+.087,y+.025,z),(.075,.035,.038),shadow,BOIS,coupe=.011)
    else:
        # Offcuts arranged in shallow tray rather than arbitrary colored slab.
        m.taille_douce((x,y+.009,z),(.15,.018,.12),mid,BOIS,coupe=.009)
        for s in (-1,1):m.bloc((x+s*.068,y+.026,z),(.014,.035,.115),n,BOIS);m.bloc((x,y+.026,z+s*.053),(.136,.035,.014),n,BOIS)
        for j in range(3):m.courbe([(x-.043+j*.037,y+.026,z-.025),(x-.039+j*.037,y+.035,z+.004),(x-.022+j*.037,y+.027,z+.026)],.006,cream,BOIS,6)


def enriched_scenic(m,what,x,y,z,k,col):
    # Existing role geometry preserved; supplemental item families small enough for a real table.
    scenic_object(m,what,x,y,z,k,col)
    toollet(m,x-.30,y,z+.08,k+1,col);toollet(m,x+.30,y,z-.06,k+3,col)


def hero_logette_enriched(m,profile,index,w,de,col):
    fam,nx,nz,var=FORMS[profile[3]];what=profile[4];second=profile[6];n,mid,accent,cream,shadow=col
    if fam in ('cabinet','suspension'):
        h=1.83+.07*var
        # Open or closed rear, but generous crafted front face and visible ware.
        for x in (-w*.44,w*.44):
            for z in (-de*.31,de*.31):m.poutre((x,-.011,z),(x,h-.04,z),.087,n,BOIS)
            m.taille_douce((x,.065,0),(.16,.13,de*.83),mid,BOIS,coupe=.016)
        m.taille_douce((0,.145,0),(w,.18,de*.84),mid,BOIS,coupe=.021)
        m.taille_douce((0,h-.05,0),(w,.10,de*.85),mid,BOIS,coupe=.024)
        for j in range(nz):
            y=.25+j*(h-.33)/nz;dd=de*(.83-.07*(j%2));m.taille_douce((0,y,0),(w*.94,.084,dd),mid,BOIS,coupe=.015)
            m.taille_douce((0,y-.045,dd*.35),(w*.91,.070,.047),shadow,BOIS,coupe=.012)
            for i in range(nx):
                x=(i-(nx-1)/2)*w*.77/nx
                if fam=='suspension' and (i+j+var)%3==0:
                    m.poutre((x,y+.04,-de*.27),(x,y+.04,de*.18),.038,n,BOIS)
                    m.courbe([(x,y+.039,de*.15),(x-.026,y+.16,de*.14),(x+.027,y+.21,de*.12)],.012,accent,ÉTOFFE,8)
                    toollet(m,x,y+.042,-de*.04,index+i+j,col)
                elif (i+j+var)%4==0:toollet(m,x,y+.042,.04,index+i+j,col)
                else:scenic_object(m,what,x,y+.042,-de*.09,index+i+j,col)
        return
    if fam=='showcase':
        # Display plinths with chamfered supports and each tier differentiated, front work visible.
        for j in range(nx):
            x=(j-(nx-1)/2)*w*.78/nx;mw=w*.69/nx;yy=.49+.15*((j+var)%3);z=(j%2-.5)*de*.21
            for s in (-1,1):m.poutre((x+s*mw*.32,-.011,z),(x+s*mw*.32,yy,z),.091,n,BOIS)
            m.taille_douce((x,yy,z),(mw,.106,de*.75),mid,BOIS,coupe=.025)
            m.taille_douce((x,yy-.081,z+de*.32),(mw*.87,.07,.07),shadow,BOIS,coupe=.014)
            for i in range(nz):
                zz=z+(i-(nz-1)/2)*de*.60/nz
                if (i+j+var)%4==0:toollet(m,x,yy+.053,zz,index+i+j,col)
                else:scenic_object(m,what,x,yy+.053,zz,index+i+j,col)
        return
    # Real artisanal worktop, inset vice-like clamp and two organized zones with distinct tools.
    h=.80+.022*var;wood_table(m,w,de,h,col,index,'table')
    m.taille_douce((0,h+.031,-de*.18),(w*.82,.062,de*.44),shadow,BOIS,coupe=.019)
    for i in range(nx):
        x=(i-(nx-1)/2)*w*.77/nx
        for j in range(nz):
            z=(j-(nz-1)/2)*de*.57/nz
            if (i+j+var)%3==0:toollet(m,x,h+(.062 if z<.04 else 0),z,index+i+j,col)
            elif z<-.01:scenic_object(m,what,x,h+.062,z,index+i+j,col)
            else:toollet(m,x,h,z,index+i+j+2,col)
    # Front rail with real pegs and wood fasteners, not only a flat face.
    for k in (-1,1):
        xx=k*w*.39;m.fut((xx,h-.12,de*.41),(xx,h-.12,de*.47),.018,.021,mid,LAITON,8)
