"""Distinct material-oriented workspaces: open segmented furnishing, local handmade props."""
from math import sin,cos,pi,tau
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL
from profils import tour
from architecture_publique_assets import wood_table,scenic_object
from architecture_logette_assets_v2 import toollet,enriched_scenic
from architecture_logette_assets_v3_1 import object_role
TYPES={'grain_cups': ['vessels', 'seedbox'], 'prep_baskets': ['basket', 'planter'], 'copper_bowls': ['vessels', 'bell'], 'ribbon_frame': ['weave', 'braidframe'], 'number_frames': ['boards', 'slate'], 'old_letters': ['paper', 'memorybox'], 'road_flasks': ['vessels', 'bottle'], 'map_instruments': ['boards', 'quillstand'], 'ornamental_rings': ['rings', 'rings'], 'wood_textures': ['materials', 'moulding'], 'notebook_covers': ['paper', 'sewingbox'], 'mini_chimes': ['rings', 'bell'], 'floral_boxes': ['garden', 'planter'], 'sorting_game': ['game', 'beadtray'], 'small_house_plans': ['boards', 'bridge'], 'sewn_art': ['weave', 'embroidery'], 'inkcups': ['vessels', 'quillstand'], 'reading_plates': ['boards', 'bookrest'], 'toy_wheels': ['game', 'top'], 'ribbon_sort': ['weave', 'shuttle'], 'garden_memories': ['garden', 'gardenlabel'], 'linen_care': ['weave', 'rack'], 'mat_stands': ['materials', 'breadboard'], 'wood_collection': ['materials', 'bridge'], 'old_maps': ['paper', 'memorybox'], 'garden_stock': ['garden', 'seedbox'], 'friends_table': ['game', 'beadtray'], 'travel_toys': ['game', 'top'], 'fine_braid': ['rings', 'braidframe'], 'memoir_boards': ['paper', 'slate']}

