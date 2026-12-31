"""Actual Logette craft and private quarters, scaled to shell and exact threshold. No engine changes."""
import math
from math import pi
import architecture_publique_batch as B
import interieurs_001_batch_logette_v1 as L
from architecture_logette_assets_v1 import hero_logette
from architecture_publique_assets import lit_simple,scenic_object
from interieurs_001_blender import Interieur
from mobilier_variantes import Palette,choisir,fabriquer
from charpente_logis import suspension
from maillage import BOIS,GRÈS

def construire(row,profile,index):
 old=B.T;B.T=L
 try:return _build(row,profile,index)
 finally:B.T=old

def _build(row,profile,index):
 spec=L.MaisonSpec.from_row(row);seed=spec.id*29+index*127;title,court,role,typ,what,stock,second,n,mid,accent,cream,shadow,layout=profile;col=(n,mid,accent,cream,shadow);colors=(cream,B.melange_color(cream,.94),B.melange_color(cream,1.02));cfg=L.configurer_coque(spec,seed,colors,n,layout);levels=cfg['level_y'];vols=cfg['vols'];w,d=spec.w,spec.d
 center=L.CX;rich=-1 if spec.door_x>0 else 1 if spec.door_x<0 else (-1 if seed%2 else 1);front=min(1.70,max(1.26,d*.18))
 p=Interieur(spec.id,title,'Porte de '+court,spec.seuil,spec.dehors,ambiance='boutique',recul=2.1)
 p.plan.update(court=court,superpose=True,largeur_entree=max(.48,spec.dw/2-.16),largeur_sortie=max(.48,spec.dw/2-.16),portee=3.30,accueil=front,regard=0.,orientation_accueil=0.,eclairage={'fond':B.melange_color(cream,.87),'ambiant':cream,'energie':.28+.02*(index%5),'brume':B.melange_color(cream,.95),'densite':.0014,'lueur':.34})
 L.coque_batch(p,colors,n,(mid,B.melange_color(mid,.96),B.melange_color(mid,1.13)),(B.melange_color(mid,.91),B.melange_color(mid,1.06)),lambris=.65+(index%4)*.08,mat=GRÈS if index%3 else BOIS)
 entries=[('Entrée','entree',0.,-front,0.,(center,1.1,-front-1.6))]
 def add(name,key,fn,desired,y,angle=0):
  res=None
  for a in (angle,angle+pi/2,angle+pi):
   res=B._pose(p,key.capitalize()+str(spec.id),fn,desired,y,a,entries,index,False)
   if res:break
  if not res:raise ValueError('Unable to fit compact Logette '+key)
  x,z,target,measure=res;entries.append((name,key,x,z,y,target));return measure
 pal=Palette(n,mid,shadow,'bc9867',accent,cream)
 def mod(name,key,fam,dims,ordinal,desired,y,angle=0,prop=None):
  s=choisir(fam,*dims,seed+ordinal*19,pal)
  def geometry(m):
   fabriquer(m,s)
   if prop and fam=='table':scenic_object(m,prop,0,dims[2]-.001,0,index,col)
  add(name,key,geometry,desired,y,angle)
 # Hero dominates arrival axis, no oversized warehouse furniture.
 mw=min(1.95,max(1.42,w*.15));md=min(.88,max(.65,d*.10));hero=add(court,'hero',lambda m:hero_logette(m,profile,index,mw,md,col),(center+rich*w*.22,-d*.34),0,pi/2 if index%2 else 0);target=entries[-1][-1]
 entries[0]=('Entrée','entree',0.,-front,0.,target);p.plan['orientation_accueil']=math.atan2(-target[0],-(target[2]+front));p.plan['regard']=math.atan2(target[1]-1.67,math.hypot(target[0],target[2]+front))
 mod('Table de métier','travail','table',(1.18,.67,.83),1,(center-rich*w*.23,-d*.36),0,0,prop=second)
 mod('Réserve de matière','reserve','rangement',(1.12,.52,.86),2,(center+rich*w*.22,-d*.63),0,pi/2)
 for lv,y in enumerate(levels[1:],1):
  if lv==len(levels)-1:
   add('Lit du foyer','lit'+str(lv),lambda m:lit_simple(m,1.05+(index%2)*.10,1.99,col,seed+lv),(center-rich*w*.24,-d*.28),y,pi/2 if index%2 else 0)
   mod('Repas du foyer','repas'+str(lv),'table',(1.10,.72,.81),14+lv,(center+rich*w*.24,-d*.26),y,0,prop='tasses')
   mod('Effets personnels','coffre'+str(lv),'rangement',(1.02,.52,.78),24+lv,(center+rich*w*.22,-d*.61),y,pi/2)
  else:
   mod('Travail en réserve','travail'+str(lv),'table',(1.14,.68,.83),18+lv,(center+rich*w*.22,-d*.26),y,0,prop=what)
   mod('Rangement de pièces','coffre'+str(lv),'rangement',(1.08,.54,.88),21+lv,(center-rich*w*.22,-d*.38),y,pi/2)
 for lv,y in enumerate(levels):
  ceiling=(levels[lv+1]-.306 if lv+1<len(levels) else y+spec.upper-.152)
  for xx,zz in ((center-rich*w*.19,-d*.32),(center+rich*w*.20,-d*.57)):
   if lv+1<len(levels) and min(vols[lv][0],vols[lv][1])-.12<xx<max(vols[lv][0],vols[lv][1])+.12 and abs(zz-vols[lv][2])<vols[lv][3]/2+.12:continue
   suspension(p,xx,zz,ceiling-.61,ceiling+.003,taille=.43+(index%3)*.035,teinte='f1d5ac',niveau=2.2,rayon=3.9,mouvement=.12)
 L.chemin(p,entries,vols)
 for _,key,x,z,y,target in entries[1:]:p.vue('detail_'+key,(x,y+1.67,z),target,48,0)
 p.verifier();return p
lancer=B.lancer
