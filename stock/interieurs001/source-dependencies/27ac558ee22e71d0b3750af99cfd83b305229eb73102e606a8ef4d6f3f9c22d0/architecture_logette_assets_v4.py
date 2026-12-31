"""Neighborhood life and social arrangements, small handcrafted furniture in six types."""
from math import sin,cos,pi,tau
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,LAMPE,FRUIT
from architecture_publique_assets import wood_table,scenic_object
from architecture_logette_assets_v2 import toollet,enriched_scenic
from architecture_logette_assets_v3_1 import object_role
# Deliberate furniture role: (silhouette, center object, second element).
TYPES={
'reading_nook':('settle','bookrest','volumes'),'abacus':('desk','abacus','slate'),'mapstand':('draft','map','quillstand'),'recordrack':('archive','records','memorybox'),'meeting':('low','meeting','letters'),'childplay':('low','child','top'),'storydesk':('desk','story','quillstand'),'gardenwork':('bench','planter','gardenlabel'),'laundry':('archive','folded','rack'),'recipe':('desk','recipe','breadboard'),'dispatch':('draft','dispatch','memorybox'),'travel':('settle','travel','memorybox'),'harvest':('bench','herbbox','seedbox'),'signpaint':('draft','sign','pigmenttray'),'music':('settle','music','bookrest'),'boardgame':('low','game','beadtray'),'mending':('bench','sewingbox','embroidery'),'floral':('bench','planter','bottle'),'pantry':('archive','seedbox','bottle'),'paintstudy':('draft','sign','pigmenttray'),'woodstudy':('bench','bridge','moulding'),'bookexchange':('archive','records','bookrest'),'basketshare':('archive','basket','braidframe'),'festival':('draft','bunting','rings'),'modelhome':('bench','maquette','bridge'),'teanook':('low','tea','breadboard'),'domestic':('settle','folded','sewingbox'),'memoir':('desk','story','memorybox'),'gardenplan':('draft','map','planter'),'nightreading':('settle','bookrest','candlestand')}

def custom(m,kind,x,y,z,k,col):
 n,mid,accent,cream,shadow=col
 if kind=='abacus':
  m.taille_douce((x,y+.025,z),(.32,.05,.22),mid,BOIS,coupe=.012)
  for zz in (-.09,.09):m.poutre((x-.14,y+.05,z+zz),(x+.14,y+.05,z+zz),.025,n,BOIS)
  for j in range(5):
   xx=x+(j-2)*.054;m.fut((xx,y+.075,z-.09),(xx,y+.075,z+.09),.005,.005,mid,LAITON,8)
   for i in range(4):m.boule((xx,y+.075,z-.055+i*.030),(.017,.017,.013),accent if (i+j)%3 else cream,BOIS,10,6)
 elif kind in ('map','story','recipe','dispatch','music','sign'):
  scenic_object(m,{'map':'carte','story':'lettres','recipe':'recettes','dispatch':'courrier','music':'manuscrit','sign':'graphique'}[kind],x,y,z,k,col)
  if kind=='music':
   for j in range(5):m.courbe([(x-.14,y+.063,z-.085+j*.028),(x+.14,y+.063,z-.085+j*.028)],.003,n,ÉTOFFE,5)
   for j in range(6):m.boule((x-.11+j*.044,y+.069,z-.06+(j%3)*.028),(.009,.004,.006),n,BOIS,8,4)
 elif kind in ('records','folded','meeting','child','travel','game','maquette','tea','letters','volumes'):
  scenic_object(m,{'records':'dossiers','folded':'textile','meeting':'lettres','child':'pions','travel':'souvenirs','game':'tablier','maquette':'maquette','tea':'tasses','letters':'lettres','volumes':'volumes'}[kind],x,y,z,k,col)
 elif kind=='basket':
  from profils import tour
  tour(m,(x,y,z),[(0,.08),(.024,.10),(.10,.125),(.14,.14)],mid,BOIS,24,boucher=True)
  for j in range(6):m.courbe([(x+(.1+j*.006)*cos(tau*i/36),y+.025+j*.020,z+(.1+j*.006)*sin(tau*i/36))for i in range(37)],.005,cream if j%2 else n,BOIS,5)
  m.courbe([(x+.11*cos(pi*i/20),y+.12+.13*sin(pi*i/20),z)for i in range(21)],.013,mid,BOIS,8)
 elif kind=='bunting':
  m.taille_douce((x,y+.024,z),(.29,.048,.22),mid,BOIS,coupe=.012)
  for q in (-1,1):m.poutre((x+q*.12,y+.047,z),(x+q*.12,y+.27,z),.018,n,BOIS)
  m.courbe([(x-.12,y+.25,z),(x,y+.225,z),(x+.12,y+.25,z)],.006,cream,ÉTOFFE,6)
  for i in range(4):
   xx=x-.096+i*.055;m.face([(xx-.026,y+.237,z),(xx+.026,y+.237,z),(xx,y+.15,z+.004)],accent if i%2 else cream,ÉTOFFE)
 else:object_role(m,kind,x,y,z,k,col,.94)

