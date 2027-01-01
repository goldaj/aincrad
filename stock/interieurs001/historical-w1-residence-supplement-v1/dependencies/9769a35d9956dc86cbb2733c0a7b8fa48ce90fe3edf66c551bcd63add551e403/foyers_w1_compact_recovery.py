"""Final bounded E16281 attempt only. Exact V2 shell adaptation and exact V5 compact fit, immutable W1 role/props/palette, same .395 route and d.verifier gates. Optional stock density .30, top sleep retained; no broader role redesign."""
import foyers_batch as B
import interieurs_001_batch_tronc_v2 as V2
from foyers_layout_v5 import furnishing
from foyers_roles import role,add_hero
def compact(*args,**kwargs):return furnishing(*args,**kwargs,density=.30,role_resolver=role,hero_placer=add_hero)
def construire(profile,role_index,seed,max_attempts=4):
 assert profile['origin']=='E16281'
 t,f=B.T,B.furnishing;B.T=V2;B.furnishing=compact
 try:return B.construire(profile,role_index,seed,max_attempts=max_attempts)
 finally:B.T=t;B.furnishing=f
export_one=B.export_one
