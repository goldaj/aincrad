"""Embroidery witness repair: independent diagonal stitches avoid collapsed 180-degree path.
Other objects and published/archived V3 source untouched."""
from math import cos,sin,tau
import architecture_logette_assets_v3 as V3
from maillage import BOIS,ÉTOFFE

def object_role(m,kind,x,y,z,k,col,s=1.):
 if kind!='embroidery':return V3.object_role(m,kind,x,y,z,k,col,s)
 n,mid,accent,cream,shadow=col
 m.taille_douce((x,y+.021*s,z),(.29*s,.042*s,.24*s),mid,BOIS,coupe=.012*s)
 m.courbe([(x+.10*s*cos(tau*j/36),y+.065*s,z+.10*s*sin(tau*j/36))for j in range(37)],.009*s,accent,ÉTOFFE,7)
 m.taille_douce((x,y+.053*s,z),(.13*s,.012*s,.13*s),cream,ÉTOFFE,coupe=.00384*s)
 for a,b,yy in ((-1,1,.062),(1,-1,.067)):
  m.courbe([(x-.06*s,y+yy*s,z+a*.06*s),(x+.06*s,y+yy*s,z+b*.06*s)],.004*s,accent,ÉTOFFE,7)

# Preserve original helper for delegation instead of recursion when patched.
def hero_logette_crafted(m,profile,index,w,de,col):
 if profile[3]!='embroidery':return V3.hero_logette_crafted(m,profile,index,w,de,col)
 old=V3.object_role;V3.object_role=object_role
 try:return V3.hero_logette_crafted(m,profile,index,w,de,col)
 finally:V3.object_role=old
