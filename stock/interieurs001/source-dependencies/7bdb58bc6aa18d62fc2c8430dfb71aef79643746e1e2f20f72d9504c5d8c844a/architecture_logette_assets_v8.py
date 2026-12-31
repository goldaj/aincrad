"""Asymmetric household-purpose cabinetry and shared daily-use desk furniture."""
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE
from architecture_publique_assets import wood_table
from architecture_logette_assets_v2 import toollet,enriched_scenic
from architecture_logette_assets_v3_1 import object_role
TYPES={'first_contract': ['corner', 'quillstand', 'memorybox'], 'clothes_change': ['tier', 'rack', 'clasp'], 'botany_notebook': ['corner', 'gardenlabel', 'bookrest'], 'build_measure': ['bench', 'measure', 'bridge'], 'return_meal': ['backboard', 'breadboard', 'bottle'], 'family_lending': ['tier', 'bookrest', 'memorybox'], 'tomorrow_route': ['corner', 'slate', 'quillstand'], 'needle_repairs': ['bench', 'sewingbox', 'clasp'], 'shared_garden': ['tier', 'planter', 'seedbox'], 'letters_to_friends': ['backboard', 'quillstand', 'bookrest'], 'child_learning': ['bench', 'beadtray', 'slate'], 'table_ornament': ['tier', 'candlestand', 'bell'], 'facade_study': ['backboard', 'moulding', 'slate'], 'family_recipebook': ['corner', 'bookrest', 'breadboard'], 'theater_friends': ['backboard', 'memorybox', 'top'], 'house_hardware': ['tier', 'clasp', 'rings'], 'painter_scribe': ['bench', 'pigmenttray', 'quillstand'], 'seed_exchange': ['backboard', 'seedbox', 'gardenlabel'], 'visit_notebook': ['corner', 'memorybox', 'slate'], 'basket_routine': ['tier', 'beadtray', 'braidframe'], 'travel_pair': ['bench', 'clasp', 'bottle'], 'party_toys': ['backboard', 'top', 'bridge'], 'heritage_cloth': ['tier', 'sewingbox', 'embroidery'], 'seasons_book': ['corner', 'bookrest', 'herbbox'], 'school_frames': ['backboard', 'slate', 'bookrest'], 'garden_apprentice': ['bench', 'planter', 'rake'], 'personal_beads': ['tier', 'beadtray', 'memorybox'], 'private_records': ['corner', 'quillstand', 'memorybox'], 'travel_cases': ['bench', 'clasp', 'sewingbox'], 'floor_memories': ['backboard', 'memorybox', 'candlestand']}

def hero_v8(m,profile,index,w,de,col):
 fam,a,b=TYPES[profile[3]];n,mid,accent,cream,shadow=col
 if fam=='tier':
  # Three different compartment heights; two doors, one open, one display shelf.
  h=1.48+.09*(index%4)
  for x in (-w*.43,w*.43):
   for z in (-de*.31,de*.31):m.poutre((x,-.01,z),(x,h,z),.075,n,BOIS)
  for yy in (.16,.64,h):m.taille_douce((0,yy,0),(w*.95,.086,de*.84),mid,BOIS,coupe=.019)
  m.taille_douce((w*.24,1.00,-de*.04),(w*.43,.08,de*.75),mid,BOIS,coupe=.014)
  for q in (-1,1):
   xx=q*w*.24;m.taille_douce((xx,.40,de*.39),(w*.40,.40,.047),shadow if q<0 else n,BOIS,coupe=.014);m.courbe([(xx-.040,.43,de*.414),(xx,.47,de*.454),(xx+.040,.43,de*.414)],.011,mid,LAITON,7)
  object_role(m,a,-w*.23,.683,0,index,col,1.15);object_role(m,b,w*.23,1.04,0,index,col,1.0);object_role(m,a,w*.23,.683,0,index+2,col,.67);return
 h=.77+.032*(index%4)
 wood_table(m,w,de,h,col,index,'table')
 if fam=='corner':
  # Side book ledge and fretted side support; clear front with central writing item.
  m.taille_douce((-w*.29,h+.20,-de*.14),(w*.33,.064,de*.60),mid,BOIS,coupe=.016)
  for z in (-de*.34,de*.07):m.poutre((-w*.42,h-.015,z),(-w*.42,h+.19,z),.042,n,BOIS)
  object_role(m,a,-w*.29,h+.233,-de*.14,index,col,.84);object_role(m,b,w*.14,h,0,index+1,col,1.20)
 elif fam=='bench':
  # Working bench, two shaped mats and actual pegs holding front rail.
  for q in (-1,1):m.taille_douce((q*w*.22,h+.016,-de*.06),(w*.37,.032,de*.54),accent if q<0 else cream,ÉTOFFE,coupe=.009)
  for x in (-w*.34,w*.34):m.fut((x,h-.10,de*.37),(x,h-.10,de*.44),.017,.020,mid,LAITON,8)
  object_role(m,a,-w*.22,h+.032,-de*.065,index,col,1.12);object_role(m,b,w*.22,h+.032,-de*.065,index,col,1.04)
 elif fam=='backboard':
  # Wall-like freestanding backing with highlighted pinned panel, not window/structural wall.
  ww=w*.84;z=-de*.33;yy=h+.31
  for x in (-ww*.47,ww*.47):m.poutre((x,h-.01,z),(x,h+.55,z),.048,n,BOIS)
  m.taille_douce((0,yy,z),(ww,.36,.045),mid,BOIS,coupe=.015)
  for j in range(3):
   xx=(j-1)*ww*.28;m.taille_douce((xx,yy+.018,z+.027),(ww*.22,.25,.012),cream,ÉTOFFE,coupe=.004)
   for i in range(3):m.courbe([(xx-ww*.075,yy-.043+i*.069,z+.036),(xx+ww*.075,yy-.043+i*.069,z+.036)],.004,accent,BOIS,5)
  object_role(m,a,-w*.22,h,0,index,col,1.08);object_role(m,b,w*.21,h,0,index+1,col,1.0)
 else:raise ValueError(fam)
 toollet(m,-w*.31,h,de*.30,index,col);toollet(m,w*.31,h,de*.30,index+2,col)
