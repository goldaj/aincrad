"""V15 original role adapter and extra supported textiles/rugs without collision."""
from foyers_batch_v8 import construire as build,export_one
from foyers_roles_v15 import role,add_hero,fingerprint
from foyers_walltextiles_v14 import decorate_textiles
from foyers_rugs_v15 import decorate_rugs
def construire(profile,role_index,seed,max_attempts=5):
 d=build(profile,role_index,seed,max_attempts,role_resolver=role,hero_placer=add_hero,fingerprinter=fingerprint);r=role(role_index)
 d._production_meta['wall_textiles']=decorate_textiles(d,r,seed);d._production_meta['private_rugs']=decorate_rugs(d,r,seed);d.verifier();return d
