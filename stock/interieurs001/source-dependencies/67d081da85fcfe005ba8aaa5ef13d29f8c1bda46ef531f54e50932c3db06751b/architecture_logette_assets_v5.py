"""Varied civic-household furniture with assembled forms and explicit object roles."""
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE
from architecture_publique_assets import wood_table
from architecture_logette_assets_v2 import toollet,enriched_scenic
from architecture_logette_assets_v3_1 import object_role
from math import sin,cos,tau
TYPES={'notice_slates': ['wall', 'slate', 'quillstand'], 'family_measure': ['island', 'measure', 'sewingbox'], 'patterns': ['display', 'slate', 'embroidery'], 'weigh_house': ['chest', 'scale', 'seedbox'], 'cuff_maker': ['wall', 'clasp', 'shuttle'], 'seed_family': ['cart', 'planter', 'gardenlabel'], 'kitchen_cloth': ['wall', 'rack', 'breadboard'], 'wood_profiles': ['display', 'moulding', 'bridge'], 'bell_collect': ['display', 'bell', 'memorybox'], 'green_care': ['cart', 'rake', 'planter'], 'bottle_home': ['chest', 'bottle', 'memorybox'], 'picture_reading': ['display', 'bookrest', 'slate'], 'bag_repairs': ['island', 'clasp', 'measure'], 'window_decor': ['wall', 'rings', 'rack'], 'embroidery_stock': ['chest', 'sewingbox', 'embroidery'], 'garden_notices': ['wall', 'gardenlabel', 'slate'], 'writer_home': ['island', 'quillstand', 'bookrest'], 'braid_samples': ['display', 'braidframe', 'loom'], 'evening_sew': ['island', 'embroidery', 'sewingbox'], 'color_mix': ['cart', 'pigmenttray', 'slate'], 'season_seed': ['chest', 'seedbox', 'gardenlabel'], 'turn_games': ['island', 'top', 'beadtray'], 'bridge_home': ['display', 'bridge', 'moulding'], 'fine_cleaning': ['cart', 'duster', 'comb'], 'fringe_stock': ['wall', 'braidframe', 'shuttle'], 'color_games': ['island', 'beadtray', 'top'], 'dry_garden': ['chest', 'herbbox', 'bottle'], 'snack_house': ['cart', 'breadboard', 'bottle'], 'candle_stock': ['display', 'candlestand', 'bell'], 'family_memories': ['chest', 'memorybox', 'quillstand']}

def hero_v5(m,profile,index,w,de,col):
 fam,a,b=TYPES[profile[3]];n,mid,accent,cream,shadow=col
 if fam=='wall':
  # Freestanding hanging panel with shelf and a supported lower rail.
  h=1.55+.08*(index%3)
  for x in (-w*.43,w*.43):
   m.taille_douce((x,.065,0),(.16,.13,de*.79),mid,BOIS,coupe=.019);m.poutre((x,.09,-de*.28),(x,h,-de*.28),.077,n,BOIS)
  m.taille_douce((0,.81,-de*.03),(w*.95,.082,de*.74),mid,BOIS,coupe=.018)
  m.taille_douce((0,h-.23,-de*.29),(w*.82,.42,.045),cream,BOIS,coupe=.012)
  m.poutre((-w*.43,h,-de*.28),(w*.43,h,-de*.28),.065,mid,BOIS)
  for j in range(3):m.poutre((-w*.34,h-.38+j*.13,-de*.259),(w*.34,h-.38+j*.13,-de*.259),.019,shadow,BOIS)
  object_role(m,a,-w*.22,.851,.03,index,col,1.08);object_role(m,b,w*.22,.851,.03,index+1,col,.93);return
 if fam=='display':
  # Paired asymmetric pedestals, front products distinct and legible at walking level.
  for q in (-1,1):
   xx=q*w*.24;hh=.83+(.16 if (q+index)%2==0 else .03);ww=w*.43
   for sx in (-1,1):
    m.poutre((xx+sx*ww*.33,-.01,-de*.24),(xx+sx*ww*.33,hh,-de*.24),.074,n,BOIS);m.taille_douce((xx+sx*ww*.33,.064,0),(.13,.13,de*.76),mid,BOIS,coupe=.016)
   m.taille_douce((xx,hh,0),(ww,.105,de*.75),mid,BOIS,coupe=.02)
   m.taille_douce((xx,hh-.11,-de*.23),(ww*.83,.09,.07),shadow,BOIS,coupe=.012)
   object_role(m,a if q<0 else b,xx,hh+.052,0,index,col,1.11)
  return
 if fam=='chest':
  # Low compartment storage bench with open work tray above; front real pulls.
  h=.68+.04*(index%4)
  for x in (-w*.4,w*.4):m.taille_douce((x,.065,0),(.16,.13,de*.78),n,BOIS,coupe=.018)
  m.taille_douce((0,h*.50,0),(w*.93,h*.79,de*.77),mid,BOIS,coupe=.024)
  for i in range(3):
   xx=(i-1)*w*.29;m.taille_douce((xx,h*.53,de*.39),(w*.25,h*.56,.052),shadow if i%2 else n,BOIS,coupe=.015)
   m.courbe([(xx-.043,h*.57,de*.42),(xx,h*.61,de*.46),(xx+.043,h*.57,de*.42)],.009,mid,LAITON,7)
  m.taille_douce((0,h,0),(w,.085,de*.86),mid,BOIS,coupe=.025);object_role(m,a,-w*.22,h+.043,0,index,col,1.1);object_role(m,b,w*.22,h+.043,0,index,col,.95);return
 if fam=='cart':
  # Stationary handcart (not functional vehicle), wheels anchored to real axles.
  h=.76
  for x in (-w*.30,w*.30):
   m.poutre((x,.17,-de*.31),(x,.17,de*.31),.038,n,BOIS)
   for z in (-de*.31,de*.31):
    m.fut((x,.16,z-.036),(x,.16,z+.036),.16,.16,mid,BOIS,24);m.fut((x,.16,z-.045),(x,.16,z+.045),.039,.039,shadow,FER,12)
   m.poutre((x,.19,0),(x,h,0),.078,n,BOIS)
  m.taille_douce((0,h,0),(w*.96,.083,de*.83),mid,BOIS,coupe=.019)
  for z in (-de*.34,de*.34):m.poutre((-w*.42,h-.10,z),(w*.42,h-.10,z),.065,n,BOIS)
  object_role(m,a,-w*.19,h+.041,0,index,col,1.15);object_role(m,b,w*.23,h+.041,.02,index+1,col,.94);return
 h=.82+.025*(index%4);wood_table(m,w,de,h,col,index,'table');object_role(m,a,-w*.20,h,0,index,col,1.15);object_role(m,b,w*.20,h,0,index+1,col,1.02)
 for i in range(3):toollet(m,(i-1)*w*.26,h,de*.31,index+i,col)
