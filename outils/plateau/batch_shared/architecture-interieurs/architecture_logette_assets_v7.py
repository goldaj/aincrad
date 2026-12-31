"""Compact composite household furniture, meaningful two-person scenes and luggage, no gameplay."""
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE
from architecture_publique_assets import wood_table
from architecture_logette_assets_v2 import toollet,enriched_scenic
from architecture_logette_assets_v3_1 import object_role
TYPES={'duo_read': ['duo', 'bookrest', 'slate'], 'couple_sew_read': ['paired', 'embroidery', 'bookrest'], 'family_miniatures': ['duo', 'bridge', 'moulding'], 'siblings_garden': ['window', 'planter', 'gardenlabel'], 'friends_tops': ['duo', 'top', 'beadtray'], 'far_letters': ['writing', 'memorybox', 'quillstand'], 'market_rest': ['hall', 'scale', 'bottle'], 'terrace_garden': ['window', 'planter', 'rake'], 'family_stories': ['writing', 'bookrest', 'slate'], 'neighbors_snack': ['duo', 'breadboard', 'bottle'], 'return_travel': ['hall', 'clasp', 'memorybox'], 'couple_nature': ['writing', 'gardenlabel', 'quillstand'], 'family_copy': ['paired', 'bookrest', 'quillstand'], 'weave_duo': ['paired', 'loom', 'shuttle'], 'family_beads': ['duo', 'beadtray', 'top'], 'lamp_rest': ['hall', 'candlestand', 'bell'], 'fabric_couple': ['paired', 'measure', 'embroidery'], 'garden_tools_home': ['window', 'rake', 'seedbox'], 'vase_family': ['shelf', 'bottle', 'planter'], 'trip_journal': ['writing', 'memorybox', 'bookrest'], 'apprentice_emb': ['paired', 'embroidery', 'sewingbox'], 'borrowed_items': ['hall', 'memorybox', 'clasp'], 'family_numbers': ['writing', 'scale', 'slate'], 'children_draw': ['duo', 'slate', 'pigmenttray'], 'window_models': ['shelf', 'moulding', 'bridge'], 'family_ribbons': ['paired', 'braidframe', 'rings'], 'market_memories': ['shelf', 'bell', 'memorybox'], 'evening_readers': ['duo', 'bookrest', 'candlestand'], 'balcony_seeds': ['window', 'seedbox', 'gardenlabel'], 'family_linen': ['hall', 'rack', 'sewingbox']}

def hero_v7(m,profile,index,w,de,col):
 fam,a,b=TYPES[profile[3]];n,mid,accent,cream,shadow=col
 if fam=='duo':
  # Two different seats and central low shared table, actual usable silhouettes (visual only).
  for q in (-1,1):
   x=q*w*.33;sw=w*.29;z=-de*.08;hh=.47+(.025 if (q+index)%2 else 0)
   for sx in (-1,1):
    for sz in (-1,1):m.poutre((x+sx*sw*.32,-.01,z+sz*de*.22),(x+sx*sw*.32,hh,z+sz*de*.22),.064,n,BOIS)
   m.taille_douce((x,hh,z),(sw,.07,de*.55),mid,BOIS,coupe=.016);m.taille_douce((x,hh+.062,z),(sw*.84,.069,de*.46),accent if q<0 else cream,ÉTOFFE,coupe=.023)
   for sx in (-1,1):m.poutre((x+sx*sw*.38,hh,z-de*.24),(x+sx*sw*.38,hh+.46,z-de*.24),.045,n,BOIS)
   m.taille_douce((x,hh+.34,z-de*.24),(sw*.86,.18,.045),mid,BOIS,coupe=.014)
  for x in (-w*.10,w*.10):m.poutre((x,-.01,de*.18),(x,.65,de*.18),.065,n,BOIS)
  m.taille_douce((0,.65,de*.18),(w*.34,.075,de*.55),mid,BOIS,coupe=.013);object_role(m,a,0,.688,de*.18,index,col,.84);object_role(m,b,-w*.31,.565,-de*.08,index+1,col,.66);return
 if fam in ('shelf','hall'):
  # Mixed open storage and closed side compartment, varied positions and handles.
  h=1.54+.08*(index%4)
  for x in (-w*.43,w*.43):
   for z in (-de*.28,de*.28):m.poutre((x,-.01,z),(x,h,z),.075,n,BOIS)
  for yy in (.16,.65,1.08,h):m.taille_douce((0,yy,0),(w*.93,.085,de*.79),mid,BOIS,coupe=.018)
  m.taille_douce((w*.24,.40,de*.34),(w*.40,.40,.054),shadow,BOIS,coupe=.016);m.courbe([(w*.20,.44,de*.36),(w*.24,.48,de*.42),(w*.28,.44,de*.36)],.011,mid,LAITON,6)
  object_role(m,a,-w*.22,.202,0,index,col,.93);object_role(m,b,-w*.22,.692,0,index+1,col,1.02)
  object_role(m,a,w*.23,1.123,0,index+2,col,.78)
  if fam=='hall':
   for q in (-1,1):m.poutre((q*w*.23,h-.20,-de*.22),(q*w*.23,h-.20,-de*.06),.019,mid,LAITON)
  return
 h=.77+.032*(index%4)
 if fam=='window':
  # Console with raised planter ledge and fretted apron, actual room fit measured.
  wood_table(m,w,de,h,col,index,'table')
  for x in (-w*.38,w*.38):m.poutre((x,h-.02,-de*.34),(x,h+.29,-de*.34),.043,n,BOIS)
  m.taille_douce((0,h+.25,-de*.26),(w*.83,.072,de*.28),mid,BOIS,coupe=.012)
  object_role(m,a,-w*.18,h+.287,-de*.26,index,col,.83);object_role(m,b,w*.19,h,0,index+1,col,1.03)
 elif fam=='paired':
  wood_table(m,w,de,h,col,index,'table')
  # Two adjacent work mats; each task's object distinct.
  for q in (-1,1):m.taille_douce((q*w*.23,h+.018,-de*.06),(w*.40,.036,de*.61),cream if q<0 else shadow,ÉTOFFE,coupe=.012)
  object_role(m,a,-w*.23,h+.036,-de*.06,index,col,1.13);object_role(m,b,w*.23,h+.036,-de*.06,index+1,col,1.10)
 elif fam=='writing':
  wood_table(m,w,de,h,col,index,'table')
  m.taille_douce((0,h-.12,de*.33),(w*.8,.16,.07),mid,BOIS,coupe=.012)
  for q in (-1,1):m.fut((q*w*.20,h-.12,de*.37),(q*w*.20,h-.12,de*.43),.014,.016,n,LAITON,8)
  object_role(m,a,-w*.22,h,-de*.09,index,col,1.13);object_role(m,b,w*.19,h,-de*.08,index+1,col,1.0)
 else:raise ValueError(fam)
 toollet(m,-w*.31,h,de*.30,index,col);toollet(m,w*.31,h,de*.30,index+2,col)
