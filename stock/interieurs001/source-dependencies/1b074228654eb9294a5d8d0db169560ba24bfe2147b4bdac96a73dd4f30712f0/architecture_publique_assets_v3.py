"""Third catalogue: asymmetrical cabinets, connected island counters and three-part social displays."""
from math import sin,cos,pi,tau
from profils import tour
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,VITRE,PATE,FRUIT,melange
from architecture_publique_assets import wood_table,scenic_object
from architecture_publique_assets_v2 import _panel

# A distinct topology and physical arrangement for each of the 30 roles.
FORMS={
 'labyrinthe_relief':('relief',3,4,0),'bagages_jumeles':('paired',2,3,1),'fruit_ilot':('island',3,4,0),'lumiere_arche':('arch',3,3,0),'bois_assemblages':('relief',4,3,1),'cuivre_bougeoirs':('pillars',3,4,0),
 'papier_panneau':('screen',3,3,0),'clochettes_arche':('arch',4,3,1),'jeu_enfant':('island',2,5,1),'amphores_colonnes':('pillars',4,2,1),'vases_niches':('alcove',3,3,0),'epices_carrousel':('turntable',3,4,0),
 'pains_bancs':('paired',2,4,2),'estrade_arc':('arch',2,4,2),'ponts_maquettes':('relief',3,5,2),'textiles_boucles':('screen',4,3,1),'cartes_triptyque':('screen',3,4,2),'plats_eventail':('turntable',3,5,1),
 'cahiers_comptoir':('island',2,4,2),'puzzles_dual':('paired',2,5,3),'sceaux_piedestaux':('pillars',5,2,2),'traites_chevalet':('alcove',2,4,1),'cuisine_table_double':('paired',3,2,4),'nuancier_arche':('arch',3,5,3),
 'epices_niches':('alcove',5,2,2),'hiver_meuble_tissu':('screen',4,4,3),'carafes_terrasse':('pillars',3,5,3),'facades_reliques':('relief',5,3,3),'biscuits_ilot':('island',3,5,3),'theatre_triptyque':('screen',3,5,4)}


