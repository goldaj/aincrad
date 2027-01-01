"""Prospective Cite E/R adapter for improved neutral, occupied V10 interiors.
Cite facade and bounded 32-degree stairs (T2), not Logette. Wide public rooms
receive a second collective work/reading table and seat, with real measured
emprises and route/eyes. All source versions and earlier outputs stay unchanged.
"""
import re
import architecture_logette_batch_v9 as V9
import architecture_logette_batch_v10_1 as Q
import architecture_publique_batch as P
import interieurs_001_batch_tronc_v2 as E
from mobilier_variantes import Palette,choisir,fabriquer
from math import pi

def construire(row,profile,index,narrow=False):
 key=str(row['origin']).lower();m=re.fullmatch(r'(e[0-9]{5}|r[0-9]{4})',key)
 if narrow or not re.fullmatch(r'Cite(?:[0-9]|1[01])',row['model']) or not m or int(row['entrance_id'])!=({'e':100000,'r':200000}[key[0]]+int(key[1:])):
  raise ValueError('Explicit Cite E/R identity; no Logette or Rue extrapolation')
 prev=V9.W;oldpath=E.chemin;V9.W=E
 def populated_path(d,entries,vols):
  if E.W>=14.5 and E.D>=8.8:
   title,court,role,typ,what,stock,second,n,mid,accent,cream,shadow,layout=profile;col=(n,mid,accent,cream,shadow);pal=Palette(n,mid,shadow,'bc9867',accent,cream)
   seed=int(row['entrance_id'])*31+index*127;sign=-1 if seed%2 else 1
   def place(name,key,fam,dims,desired,ordinal,prop=None):
    m=choisir(fam,*dims,seed+ordinal*19,pal)
    def shape(obj):
     fabriquer(obj,m)
     if prop:V9.prop(obj,prop,0,dims[2]-.001,0,index+ordinal,col)
    for a in ((0.,pi/2,pi) if seed%2 else (pi/2,0.,pi)):
     res=P._pose(d,key.capitalize()+str(row['entrance_id']),shape,desired,0.,a,entries,index,False)
     if res:
      x,z,target,measure=res;entries.append((name,key,x,z,0.,target));return
    raise ValueError('Unable to fit improved Logette '+key)
   place('Table collective','collectif','table',(1.44,.78,.85),(E.CX+sign*E.W*.23,-E.D*.46),61,second)
   place('Assise des visiteurs','visiteurs','banc',(1.25,.44,.49),(E.CX-sign*E.W*.30,-E.D*.48),62)
  return oldpath(d,entries,vols)
 E.chemin=populated_path
 try:return Q.construire(row,profile,index,False)
 finally:V9.W=prev;E.chemin=oldpath
lancer=Q.lancer