def hero_life(m,profile,index,w,de,col):
 fam,kind,secondary=TYPES[profile[3]];n,mid,accent,cream,shadow=col
 if fam=='archive':
  # Low broad open sideboard, stock in selected compartments; varied shelves instead of full repetitive grid.
  h=1.38+.09*(index%3)
  for x in (-w*.43,w*.43):
   for z in (-de*.30,de*.30):m.poutre((x,-.01,z),(x,h,z),.075,n,BOIS)
  for yy in (.15,.58,1.03,h):m.taille_douce((0,yy,0),(w*.93,.08,de*.79),mid,BOIS,coupe=.018)
  for yy in (.19,.62,1.07):
   custom(m,kind,-w*.22,yy,0,index,col);custom(m,secondary,w*.21,yy,0,index,col)
  m.poutre((-w*.43,.48,-de*.32),(w*.43,.48,-de*.32),.036,n,BOIS);return
 if fam=='settle':
  # Small reading seat with shaped back and side reading ledge, front visible.
  h=.47;sw=w*.62
  for x in (-w*.43,-w*.43+sw*.83):
   for z in (-de*.32,de*.29):m.poutre((x,-.01,z),(x,h,z),.075,n,BOIS)
  m.taille_douce((-w*.15,h,0),(sw,.09,de*.76),mid,BOIS,coupe=.023);m.taille_douce((-w*.15,h+.08,0),(sw*.90,.10,de*.65),accent,ÉTOFFE,coupe=.038)
  for x in (-w*.43,-w*.43+sw*.83):m.poutre((x,h,-de*.32),(x,1.14,-de*.32),.066,n,BOIS)
  for y in (.80,1.02):m.poutre((-w*.43,y,-de*.32),(-w*.43+sw*.83,y,-de*.32),.070,mid,BOIS)
  for z in (-de*.25,de*.25):m.poutre((w*.31,-.01,z),(w*.31,.73,z),.064,n,BOIS)
  m.taille_douce((w*.31,.73,0),(w*.31,.075,de*.60),mid,BOIS,coupe=.014);custom(m,kind,w*.31,.767,0,index,col);custom(m,secondary,-w*.16,h+.13,0,index,col);return
 h=.55 if fam=='low' else .80+.025*(index%4)
 wood_table(m,w,de,h,col,index,'table')
 if fam=='draft':
  for x in (-w*.36,w*.36):m.poutre((x,h,-de*.28),(x,h+.24,-de*.28),.04,n,BOIS)
  m.taille_douce((0,h+.25,-de*.28),(w*.80,.06,de*.19),mid,BOIS,coupe=.014)
 elif fam=='desk':
  m.taille_douce((0,h-.13,de*.34),(w*.80,.17,.06),mid,BOIS,coupe=.013)
  for x in (-w*.21,w*.21):m.fut((x,h-.13,de*.38),(x,h-.13,de*.43),.018,.018,n,LAITON,8)
 elif fam=='bench':m.taille_douce((0,h+.02,-de*.22),(w*.75,.04,de*.30),shadow,BOIS,coupe=.012)
 custom(m,kind,-w*.18,h,0,index,col);custom(m,secondary,w*.22,h,.04,index+1,col)
 toollet(m,-w*.36,h,de*.31,index,col);toollet(m,w*.36,h,de*.31,index+2,col)