def hero3(m,profile,index,w,de,col):
 typ=profile[3];what=profile[4];second=profile[6];n,mid,accent,cream,shadow=col;family,nx,nz,var=FORMS[typ]
 if family=='arch':
  h=1.94+var*.07
  # Vertical frame and genuine arch segments; a whole frame is supported to floor.
  for x in (-w*.43,w*.43):
   m.taille_douce((x,.09,0),(.23,.18,de*.79),mid,BOIS,coupe=.024);m.poutre((x,.10,-de*.32),(x,h-.31,-de*.32),.14,n,BOIS)
  for z in (-de*.32,):
   pts=[(w*.43*cos(pi*i/24),h-.31+.31*sin(pi*i/24),z)for i in range(25)];m.courbe(pts,.072,n,BOIS,10)
  m.taille_douce((0,.18,0),(w*.95,.18,de*.78),mid,BOIS,coupe=.027)
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.77/nx
   if var in (0,1):
    m.poutre((x,h-.23,-de*.31),(x,h-.23,de*.05),.04,mid,BOIS)
    m.poutre((x,h-.23,de*.05),(x,h-.51,de*.05),.024,n,FER)
    m.taille_douce((x,h-.54,de*.05),(w*.65/nx,.07,de*.45),mid,BOIS,coupe=.012)
    scenic_object(m,what,x,h-.505,de*.05,index+j,col)
   elif var==2:_panel(m,x,1.08,-de*.24,w*.70/nx,.77,col,j+1);scenic_object(m,what,x,.27,0,index+j,col)
   else:
    for i in range(nz):_panel(m,x,.49+i*.28,-de*.24,w*.65/nx,.24,col,i%3+1)
  return
 if family=='screen':
  h=1.78+var*.06
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.84/nx;ww=w*.82/nx;angle=(j-(nx-1)/2)*(.16+.025*var)
   with m.repere(x,0,-de*.15,angle):
    for sx in (-ww*.42,ww*.42):
     m.taille_douce((sx,.06,0),(.13,.12,de*.63),mid,BOIS,coupe=.012);m.poutre((sx,.06,-de*.14),(sx,h,-de*.14),.075,n,BOIS)
    _panel(m,0,h*.57,-de*.14,ww*.92,h*.65,col,nz%4)
    if typ in ('textiles_boucles','hiver_meuble_tissu'):
     for i in range(nz):m.courbe([(ww*(i/nz-.4),h*.87,-de*.04),(ww*(i/nz-.4)+.04,h*.58,de*.08),(ww*(i/nz-.4),h*.23,de*.02)],.024,accent if i%2 else cream,ÉTOFFE,8)
    else:
     m.taille_douce((0,.34,.07),(ww*.86,.10,de*.47),mid,BOIS,coupe=.017);scenic_object(m,what,0,.389,.07,index+j,col)
  return
 if family=='pillars':
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.80/nx;h=.55+.16*((j+var)%nz);r=min(w*.38/nx,de*.31);sides=6+2*((j+var)%3)
   z=(.14 if j%2 else -.15)*de
   tour(m,(x,0,z),[(0,r),(.07,r),(.15,r*.62),(h-.12,r*.55),(h-.07,r*.92),(h,r*.90)],mid,BOIS,sides,boucher=True,nuance=.025)
   scenic_object(m,what,x,h,z,index+j,col)
   if h<.90:scenic_object(m,second,x,h,z+de*.18,index+j+4,col)
  return
 if family=='alcove':
  h=1.80+var*.10
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.90/nx;ww=w*.88/nx;hh=h-.08*((j+var)%2)
   for s in (-1,1):m.poutre((x+s*ww*.43,-.012,-de*.27),(x+s*ww*.43,hh,-de*.27),.07,n,BOIS)
   m.taille_douce((x,hh*.55,-de*.34),(ww*.86,hh*.80,.09),shadow,BOIS,coupe=.016)
   for i in range(nz):
    yy=.17+i*(hh-.26)/nz;m.taille_douce((x,yy,0),(ww*.91,.08,de*.76),mid,BOIS,coupe=.014);scenic_object(m,what,x,yy+.039,0,index+i+j,col)
   m.courbe([(x+ww*.42*cos(pi*i/20),hh-.19+.19*sin(pi*i/20),-de*.22)for i in range(21)],.043,accent,BOIS,8)
  return
 if family=='paired':
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.67/nx;ww=w*.88/nx;hh=.75+.06*((j+var)%3);zz=(j%2-.5)*de*.21
   with m.repere(x,0,zz,(j-(nx-1)/2)*.08*var):
    wood_table(m,ww,de*.81,hh,col,index+j,'table')
    for i in range(nz):scenic_object(m,what,(i-(nz-1)/2)*ww*.72/nz,hh,0,index+j+i,col)
  return
 if family=='turntable':
  r=min(w,de)*.45;hh=.82
  tour(m,(0,0,0),[(0,r*.68),(.07,r*.68),(.12,r*.28),(hh-.16,r*.22),(hh-.10,r*.37)],n,BOIS,12,boucher=True)
  for j in range(nx):
   y=hh+j*.20;rr=r*(1-j*.19);tour(m,(0,0,0),[(y-.065,rr),(y,rr*.98)],mid,BOIS,12,boucher=True)
   if j:nex=rr*.45;m.fut((0,y-.20,0),(0,y,0),nex*.25,nex*.19,shadow,BOIS,10)
   for i in range(nz):
    a=tau*i/nz+j*.20;scenic_object(m,what,rr*.62*cos(a),y,rr*.62*sin(a),index+i+j,col)
  return
 hh=.80+.025*var;wood_table(m,w,de,hh,col,index,'table')
 if family=='relief':
  for j in range(nz):
   for i in range(nx):
    x=(i-(nx-1)/2)*w*.78/nx;z=(j-(nz-1)/2)*de*.72/nz;h=.025+.035*((i*2+j+var)%4)
    m.taille_douce((x,hh+h/2,z),(w*.71/nx,h,de*.65/nz),mid if (i+j)%2 else shadow,BOIS,coupe=.013)
    if (i+j+var)%3==0:scenic_object(m,what,x,hh+h,z,index+i+j,col)
  return
 if family=='island':
  for j in range(nx):
   x=(j-(nx-1)/2)*w*.74/nx;ww=w*.68/nx;h=.065+.025*((j+var)%3)
   m.taille_douce((x,hh+h/2,0),(ww,h,de*.78),mid,BOIS,coupe=.023)
   for s in (-1,1):m.taille_douce((x+s*ww*.46,hh+h+.04,0),(.055,.078,de*.75),n,BOIS,coupe=.011)
   for i in range(nz):scenic_object(m,what,x,hh+h,(i-(nz-1)/2)*de*.71/nz,index+i+j,col)
  return
 raise ValueError(typ)
