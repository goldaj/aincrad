"""Prospective authored role-prop motifs, independent from prior geometry.
All small tabletop objects, actual XZ measured by existing measured_add.
No protected source motif; materials and dimensions intentionally neutral.
"""
from math import sin,cos,pi
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,CHAUX,PLEIN
from architecture_logette_assets_v13 import object_role_v13

def object_role_v16(m,kind,x,y,z,k,col,s=1.):
 if kind not in ('ledgeropen','tilemodel','gameboard','routeboard','weavepanel','modelarch','herbariumopen','writingcase'):return object_role_v13(m,kind,x,y,z,k,col,s)
 n,mid,accent,cream,shadow=col
 def box(dx,dy,dz,w,h,d,c,mat=BOIS,r=.008):m.taille_douce((x+s*dx,y+s*dy,z+s*dz),(w*s,h*s,d*s),c,mat,coupe=min(r,h*.32,w*.32,d*.32)*s)
 def rod(a,b,r,c,mat=BOIS):m.fut(tuple(v*s+q for v,q in zip(a,(x,y,z))),tuple(v*s+q for v,q in zip(b,(x,y,z))),r*s,r*s,c,mat,12)
 def line(points,r,c,mat=BOIS):m.courbe([tuple(v*s+q for v,q in zip(pt,(x,y,z)))for pt in points],r*s,c,mat,9)
 def ball(dx,dy,dz,rx,ry,rz,c,mat=BOIS):m.boule((x+s*dx,y+s*dy,z+s*dz),(rx*s,ry*s,rz*s),c,mat,16,10)
 # Actual ground board; flat-footed base y0, top .036.
 box(0,.018,0,.32,.036,.235,n,BOIS,.010)
 if kind=='ledgeropen':
  # Leather cover with two page packs and a visible raised hinge, no literal text.
  box(0,.042,0,.290,.015,.200,shadow,ÉTOFFE,.005)
  for sign in (-1,1):
   xx=sign*.071;box(xx,.066,0,.137,.033,.184,cream,CHAUX,.005)
   for i in range(5):line([(xx-.050,.083,(-2+i)*.027),(xx+.035,.083,(-2+i)*.027+.006)],.002,mid,PLEIN)
   for j in range(4):line([(xx-.061,.056+j*.006,.091),(xx+.061,.056+j*.006,.091)],.0016,'b9af96',CHAUX)
  rod((0,.048,-.092),(0,.078,.092),.008,mid,ÉTOFFE);line([(.009,.086,-.072),(.031,.086,.055),(.028,.086,.096)],.004,accent,ÉTOFFE)
 elif kind in ('tilemodel','gameboard'):
  # Separate physical surfaces with measured inter-cell gaps and pieces on tops.
  if kind=='tilemodel':
   for i in range(3):
    xx=(i-1)*.095;c=(accent,cream,mid)[(i+k)%3];box(xx,.052,0,.076,.034,.18,c,GRÈS,.008)
    for j in range(3):line([(xx-.025,.069,-.05+j*.05),(xx,.073,-.03+j*.05),(xx+.025,.069,-.05+j*.05)],.003,n,GRÈS)
  else:
   # 5x4 carved hardwood game inlay, no stakes. Four pieces on distinct cells.
   pitch=.047
   for i in range(5):
    for j in range(4):box((i-2)*pitch,.038,(j-1.5)*pitch,pitch-.001,.006,pitch-.001,mid if (i+j)%2 else cream,BOIS,.0018)
   for i,j,c in ((0,0,accent),(4,3,shadow),(1,3,accent),(3,0,shadow)):
    xx=(i-2)*pitch;zz=(j-1.5)*pitch;rod((xx,.040,zz),(xx,.051,zz),.017,c,BOIS);ball(xx,.066,zz,.013,.017,.013,c);ball(xx,.080,zz,.010,.009,.010,mid)
 elif kind=='routeboard':
  box(0,.040,0,.286,.011,.197,cream,CHAUX,.003)
  for pts,c in [([(-.105,.046,-.06),(-.045,.046,-.038),(-.015,.046,.014),(.045,.046,.021),(.103,.046,.070)],accent),([(-.064,.046,.071),(-.015,.046,.014),(.034,.046,-.055),(.105,.046,-.065)],mid)]:line(pts,.0032,c,PLEIN)
  for xx,zz in ((-.105,-.06),(-.015,.014),(.103,.07),(.105,-.065)):ball(xx,.048,zz,.010,.006,.010,shadow)
  for zz in (-.078,.078):box(-.116,.045,zz,.021,.013,.022,n,BOIS,.003)
 elif kind=='weavepanel':
  # Warp frame grounded on board. Threads run across an actual cloth inset.
  box(0,.050,0,.24,.029,.16,accent,ÉTOFFE,.006)
  for zz in (-.086,.086):box(0,.057,zz,.263,.041,.025,mid,BOIS,.004)
  for xx in (-.121,.121):box(xx,.057,0,.025,.041,.154,n,BOIS,.004)
  for i in range(10):line([(-.10+i*.022,.066,-.074),(-.10+i*.022,.071,0),(-.10+i*.022,.066,.074)],.003,cream,ÉTOFFE)
  for j in range(6):line([(-.108,.073,-.06+j*.022),(0,.071,-.06+j*.022),(.108,.073,-.06+j*.022)],.003,shadow,ÉTOFFE)
 elif kind=='modelarch':
  # Noncanonical miniature civil entry prototype, not a landmark.
  for xx in (-.09,.09):
   box(xx,.052,0,.065,.037,.13,mid,BOIS,.006);box(xx,.118,0,.052,.10,.10,n,BOIS,.006)
  line([(-.09,.162,0),(-.078,.205,0),(-.041,.234,0),(0,.242,0),(.041,.234,0),(.078,.205,0),(.09,.162,0)],.029,mid,BOIS)
  for xx in (-.06,.06):rod((xx,.234,-.048),(xx,.234,.048),.018,shadow,BOIS)
  box(0,.264,0,.185,.028,.105,cream,BOIS,.006)
 elif kind=='herbariumopen':
  box(0,.042,0,.284,.015,.192,cream,CHAUX,.004)
  for i in range(3):
   xx=(i-1)*.078;line([(xx,.050,-.063),(xx+.008,.050,-.010),(xx-.004,.050,.056)],.004,'6d795e',ÉTOFFE)
   for j in range(3):
    zz=-.045+j*.027;sx=-1 if j%2 else 1;line([(xx,.052,zz),(xx+sx*.018,.053,zz+.016),(xx+sx*.025,.052,zz+.019)],.008,'87916b',ÉTOFFE)
   box(xx,.050,.078,.060,.006,.023,mid,CHAUX,.001)
 else:
  # Pen case with grounded separators, ink block and two supported quills.
  for xx in (-.135,.135):box(xx,.058,0,.027,.049,.19,mid,BOIS,.004)
  for zz in (-.099,.099):box(0,.058,zz,.27,.049,.024,mid,BOIS,.004)
  box(-.029,.056,0,.023,.043,.175,mid,BOIS,.003)
  box(-.086,.062,-.045,.071,.055,.075,shadow,GRÈS,.006);ball(-.086,.094,-.045,.020,.008,.020,accent,GRÈS)
  for xx in (.033,.084):
   rod((xx,.043,-.063),(xx,.046,.046),.006,mid);line([(xx,.045,.02),(xx+.016,.052,.052),(xx+.025,.052,.070)],.010,cream,ÉTOFFE)
