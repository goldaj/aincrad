"""V14 role adapter plus optional physically anchored wall textile."""
from foyers_batch_v8 import construire as build,export_one
from foyers_roles_v14 import role,add_hero,fingerprint
from foyers_walltextiles_v14 import decorate_textiles
def construire(profile,role_index,seed,max_attempts=5):
 d=build(profile,role_index,seed,max_attempts,role_resolver=role,hero_placer=add_hero,fingerprinter=fingerprint)
 d._production_meta['wall_textiles']=decorate_textiles(d,role(role_index),seed);d.verifier();return d
