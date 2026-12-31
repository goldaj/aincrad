"""New post-reset V9 edition using exact V8 detail and placement callbacks."""
from foyers_batch_v8 import construire as build,export_one
from foyers_roles_v9 import role,add_hero,fingerprint
def construire(profile,role_index,seed,max_attempts=5):
 return build(profile,role_index,seed,max_attempts,role_resolver=role,hero_placer=add_hero,fingerprinter=fingerprint)
