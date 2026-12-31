"""Prospective neutral and furnished Logettes, explicit narrow adapter only where reserved.
No mutation of existing V1–8 modules or prior archives.
"""
import math
from math import pi
import architecture_publique_batch as P
import architecture_logette_batch_v1 as B
import interieurs_001_batch_logette_v1 as W
import interieurs_001_batch_logette_narrow_v1 as N
from architecture_logette_batch_v7 import pose_front
from architecture_logette_assets_v9 import hero_v9,lit_fitted,prop,object_role
from interieurs_001_blender import Interieur
from mobilier_variantes import Palette,choisir,fabriquer
from charpente_logis import suspension
from maillage import BOIS,GRÈS

def construire(row,profile,index,narrow=False):
 L=N if narrow else W;oldB,oldT,oldpose=B.L,P.T,P._pose;B.L=L;P.T=L;P._pose=pose_front
 try:return _build(row,profile,index+240,L,narrow)
 finally:B.L=oldB;P.T=oldT;P._pose=oldpose

def _build(row,profile,index,L,narrow):
 s=L.MaisonSpec.from_row(row);seed=s.id*29+index*127;title,court,role,typ,what,stock,second,n,mid,accent,cream,shadow,layout=profile;col=(n,mid,accent,cream,shadow);colors=(cream,P.melange_color(cream,.94),P.melange_color(cream,1.02));cfg=L.configurer_coque(s,seed,colors,n,'vie');levels=cfg['level_y'];vols=cfg['vols'];w,d=s.w,s.d;center=L.CX;rich=-1 if s.door_x>0 else 1 if s.door_x<0 else (-1 if seed%2 else 1);front=min(1.70,max(1.26,d*.18))
 p=Interieur(s.id,title,'Porte de '+court,s.seuil,s.dehors,ambiance='logis');p.plan.update(court=court,superpose=True,largeur_entree=max(.48,s.dw/2-.16),largeur_sortie=max(.48,s.dw/2-.16),portee=3.30,accueil=front,regard=0.,orientation_accueil=0.,eclairage={'fond':'c8c0b1','ambiant':'e5ded2','energie':.30+.02*(index%4),'brume':'d8d1c5','densite':.0014,'lueur':.34})
 mat=GRÈS if index%3 else BOIS;floor=('aaa496','b1aa9c','979588') if mat==GRÈS else (mid,P.melange_color(mid,.96),P.melange_color(mid,1.11));L.coque_batch(p,colors,n,floor,(P.melange_color(mid,.93),P.melange_color(mid,1.06)),lambris=.65+(index%4)*.08,mat=mat)
 entries=[('Entrée','entree',0.,-front,0.,(center,1.1,-front-1.6))]
 def add(name,key,fn,desired,y,angle=0):
  res=None
  for a in (angle,angle+pi/2,angle+pi):
   res=P._pose(p,key.capitalize()+str(s.id),fn,desired,y,a,entries,index,False)
   if res:break
  if not res:raise ValueError('Unable to fit improved Logette '+key)
  x,z,target,measure=res;entries.append((name,key,x,z,y,target));return measure
 pal=Palette(n,mid,shadow,'bc9867',accent,cream)
 def mod(name,key,fam,dims,ordinal,desired,y,angle=0,scene=None):
  m=choisir(fam,*dims,seed+ordinal*19,pal)
  def geometry(obj):
   fabriquer(obj,m)
   if scene and fam=='table':prop(obj,scene,0,dims[2]-.001,0,index,col)
   elif scene and fam=='rangement':
    # Declared storage shape is low commode/coffre; use actual top maximum measured in native mesh.
    top=max(v[2]for v in obj.sommets);object_role(obj,scene,0,top-.001,0,index,col,.72)
  add(name,key,geometry,desired,y,angle)
 fam,a,b=layout.split(':');mw=min(1.95,max(1.42,w*.15));md=min(.88,max(.65,d*.10));add(court,'hero',lambda m:hero_v9(m,profile,index,mw,md,col),(center+rich*w*.22,-d*.34),0,pi/2 if index%2 else 0);target=entries[-1][-1]
 entries[0]=('Entrée','entree',0.,-front,0.,target);p.plan['orientation_accueil']=math.atan2(-target[0],-(target[2]+front));p.plan['regard']=math.atan2(target[1]-1.67,math.hypot(target[0],target[2]+front))
 mod('Table de métier','travail','table',(1.18,.67,.83),1,(center-rich*w*.23,-d*.36),0,scene=second)
 mod('Réserve de matière','reserve','rangement',(1.12,.52,.86),2,(center+rich*w*.22,-d*.63),0,pi/2,scene=b)
 mod('Assise de travail','assise0','banc',(.95,.43,.48),3,(center-rich*w*.26,-d*.64),0,0)
 for lv,y in enumerate(levels[1:],1):
  if lv==len(levels)-1:
   add('Lit du foyer','lit'+str(lv),lambda m:lit_fitted(m,1.05+(index%2)*.10,1.99,col,seed+lv),(center-rich*w*.24,-d*.28),y,pi/2 if index%2 else 0)
   mod('Repas du foyer','repas'+str(lv),'table',(1.10,.72,.81),14+lv,(center+rich*w*.24,-d*.26),y,0,scene='tasses')
   mod('Effets personnels','coffre'+str(lv),'rangement',(1.02,.52,.78),24+lv,(center+rich*w*.22,-d*.61),y,pi/2,scene='memorybox')
   mod('Assise du repas','assise'+str(lv),'banc',(.95,.43,.48),30+lv,(center-rich*w*.25,-d*.63),y,pi/2)
  else:
   mod('Travail en réserve','travail'+str(lv),'table',(1.14,.68,.83),18+lv,(center+rich*w*.22,-d*.26),y,0,scene=what)
   mod('Rangement de pièces','coffre'+str(lv),'rangement',(1.08,.54,.88),21+lv,(center-rich*w*.22,-d*.38),y,pi/2,scene=a)
   mod('Assise de l’étage','assise'+str(lv),'banc',(.95,.43,.48),40+lv,(center+rich*w*.21,-d*.67),y,0)
 for lv,y in enumerate(levels):
  ceiling=(levels[lv+1]-.306 if lv+1<len(levels)else y+s.upper-.152)
  for xx,zz in ((center-rich*w*.19,-d*.32),(center+rich*w*.20,-d*.57)):
   if lv+1<len(levels) and min(vols[lv][0],vols[lv][1])-.12<xx<max(vols[lv][0],vols[lv][1])+.12 and abs(zz-vols[lv][2])<vols[lv][3]/2+.12:continue
   suspension(p,xx,zz,ceiling-.61,ceiling+.003,taille=.43+(index%3)*.035,teinte='f1d5ac',niveau=2.2,rayon=3.9,mouvement=.12)
 L.chemin(p,entries,vols)
 for _,key,x,z,y,target in entries[1:]:p.vue('detail_'+key,(x,y+1.67,z),target,48,0)
 if getattr(p,'_hero_side',[]):
  x,z,y=p._hero_side[0]
  if L.libre_station(p,x,z,y):p.vue('hero_cote',(x,y+1.67,z),p._hero_side_target,52,0)
 p.verifier();return p

def lancer(cle,scene,row,profile,index,narrow=False):return B.lancer(cle,scene,row,profile,index)