def hero_v6(m,profile,index,w,de,col):
 fam,prop=TYPES[profile[3]];n,mid,accent,cream,shadow=col;h=.76+.035*(index%4)
 # Main work surface uses a real frame; each family adds different geometry and highlighted product.
 wood_table(m,w,de,h,col,index,'table')
 if fam=='vessels':
  # Three hollow turned vessels, varied side profile and material, each on base.
  for j in range(3):
   x=(j-1)*w*.25;r=.09+.021*((j+index)%3);hh=.15+.035*((j+2*index)%3)
   tour(m,(x,h,-de*.15),[(0,r*.65),(.025,r*.76),(hh*.65,r),(hh,r*.89),(hh+.008,r*.73),(hh-.021,r*.70),(.034,r*.61)],accent if j==1 else mid,GRÈS if index%2 else LAITON,24,boucher=False)
   m.taille_douce((x,h+.01,-de*.15),(.20,.02,.20),n,BOIS,coupe=.008)
 elif fam=='basket':
  for j in range(2):
   x=(j-.5)*w*.38;r=.125+.015*j
   tour(m,(x,h,-de*.12),[(0,r*.67),(.02,r*.80),(.10,r),(.16,r*1.1)],mid,BOIS,24,boucher=True)
   for z in range(6):
    rad=r*(.8+.06*z);y=h+.023+z*.023;m.courbe([(x+rad*cos(tau*i/36),y,-de*.12+rad*sin(tau*i/36))for i in range(37)],.006,cream if z%2 else accent,ÉTOFFE,5)
   m.courbe([(x+r*cos(pi*i/24),h+.14+r*sin(pi*i/24),-de*.12)for i in range(25)],.015,n,BOIS,8)
 elif fam=='weave':
  # Vertical slanted-looking actual textile frame and warp/weft strands.
  zz=-de*.28;width=w*.66;hh=.42+.025*(index%3)
  for x in (-width/2,width/2):m.poutre((x,h-.01,zz),(x,h+hh,zz),.048,n,BOIS)
  for yy in (h+.05,h+hh):m.poutre((-width/2,yy,zz),(width/2,yy,zz),.045,mid,BOIS)
  for i in range(17):
   x=-width*.44+width*.88*i/16;m.courbe([(x,h+.06,zz+.013),(x,h+hh-.012,zz+.013)],.004,cream,ÉTOFFE,5)
  for j in range(7):
   y=h+.08+j*.025;m.courbe([(-width*.43,y,zz+.019),(0,y+.004,zz+.025),(width*.43,y,zz+.019)],.007,accent if j%2 else mid,ÉTOFFE,6)
 elif fam=='boards':
  # Two framed boards, readable front; actual notes and small stand below.
  for j in range(2):
   x=(j-.5)*w*.45;ww=w*.36;yy=h+.31+.03*((index+j)%3);z=-de*.27
   for q in (-1,1):m.poutre((x+q*ww*.39,h-.002,z),(x+q*ww*.39,yy+.17,z),.04,n,BOIS)
   m.taille_douce((x,yy,z),(ww,.30,.043),mid,BOIS,coupe=.012);m.taille_douce((x,yy,z+.022),(ww*.86,.255,.009),cream,ÉTOFFE,coupe=.003)
   for i in range(4):m.courbe([(x-ww*.35,yy-.09+i*.055,z+.029),(x,yy-.07+i*.055,z+.030),(x+ww*.35,yy-.09+i*.055,z+.029)],.004,accent,BOIS,6)
 elif fam=='paper':
  # Three staggered document supports with edge binding; writing tool in front.
  for j in range(3):
   x=(j-1)*w*.285;ww=w*.24;zz=-de*.15;m.taille_douce((x,h+.017,zz),(ww,.034,de*.43),mid,BOIS,coupe=.011)
   scenic_object(m,profile[4],x,h+.034,zz,index+j,col)
 elif fam=='rings':
  # Peg frame: suspended sample rings and different offset heights, not a row of cubes.
  for x in (-w*.34,w*.34):m.poutre((x,h-.015,-de*.25),(x,h+.48,-de*.25),.048,n,BOIS)
  m.poutre((-w*.34,h+.48,-de*.25),(w*.34,h+.48,-de*.25),.045,mid,BOIS)
  for j in range(4):
   x=(j-1.5)*w*.16;r=.055+.010*((j+index)%3);yy=h+.36-r
   m.poutre((x,h+.46,-de*.25),(x,yy+r,-de*.23),.009,mid,LAITON)
   m.courbe([(x+r*cos(tau*i/36),yy+r*sin(tau*i/36),-de*.23)for i in range(37)],.008,accent if j%2 else mid,LAITON,7)
 elif fam=='materials':
  # Tray with genuine shaped profile samples, distinct angled groove rows.
  m.taille_douce((0,h+.033,-de*.14),(w*.82,.065,de*.43),shadow,BOIS,coupe=.015)
  for j in range(5):
   x=(j-2)*w*.145;ww=w*.11;hh=.027+.011*((j+index)%3)
   m.taille_douce((x,h+.065+hh/2,-de*.13),(ww,hh,de*.31),cream if j%2 else mid,BOIS,coupe=.008)
   m.courbe([(x-ww*.35,h+.065+hh,-de*.24),(x,h+.076+hh,-de*.13),(x+ww*.35,h+.065+hh,-de*.04)],.005,accent,BOIS,6)
 elif fam=='garden':
  for j in range(2):object_role(m,'planter',(j-.5)*w*.45,h,-de*.15,index+j,col,1.25)
 elif fam=='game':
  scenic_object(m,'tablier',0,h,-de*.12,index,col)
  for j in range(2):object_role(m,'top',(j-.5)*w*.62,h,-de*.13,index+j,col,1.16)
 else:raise ValueError(fam)
 object_role(m,prop,0,h,de*.22,index,col,1.0);toollet(m,-w*.31,h,de*.29,index,col);toollet(m,w*.31,h,de*.29,index+2,col)
